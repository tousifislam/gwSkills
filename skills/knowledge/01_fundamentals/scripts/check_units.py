"""Verify the conversions in conventions_and_units.md.

Equation numbers refer to:
  FH  Flanagan & Hughes, New J. Phys. 7, 204 (2005), arXiv:gr-qc/0501041v3

Run: python check_units.py
Requires: numpy.  Uses LALSuite if present, and skips that check if not.
"""

import numpy as np

# CODATA 2018 and the IAU 2015 nominal solar mass parameter.
C_SI = 299792458.0
G_SI = 6.67430e-11
GM_SUN_SI = 1.32712440018e20      # m^3 s^-2, IAU nominal

# The values FH quotes in Sec. 1.1.
FH_SECOND_IN_METRES = 299792458.0
FH_MSUN_IN_METRES = 1476.63
FH_MSUN_IN_SECONDS = 4.92549e-6


def check_second_in_metres():
    assert FH_SECOND_IN_METRES == C_SI


def check_msun_in_metres():
    """1 M_sun = G M_sun / c^2 = 1476.63 metres."""
    value = GM_SUN_SI / C_SI ** 2
    assert abs(value - FH_MSUN_IN_METRES) / FH_MSUN_IN_METRES < 1e-5, value


def check_msun_in_seconds():
    """1 M_sun = G M_sun / c^3 = 4.92549e-6 seconds."""
    value = GM_SUN_SI / C_SI ** 3
    assert abs(value - FH_MSUN_IN_SECONDS) / FH_MSUN_IN_SECONDS < 1e-5, value


def check_the_two_conversions_differ_by_c():
    """They are not interchangeable; they differ by a factor of c."""
    ratio = FH_MSUN_IN_METRES / FH_MSUN_IN_SECONDS
    assert abs(ratio - C_SI) / C_SI < 1e-5, ratio


def check_msun_is_half_the_schwarzschild_radius():
    """1476.63 m is G M / c^2, half the Schwarzschild radius, not the radius."""
    schwarzschild = 2.0 * GM_SUN_SI / C_SI ** 2
    assert abs(schwarzschild / FH_MSUN_IN_METRES - 2.0) < 1e-4


def check_lal_mtsun_agrees():
    """LALSuite's MTSUN_SI is FH's G M_sun / c^3."""
    try:
        import lal
    except ImportError:
        print("        (LALSuite absent, comparison skipped)")
        return
    assert abs(lal.MTSUN_SI - FH_MSUN_IN_SECONDS) / FH_MSUN_IN_SECONDS < 1e-5, (
        f"lal.MTSUN_SI = {lal.MTSUN_SI}")


def check_time_index_raising_flips_sign():
    """f^t = -f_t, f^x = f_x, from the (-,+,+,+) signature."""
    eta = np.diag([-1.0, 1.0, 1.0, 1.0])
    lower = np.array([3.0, 5.0, 7.0, 11.0])
    upper = eta @ lower
    assert upper[0] == -lower[0]
    assert np.array_equal(upper[1:], lower[1:])


def check_symmetrization_weight():
    """A_(ab) = (1/2)(A_ab + A_ba), so 2 d_(a xi_b) = d_a xi_b + d_b xi_a."""
    matrix = np.array([[1.0, 2.0], [4.0, 8.0]])
    symmetrized = 0.5 * (matrix + matrix.T)
    assert np.allclose(2.0 * symmetrized, matrix + matrix.T)
    assert not np.allclose(symmetrized, matrix + matrix.T)


CHECKS = [
    ("Sec. 1.1  1 second = 299,792,458 metres", check_second_in_metres),
    ("Sec. 1.1  1 M_sun = 1476.63 m = G M/c^2", check_msun_in_metres),
    ("Sec. 1.1  1 M_sun = 4.92549e-6 s = G M/c^3", check_msun_in_seconds),
    ("Sec. 1.1  the two M_sun conversions differ by c",
     check_the_two_conversions_differ_by_c),
    ("Sec. 1.1  1476.63 m is half the Schwarzschild radius",
     check_msun_is_half_the_schwarzschild_radius),
    ("Sec. 1.1  lal.MTSUN_SI matches G M_sun / c^3", check_lal_mtsun_agrees),
    ("Sec. 1.1  f^t = -f_t", check_time_index_raising_flips_sign),
    ("Sec. 1.1  A_(ab) carries the 1/2", check_symmetrization_weight),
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
