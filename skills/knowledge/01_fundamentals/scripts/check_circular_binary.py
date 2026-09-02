"""Verify the claims in circular_binary_strain.md.

Includes two typographical errors in the printed arXiv v3 text, both demonstrable
from the paper's own definitions.

Equation numbers refer to:
  FH  Flanagan & Hughes, New J. Phys. 7, 204 (2005), arXiv:gr-qc/0501041v3

Run: python check_circular_binary.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

TOL = 1e-13

t, Omega, R, mu, M, r = sp.symbols("t Omega R mu M r", positive=True)


def quadrupole_symbolic():
    """Ibar_ij from FH Eq. (4.39), built from the definition, not transcribed."""
    position = sp.Matrix([R * sp.cos(Omega * t), R * sp.sin(Omega * t), 0])
    outer = position * position.T
    return sp.simplify(mu * (outer - sp.Rational(1, 3) * R ** 2 * sp.eye(3)))


def check_printed_4_41_has_nonzero_trace():
    """FH Eq. (4.41) as printed carries cos^2 in the (2,2) slot.

    Equation (4.19) defines this tensor to be trace free, so the printed form
    contradicts its own definition.  The correct entry is sin^2(Omega t) - 1/3.
    """
    c = sp.cos(Omega * t) ** 2
    printed = mu * R ** 2 * sp.Matrix([
        [c - sp.Rational(1, 3), sp.cos(Omega * t) * sp.sin(Omega * t), 0],
        [sp.cos(Omega * t) * sp.sin(Omega * t), c - sp.Rational(1, 3), 0],
        [0, 0, sp.Rational(-1, 3)]])
    trace = sp.simplify(printed.trace())
    assert trace != 0, "printed Eq. (4.41) should have a non-zero trace"
    expected = sp.simplify(mu * R ** 2 * (2 * c - 1))
    assert sp.simplify(trace - expected) == 0, f"trace was {trace}"


def check_corrected_4_41_is_trace_free():
    assert sp.simplify(quadrupole_symbolic().trace()) == 0


def check_printed_4_42_is_asymmetric():
    """FH Eq. (4.42) as printed carries -sin(2 Omega t) in the (2,1) slot.

    A second moment of a mass distribution, FH Eq. (4.17), is symmetric by
    construction, so the printed matrix cannot be right.
    """
    phase = 2 * Omega * t
    printed = -2 * Omega ** 2 * mu * R ** 2 * sp.Matrix([
        [sp.cos(phase), sp.sin(phase), 0],
        [-sp.sin(phase), -sp.cos(phase), 0],
        [0, 0, 0]])
    asymmetry = sp.simplify(printed - printed.T)
    assert asymmetry != sp.zeros(3, 3), "printed Eq. (4.42) should be asymmetric"


def check_corrected_4_42_follows_from_4_39():
    """The corrected Eq. (4.42) is the second derivative of Eq. (4.39)."""
    derived = sp.simplify(sp.diff(quadrupole_symbolic(), t, 2))
    phase = 2 * Omega * t
    corrected = -2 * Omega ** 2 * mu * R ** 2 * sp.Matrix([
        [sp.cos(phase), sp.sin(phase), 0],
        [sp.sin(phase), -sp.cos(phase), 0],
        [0, 0, 0]])
    assert sp.simplify(derived - corrected) == sp.zeros(3, 3)


def check_second_derivative_is_symmetric():
    derived = sp.diff(quadrupole_symbolic(), t, 2)
    assert sp.simplify(derived - derived.T) == sp.zeros(3, 3)


def check_gw_frequency_is_twice_orbital():
    """Ibar'' repeats after half an orbital period, so f_GW = 2 f_orb."""
    derived = sp.diff(quadrupole_symbolic(), t, 2)
    half_period = sp.pi / Omega
    shifted = derived.subs(t, t + half_period)
    assert sp.simplify(shifted - derived) == sp.zeros(3, 3)
    quarter = derived.subs(t, t + sp.pi / (2 * Omega))
    assert sp.simplify(quarter - derived) != sp.zeros(3, 3), "period is not shorter"


def check_strain_amplitude():
    """h = 4 mu Omega^2 R^2 / r.  FH Eq. (4.43), on the z axis."""
    derived = sp.diff(quadrupole_symbolic(), t, 2)
    amplitude = sp.simplify(sp.Abs(2 * derived[0, 0] / r).rewrite(sp.Abs))
    peak = sp.simplify(amplitude.subs(t, 0))
    assert sp.simplify(peak - 4 * mu * Omega ** 2 * R ** 2 / r) == 0, f"got {peak}"


def check_kepler_substitution():
    """4 mu Omega^2 R^2 = 4 mu M^(2/3) Omega^(2/3) under R^3 Omega^2 = M."""
    kepler_radius = (M / Omega ** 2) ** sp.Rational(1, 3)
    substituted = sp.simplify(4 * mu * Omega ** 2 * kepler_radius ** 2)
    target = 4 * mu * M ** sp.Rational(2, 3) * Omega ** sp.Rational(2, 3)
    assert sp.simplify(substituted - target) == 0


def check_chirp_mass_identity():
    """mu M^(2/3) = M_chirp^(5/3) exactly, for every mass pair."""
    m1, m2 = sp.symbols("m1 m2", positive=True)
    total = m1 + m2
    reduced = m1 * m2 / total
    chirp = (m1 * m2) ** sp.Rational(3, 5) / total ** sp.Rational(1, 5)
    difference = sp.simplify(reduced * total ** sp.Rational(2, 3)
                             - chirp ** sp.Rational(5, 3))
    assert difference == 0, f"difference was {difference}"
    # And numerically, for an asymmetric pair.
    values = {m1: 1.4, m2: 10.0}
    left = float((reduced * total ** sp.Rational(2, 3)).subs(values))
    right = float((chirp ** sp.Rational(5, 3)).subs(values))
    assert abs(left - right) / right < 1e-12


def check_equal_mass_form():
    """h = M^(5/3) Omega^(2/3) / r requires mu = M/4.  FH Eq. (4.44)."""
    general = 4 * mu * M ** sp.Rational(2, 3) * Omega ** sp.Rational(2, 3) / r
    equal_mass = sp.simplify(general.subs(mu, M / 4))
    target = M ** sp.Rational(5, 3) * Omega ** sp.Rational(2, 3) / r
    assert sp.simplify(equal_mass - target) == 0
    # The unequal-mass case genuinely differs, so Eq. (4.44) is not general.
    unequal = sp.simplify(general.subs(mu, M / 8))
    assert sp.simplify(unequal - target) != 0


def check_second_moment_is_not_moment_of_inertia():
    """I_ij of Eq. (4.17) and the moment of inertia tensor are different objects."""
    position = sp.Matrix([R * sp.cos(Omega * t), R * sp.sin(Omega * t), 0])
    second_moment = mu * position * position.T
    inertia = mu * (R ** 2 * sp.eye(3) - position * position.T)
    assert sp.simplify(second_moment - inertia) != sp.zeros(3, 3)
    assert sp.simplify(second_moment + inertia - mu * R ** 2 * sp.eye(3)) == sp.zeros(3, 3)


CHECKS = [
    ("typo  printed Eq. (4.41) has a non-zero trace", check_printed_4_41_has_nonzero_trace),
    ("Eq. (4.19)  corrected Eq. (4.41) is trace free", check_corrected_4_41_is_trace_free),
    ("typo  printed Eq. (4.42) is asymmetric", check_printed_4_42_is_asymmetric),
    ("Eq. (4.42)  corrected form follows from Eq. (4.39)",
     check_corrected_4_42_follows_from_4_39),
    ("Eq. (4.17)  the second derivative is symmetric", check_second_derivative_is_symmetric),
    ("Eq. (4.42)  f_GW = 2 f_orbital", check_gw_frequency_is_twice_orbital),
    ("Eq. (4.43)  h = 4 mu Omega^2 R^2 / r", check_strain_amplitude),
    ("Eq. (4.43)  Kepler gives 4 mu M^(2/3) Omega^(2/3) / r", check_kepler_substitution),
    ("Eq. (4.43)  mu M^(2/3) = M_chirp^(5/3)", check_chirp_mass_identity),
    ("Eq. (4.44)  holds only for equal masses", check_equal_mass_form),
    ("Eq. (4.17)  I_ij is not the moment of inertia",
     check_second_moment_is_not_moment_of_inertia),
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
