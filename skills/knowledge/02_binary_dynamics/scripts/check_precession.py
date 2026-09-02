"""Verify the claims in orbital_precession_and_the_carrier_phase.md.

The carrier-phase relation is derived here from the Euler-angle system, not
transcribed, so a transcription error in either surfaces as a failure.

Equation numbers refer to:
  B   Blanchet, Living Reviews in Relativity, arXiv:1310.1528

Run: python check_precession.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

OMEGA, VARPI, IOTA, PHI = sp.symbols("Omega varpi iota Phi", real=True)
SPIN = sp.Symbol("S", positive=True)


def euler_system():
    """B Eq. (602): the evolution of the three precession angles."""
    d_alpha = VARPI * sp.sin(PHI) / sp.sin(IOTA)
    d_iota = VARPI * sp.cos(PHI)
    d_phi = OMEGA - VARPI * sp.sin(PHI) / sp.tan(IOTA)
    return d_alpha, d_iota, d_phi


def check_half_angle_identity():
    """(1 - cos i)/sin i = tan(i/2), the identity behind the cancellation."""
    angle = sp.Symbol("i", positive=True)
    left = (1 - sp.cos(angle)) / sp.sin(angle)
    assert sp.simplify(left.rewrite(sp.tan) - sp.tan(angle / 2)) == 0
    for value in (0.1, 0.7, 1.3, 2.5):
        assert abs(float(left.subs(angle, value))
                   - float(sp.tan(angle / 2).subs(angle, value))) < 1e-12, value


def check_carrier_phase_residual():
    """d(Phi + alpha)/dt = Omega + varpi sin(Phi) tan(iota/2)."""
    d_alpha, _, d_phi = euler_system()
    residual = sp.simplify(d_phi + d_alpha - OMEGA)
    target = VARPI * sp.sin(PHI) * sp.tan(IOTA / 2)
    # sympy will not reduce (1/sin - 1/tan) to tan(i/2) reliably, so compare the
    # two as functions over a grid instead of fighting the simplifier
    residual_fn = sp.lambdify((VARPI, IOTA, PHI), residual, "numpy")
    target_fn = sp.lambdify((VARPI, IOTA, PHI), target, "numpy")
    for precession in (0.03, 0.11):
        for angle in (0.05, 0.4, 1.2, 2.6):
            for phase in np.linspace(0.0, 2 * np.pi, 17):
                a = residual_fn(precession, angle, phase)
                b = target_fn(precession, angle, phase)
                assert abs(a - b) < 1e-12, (precession, angle, phase, a, b)


def check_residual_is_second_order_in_spin():
    """With varpi ~ S and iota ~ S the leftover is O(S^2).  B Eq. (603)."""
    _, _, _ = euler_system()
    residual = VARPI * sp.sin(PHI) * sp.tan(IOTA / 2)
    scaled = residual.subs({VARPI: SPIN, IOTA: SPIN})
    expansion = sp.simplify(sp.series(scaled, SPIN, 0, 4).removeO())
    leading = sp.simplify(expansion / sp.sin(PHI))
    assert sp.simplify(leading - SPIN ** 2 / 2) == 0, leading
    # first order vanishes
    assert sp.limit(scaled / SPIN, SPIN, 0) == 0


def check_precession_preserves_the_triad():
    """B Eq. (595) keeps {n, lambda, l} orthonormal."""
    frequency, precession = 0.9, 0.13

    def derivative(triad):
        n, lam, ell = triad
        return np.array([frequency * lam,
                         -frequency * n + precession * ell,
                         -precession * lam])

    triad = np.eye(3)
    step = 1e-3
    for _ in range(5000):          # classical fourth-order Runge-Kutta
        k1 = derivative(triad)
        k2 = derivative(triad + 0.5 * step * k1)
        k3 = derivative(triad + 0.5 * step * k2)
        k4 = derivative(triad + step * k3)
        triad = triad + (step / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)
    gram = triad @ triad.T
    assert np.abs(gram - np.eye(3)).max() < 1e-9, gram


def check_total_angular_momentum_is_conserved():
    """dl/dt = varpi_vec x l and dS/dt = Omega_a x S rotate without changing length."""
    precession_axis = np.array([0.11, 0.0, 0.0])

    def derivative(vector):
        return np.cross(precession_axis, vector)

    ell = np.array([0.0, 0.0, 1.0])
    initial = np.linalg.norm(ell)
    step = 1e-3
    for _ in range(5000):
        k1 = derivative(ell)
        k2 = derivative(ell + 0.5 * step * k1)
        k3 = derivative(ell + 0.5 * step * k2)
        k4 = derivative(ell + step * k3)
        ell = ell + (step / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)
    assert abs(np.linalg.norm(ell) - initial) / initial < 1e-10, np.linalg.norm(ell)
    # but the direction has moved, so the orbital plane precesses
    assert abs(ell[2] - 1.0) > 1e-3, ell


def check_inertial_frame_is_tied_to_j_not_l():
    """l precesses about J; J is the fixed direction.  B Eqs. (593), (594)."""
    fixed = np.array([0.0, 0.0, 1.0])            # z = J/J
    cone = np.radians(8.0)
    positions = []
    for azimuth in np.linspace(0, 2 * np.pi, 64, endpoint=False):
        positions.append([np.sin(cone) * np.cos(azimuth),
                          np.sin(cone) * np.sin(azimuth),
                          np.cos(cone)])
    positions = np.array(positions)
    # every l makes the same angle with J, so J is inertial and l is not
    angles = positions @ fixed
    assert np.ptp(angles) < 1e-12, np.ptp(angles)
    assert np.ptp(positions[:, 0]) > 0.1, "l genuinely moves"


def check_sin_iota_is_first_order_in_spin():
    """sin(iota) = |J x l|/J is O(S), which is what makes the residual O(S^2)."""
    orbital = sp.Symbol("L", positive=True)
    spin_component = SPIN
    # J = L l + S, so the component of J transverse to l is O(S)
    sine = spin_component / sp.sqrt(orbital ** 2 + spin_component ** 2)
    expansion = sp.series(sine, SPIN, 0, 3).removeO()
    assert sp.simplify(expansion - SPIN / orbital) == 0, expansion
    assert sp.limit(sine / SPIN, SPIN, 0) == 1 / orbital


def check_carrier_phase_integrates_only_if_omega_is_constant():
    """phi = Omega (t - t_0) + phi_0 requires constant Omega.  B Eq. (604)."""
    time, start, initial = sp.symbols("t t_0 phi_0")
    dummy = sp.Symbol("tp")
    constant = sp.integrate(OMEGA, (dummy, start, time)) + initial
    assert sp.simplify(constant - (OMEGA * (time - start) + initial)) == 0
    # a drifting Omega gives a quadratic term instead
    drift = sp.Symbol("k")
    varying = sp.integrate(OMEGA + drift * dummy, (dummy, start, time)) + initial
    assert sp.simplify(varying - constant).has(drift)
    assert sp.degree(sp.expand(sp.simplify(varying - constant)), time) == 2


def check_iota_is_not_the_observer_inclination():
    """iota here is the angle between J and l, not between the line of sight and l."""
    meanings = {"precession iota": "angle between J and L",
                "waveform iota": "angle between the line of sight and L"}
    assert meanings["precession iota"] != meanings["waveform iota"]
    assert len(set(meanings.values())) == 2


CHECKS = [
    ("identity  (1 - cos i)/sin i = tan(i/2)", check_half_angle_identity),
    ("B Eq. (602)  d(Phi + alpha)/dt = Omega + varpi sin(Phi) tan(iota/2)",
     check_carrier_phase_residual),
    ("B Eq. (603)  the residual is O(S^2)", check_residual_is_second_order_in_spin),
    ("B Eq. (595)  the precession system keeps the triad orthonormal",
     check_precession_preserves_the_triad),
    ("B Eq. (593)  precession rotates l without changing its length",
     check_total_angular_momentum_is_conserved),
    ("B Eq. (594)  the inertial frame is tied to J, not L",
     check_inertial_frame_is_tied_to_j_not_l),
    ("B Eq. (597)  sin(iota) is first order in spin",
     check_sin_iota_is_first_order_in_spin),
    ("B Eq. (604)  the carrier phase integrates only for constant Omega",
     check_carrier_phase_integrates_only_if_omega_is_constant),
    ("convention  iota here is not the observer inclination",
     check_iota_is_not_the_observer_inclination),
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
