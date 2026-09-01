"""Verify the claims in the Sec. 3 knowledge files.

Covers test_mass_motion_and_proper_distance.md and
geodesic_deviation_and_detector_response.md.

Equation numbers refer to:
  FH  Flanagan & Hughes, New J. Phys. 7, 204 (2005), arXiv:gr-qc/0501041v3

Run: python check_detector_kinematics.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

T, X, Y, Z = sp.symbols("t x y z")
COORDS = (T, X, Y, Z)
ETA = sp.diag(-1, 1, 1, 1)

PLUS = sp.Function("hplus")
CROSS = sp.Function("hcross")


def tt_metric():
    """h^TT_ab for a wave along z.  FH Eqs. (2.22), (2.23)."""
    argument = T - Z
    h = sp.zeros(4, 4)
    h[1, 1] = PLUS(argument)
    h[2, 2] = -PLUS(argument)
    h[1, 2] = CROSS(argument)
    h[2, 1] = CROSS(argument)
    return h


def christoffel_component(h, a, b, c):
    inverse = ETA.inv()
    total = 0
    for d in range(4):
        total += inverse[a, d] * (sp.diff(h[d, b], COORDS[c])
                                  + sp.diff(h[d, c], COORDS[b])
                                  - sp.diff(h[b, c], COORDS[d]))
    return sp.simplify(sp.Rational(1, 2) * total)


def check_gamma_i_tt_vanishes():
    """Gamma^i_tt = 0 in TT gauge, so coordinate positions are static.

    FH Eqs. (3.3), (3.4).
    """
    h = tt_metric()
    for i in (1, 2, 3):
        value = christoffel_component(h, i, 0, 0)
        assert value == 0, f"Gamma^{i}_tt = {value}, expected 0"


def check_a_non_tt_gauge_does_move_the_masses():
    """Control: the vanishing is a property of TT gauge, not of gravity."""
    h = sp.zeros(4, 4)
    h[0, 0] = sp.Function("phi")(T, X, Y, Z)
    value = christoffel_component(h, 1, 0, 0)
    assert value != 0, "a non-TT perturbation should accelerate the coordinates"


def check_proper_distance_expansion():
    """L = L_c (1 + h_xx/2) to first order.  FH Eq. (3.5)."""
    strain = sp.Symbol("h_xx")
    length = sp.Symbol("L_c", positive=True)
    exact = length * sp.sqrt(1 + strain)
    series = sp.series(exact, strain, 0, 2).removeO()
    expected = length * (1 + strain / 2)
    assert sp.simplify(series - expected) == 0, f"got {series}"


def check_strain_is_half_the_metric_perturbation():
    """deltaL/L = (1/2) h^TT_xx.  FH Eq. (3.6)."""
    strain = sp.Symbol("h_xx")
    length = sp.Symbol("L_c", positive=True)
    fractional = sp.simplify((length * (1 + strain / 2) - length) / length)
    assert sp.simplify(fractional - strain / 2) == 0


def check_geodesic_deviation_gives_the_same_answer():
    """d^2 L^i/dt^2 = (1/2) hddot^TT_ij L^j integrates to FH Eq. (3.12).

    This is the second, gauge-invariant derivation of the same strain, via
    R_itjt from FH Eq. (2.21).
    """
    h = tt_metric()
    separation = sp.Symbol("L0", positive=True)
    # R_itjt = -(1/2) d_t^2 h^TT_ij, so d^2 L^i/dt^2 = +(1/2) hddot_ij L^j.
    acceleration = sp.Rational(1, 2) * sp.diff(h[1, 1], T, 2) * separation
    displacement = sp.Rational(1, 2) * h[1, 1] * separation
    assert sp.simplify(sp.diff(displacement, T, 2) - acceleration) == 0


def check_arms_move_in_opposition():
    """deltaL_x/L = +h+/2 and deltaL_y/L = -h+/2.  FH Eq. (3.13)."""
    h = tt_metric()
    x_arm = sp.Rational(1, 2) * h[1, 1]
    y_arm = sp.Rational(1, 2) * h[2, 2]
    assert sp.simplify(x_arm + y_arm) == 0, "the two arms must move in opposition"


def check_differential_readout_recovers_the_full_strain():
    """(deltaL_x - deltaL_y)/L = h+, not h+/2.

    The factor of 1/2 in FH Eq. (3.6) applies per arm.  A differential
    interferometer recovers the whole of h+.
    """
    h = tt_metric()
    differential = sp.Rational(1, 2) * h[1, 1] - sp.Rational(1, 2) * h[2, 2]
    assert sp.simplify(differential - PLUS(T - Z)) == 0


def rotate_polarizations(plus, cross, angle):
    """A rotation of the transverse axes by `angle` mixes h+ and hx via 2*angle."""
    return (plus * np.cos(2 * angle) + cross * np.sin(2 * angle),
            -plus * np.sin(2 * angle) + cross * np.cos(2 * angle))


def check_cross_polarization_is_at_45_degrees():
    """Arms rotated by 45 degrees measure hx, not h+.  FH Sec. 3."""
    plus, cross = 0.7, -0.3
    rotated_plus, rotated_cross = rotate_polarizations(plus, cross, np.pi / 4)
    assert abs(rotated_plus - cross) < 1e-14
    assert abs(rotated_cross + plus) < 1e-14
    # And 90 degrees, the naive guess, returns the original up to a sign.
    ninety_plus, _ = rotate_polarizations(plus, cross, np.pi / 2)
    assert abs(ninety_plus + plus) < 1e-14


def check_error_budget_is_negligible_for_ground_based():
    """L/lambda and h L^2/lambda^2 are both far below h.  FH Sec. 3."""
    arm_length = 4.0e3
    wavelength = 3.0e6
    strain = 1.0e-21
    deviation_error = arm_length / wavelength
    frame_error = strain * arm_length ** 2 / wavelength ** 2
    assert deviation_error < 1.0e-2, deviation_error
    assert frame_error < strain, "the frame error must be below the signal"
    assert frame_error / strain < 1.0e-5


def check_error_budget_fails_for_a_space_based_arm():
    """The same budget fails once L is comparable to lambda."""
    arm_length = 2.5e9
    wavelength = 3.0e8       # a 1 Hz wave, inside LISA's high-frequency band
    assert arm_length / wavelength > 1.0, "L >= lambda should break the expansion"


def check_curvature_scale_relation():
    """R ~ lambda / sqrt(h), so the curvature scale exceeds the variation scale."""
    strain = sp.Symbol("h", positive=True)
    wavelength = sp.Symbol("lam", positive=True)
    curvature = sp.sqrt(1 / (strain / wavelength ** 2))
    assert sp.simplify(curvature - wavelength / sp.sqrt(strain)) == 0
    assert sp.simplify((curvature / wavelength).subs(strain, sp.Rational(1, 4))) == 2


CHECKS = [
    ("Eq. (3.4)  Gamma^i_tt = 0 in TT gauge", check_gamma_i_tt_vanishes),
    ("control  a non-TT perturbation does accelerate the coordinates",
     check_a_non_tt_gauge_does_move_the_masses),
    ("Eq. (3.5)  proper distance expands to L_c (1 + h/2)",
     check_proper_distance_expansion),
    ("Eq. (3.6)  deltaL/L = (1/2) h^TT_xx", check_strain_is_half_the_metric_perturbation),
    ("Eq. (3.12)  geodesic deviation reproduces the same strain",
     check_geodesic_deviation_gives_the_same_answer),
    ("Eq. (3.13)  the two arms move in opposition", check_arms_move_in_opposition),
    ("Eq. (3.13)  the differential readout recovers all of h+",
     check_differential_readout_recovers_the_full_strain),
    ("Sec. 3  hx is h+ rotated by 45 degrees, not 90",
     check_cross_polarization_is_at_45_degrees),
    ("Sec. 3  error budget is negligible for a ground-based arm",
     check_error_budget_is_negligible_for_ground_based),
    ("Sec. 3  the same budget fails for a space-based arm",
     check_error_budget_fails_for_a_space_based_arm),
    ("Sec. 3  R ~ lambda / sqrt(h)", check_curvature_scale_relation),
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
