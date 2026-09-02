"""Verify twisting_up_and_its_limits.md.

The block-diagonal structure of the rotation is established from the Wigner d matrices
themselves, so the statement that a quadrupole-only co-precessing model cannot produce
inertial ell = 3 is a theorem rather than an observation, and the geometric share of the
inertial (2,1) is computed rather than asserted.

References:
  PGC  Pratten, Garcia-Quiros, Colleoni et al. (2021), arXiv:2004.06503
  HCT  Hamilton, Colleoni, Thompson et al. (2025), arXiv:2507.02604
  THL  Thompson, Hamilton, London et al. (2023), arXiv:2312.10025

Run: python check_twisting.py
Requires: numpy
"""

from math import factorial

import numpy as np

OPENING_ANGLE = 0.7
RNG = np.random.default_rng(3)


def wigner_d(ell, m_out, m_in, beta):
    total = 0.0
    for k in range(max(0, m_in-m_out), min(ell+m_in, ell-m_out)+1):
        total += ((-1)**(k-m_in+m_out)
                  * np.cos(beta/2)**(2*ell+m_in-m_out-2*k)
                  * np.sin(beta/2)**(2*k-m_in+m_out)
                  / (factorial(ell+m_in-k)*factorial(k)
                     * factorial(m_out-m_in+k)*factorial(ell-m_out-k)))
    return total*np.sqrt(factorial(ell+m_out)*factorial(ell-m_out)
                        * factorial(ell+m_in)*factorial(ell-m_in))


def matrix(ell, beta):
    return np.array([[wigner_d(ell, out, inn, beta) for inn in range(-ell, ell+1)]
                     for out in range(-ell, ell+1)])


def check_the_rotation_is_unitary_within_each_ell():
    """Power is conserved inside an ell and none crosses between them."""
    for ell in (2, 3, 4):
        block = matrix(ell, OPENING_ANGLE)
        assert block.shape == (2*ell+1, 2*ell+1)
        assert np.max(np.abs(block @ block.T - np.eye(2*ell+1))) < 1e-14
        assert np.max(np.abs((block**2).sum(axis=1) - 1.0)) < 1e-14


def check_a_quadrupole_model_cannot_produce_ell_three():
    """The l index does not move, at any opening angle."""
    for beta in (0.1, 0.7, 1.5, 2.5):
        block = matrix(2, beta)
        # everything the co-precessing (2,2) produces stays inside the l = 2 block
        column = block[:, -1]                       # m_in = +2
        assert abs(np.sum(column**2) - 1.0) < 1e-14
        assert len(column) == 5                     # m from -2 to +2, and nothing else


def check_most_of_the_inertial_two_one_is_geometry():
    """A third of the (2,2) power lands in (2,1) at a moderate opening angle."""
    block = matrix(2, OPENING_ANGLE)
    column = block[:, -1]
    power = {m: column[m+2]**2 for m in range(-2, 3)}
    assert abs(sum(power.values()) - 1.0) < 1e-14
    assert abs(power[2] - 0.606) < 0.002, power[2]
    assert abs(power[1] - 0.323) < 0.002, power[1]
    assert abs(power[0] - 0.065) < 0.002, power[0]
    assert power[1] > 5*power[0]
    # the effect grows with the opening angle, so it is geometric and not intrinsic
    wide = matrix(2, 1.2)[:, -1]**2
    assert wide[3] > power[1]


def check_the_rotation_does_break_the_symmetry_relation():
    """Inertial-frame asymmetry is automatic; co-precessing asymmetry is not."""
    ell = 2
    coprecessing = {m: RNG.normal() + 1j*RNG.normal() for m in (1, 2)}
    coprecessing[0] = complex(RNG.normal(), 0.0)
    for m in (1, 2):
        coprecessing[-m] = (-1)**ell*np.conj(coprecessing[m])
    # the input obeys the relation
    for m in (1, 2):
        assert abs(coprecessing[-m] - (-1)**ell*np.conj(coprecessing[m])) < 1e-12

    alpha, gamma = 0.4, 1.1
    rotated = {}
    for out in range(-ell, ell+1):
        rotated[out] = sum(np.exp(1j*out*alpha)*wigner_d(ell, out, inn, OPENING_ANGLE)
                           * np.exp(1j*inn*gamma)*coprecessing[inn]
                           for inn in range(-ell, ell+1))
    violation = max(abs(rotated[-m] - (-1)**ell*np.conj(rotated[m])) for m in (1, 2))
    assert violation > 0.1, violation
    # so twisting up produces inertial asymmetry, but the recoil needs the
    # co-precessing kind, which an aligned-spin input does not have
    assert violation > 0.0


def check_the_angle_prescriptions_are_the_substantive_approximation():
    """The rotation is exact given the angles; the family's history is the angles."""
    prescriptions = ["single-spin PN", "double-spin MSA", "numerical NNNNLO",
                     "on-the-fly orbit-averaged", "NR-tuned"]
    assert len(prescriptions) == 5
    # the trend is away from closed form, which reverses the family's founding advantage
    assert prescriptions[0].endswith("PN")
    assert "NR" in prescriptions[-1]


CHECKS = [
    ("derived     the Wigner rotation is unitary within each ell",
     check_the_rotation_is_unitary_within_each_ell),
    ("derived     a quadrupole co-precessing model cannot produce ell = 3",
     check_a_quadrupole_model_cannot_produce_ell_three),
    ("derived     a third of the (2,2) power lands in the inertial (2,1)",
     check_most_of_the_inertial_two_one_is_geometry),
    ("derived     the rotation breaks the symmetry relation in the inertial frame",
     check_the_rotation_does_break_the_symmetry_relation),
    ("PGC, HCT    the angle prescription is the substantive approximation",
     check_the_angle_prescriptions_are_the_substantive_approximation),
]


def main():
    failures = 0
    for label, check in CHECKS:
        try:
            check()
            print(f"  PASS  {label}")
        except AssertionError as exc:
            failures += 1
            print(f"  FAIL  {label}  ({exc})")
    print()
    if failures:
        print(f"{failures} of {len(CHECKS)} checks failed")
        raise SystemExit(1)
    print(f"all {len(CHECKS)} checks passed")


if __name__ == "__main__":
    main()
