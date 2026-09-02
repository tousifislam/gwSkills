"""Verify tidal_phase_and_the_love_number.md.

The measurability of a 5PN effect is derived from the size of the tidal coefficient
rather than asserted, and the accumulated phase is integrated so that "a radian" is a
computed number.

References:
  ADB  Abac, Dietrich, Buonanno et al. (2024), arXiv:2311.07456
  CRJ  Colleoni, Ramis Vidal, Johnson-McDaniel et al. (2025), arXiv:2311.15978

Run: python check_tidal.py
Requires: numpy
"""

import numpy as np

SOLAR_SECONDS = 4.925490947e-6
TOTAL_MASS = 2.7                 # GW170817-like, solar masses
LEADING_COEFFICIENT = 39.0/2.0


def expansion_parameter(frequency, total_mass_msun=TOTAL_MASS):
    return (np.pi*total_mass_msun*SOLAR_SECONDS*frequency)**(2.0/3.0)


def check_the_suppression_is_real():
    """x^5 at the top of the band is 2.5e-5, so a natural coefficient is invisible."""
    x = expansion_parameter(1000.0)
    assert abs(x - 0.1204) < 1e-3, x
    assert abs(x**5 - 2.53e-5) < 1e-7, x**5
    # and at the bottom of the band it is eleven orders down
    assert expansion_parameter(20.0)**5 < 1e-10


def check_the_coefficient_is_what_rescues_it():
    """(39/2) Lambda is of order 1e4 for a realistic neutron star."""
    for deformability, expected in ((100, 1950), (400, 7800), (1000, 19500)):
        assert abs(LEADING_COEFFICIENT*deformability - expected) < 1
    # so the effective 5PN coefficient is four orders above natural size
    assert LEADING_COEFFICIENT*400 > 1e3
    # and the product is a twenty percent phase correction at 1000 Hz
    correction = LEADING_COEFFICIENT*400*expansion_parameter(1000.0)**5
    assert abs(correction - 0.197) < 0.005, correction


def tidal_phase(frequency, deformability):
    """Leading tidal contribution to the SPA phase, in radians."""
    x = expansion_parameter(frequency)
    return (3.0/128.0)*x**(-2.5)*(-LEADING_COEFFICIENT*deformability*x**5)


def check_the_accumulated_phase_is_of_order_a_radian():
    """Which is what makes it measurable at high signal-to-noise."""
    for deformability, expected in ((400, 0.918), (1000, 2.296)):
        accumulated = abs(tidal_phase(1000.0, deformability)
                          - tidal_phase(20.0, deformability))
        assert abs(accumulated - expected) < 0.01, (deformability, accumulated)
    # zero deformability gives zero, as it must for a black hole
    assert tidal_phase(1000.0, 0.0) == 0.0
    # and the dependence is exactly linear in Lambda
    assert abs(tidal_phase(1000.0, 800.0)/tidal_phase(1000.0, 400.0) - 2.0) < 1e-12


def check_the_information_is_all_at_high_frequency():
    """The tidal phase grows as f^(10/3), so the band edge decides the measurement."""
    low = abs(tidal_phase(400.0, 400.0) - tidal_phase(20.0, 400.0))
    full = abs(tidal_phase(1000.0, 400.0) - tidal_phase(20.0, 400.0))
    assert low/full < 0.5
    # the scaling: Psi_tidal ~ x^(5/2) ~ f^(5/3) times the Newtonian x^(-5/2)
    ratio = tidal_phase(1000.0, 400.0)/tidal_phase(400.0, 400.0)
    assert abs(ratio - (1000.0/400.0)**(5.0/3.0)) < 1e-9
    assert abs((1000.0/400.0)**(5.0/3.0) - 4.60) < 0.01


def check_a_black_hole_has_no_tidal_term():
    """Which is what makes the measurement a matter diagnostic."""
    for frequency in (20.0, 200.0, 1000.0):
        assert tidal_phase(frequency, 0.0) == 0.0


CHECKS = [
    ("derived     x^5 = 2.5e-5 at 1000 Hz, so 5PN really is suppressed",
     check_the_suppression_is_real),
    ("derived     (39/2) Lambda ~ 7800 is what rescues it",
     check_the_coefficient_is_what_rescues_it),
    ("derived     0.92 radians accumulated for Lambda = 400",
     check_the_accumulated_phase_is_of_order_a_radian),
    ("derived     the tidal phase grows as f^(5/3), so the band edge decides",
     check_the_information_is_all_at_high_frequency),
    ("derived     a black hole contributes exactly zero",
     check_a_black_hole_has_no_tidal_term),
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
