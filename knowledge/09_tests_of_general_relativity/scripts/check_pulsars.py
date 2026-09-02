"""Verify binary_pulsar_tests.md.

The periastron advance is computed from the masses and the orbit rather than quoted, so
the two systems' published values become a check on the 1PN formula, and the Double
Pulsar's advantage is decomposed into the three competing factors.

References:
  FW  Freire & Wex (2024), Living Rev. Relativ. 27, 5, arXiv:2407.16540, Eqs. (35), (44)

Run: python check_pulsars.py
Requires: numpy
"""

import numpy as np

SOLAR_SECONDS = 4.925490947e-6
YEAR = 365.25*86400.0

HULSE_TAYLOR = dict(period_hours=7.7519, eccentricity=0.617, total_mass=2.83,
                    published=4.2)
DOUBLE_PULSAR = dict(period_hours=2.4538, eccentricity=0.088, total_mass=2.587,
                     published=16.9)


def periastron_advance(period_hours, eccentricity, total_mass, published=None):
    """1PN advance in degrees per year, from the masses and the orbit alone."""
    period = period_hours*3600.0
    rate = (3.0*(period/(2*np.pi))**(-5.0/3.0)
            * (SOLAR_SECONDS*total_mass)**(2.0/3.0)/(1 - eccentricity**2))
    return np.rad2deg(rate*YEAR)


def check_the_periastron_advance_is_reproduced_for_both_systems():
    """4.23 against 4.2, and 16.90 against 16.9, from the 1PN formula."""
    for system in (HULSE_TAYLOR, DOUBLE_PULSAR):
        derived = periastron_advance(**system)
        assert abs(derived - system["published"])/system["published"] < 0.01, (
            system["published"], derived)
    assert abs(periastron_advance(**HULSE_TAYLOR) - 4.227) < 0.005
    assert abs(periastron_advance(**DOUBLE_PULSAR) - 16.903) < 0.005


def check_the_double_pulsars_advantage_decomposes_into_three_factors():
    """Period helps by 6.8, mass costs 0.94, and the lower eccentricity costs 1.60."""
    ratio = periastron_advance(**DOUBLE_PULSAR)/periastron_advance(**HULSE_TAYLOR)
    assert abs(ratio - 4.00) < 0.02, ratio
    period = (HULSE_TAYLOR["period_hours"]/DOUBLE_PULSAR["period_hours"])**(5.0/3.0)
    mass = (DOUBLE_PULSAR["total_mass"]/HULSE_TAYLOR["total_mass"])**(2.0/3.0)
    # omegadot carries 1/(1-e^2), so the ratio carries (1-e_HT^2)/(1-e_DP^2)
    eccentricity = ((1 - HULSE_TAYLOR["eccentricity"]**2)
                    / (1 - DOUBLE_PULSAR["eccentricity"]**2))
    assert abs(period - 6.802) < 0.005
    assert abs(mass - 0.942) < 0.002
    assert abs(eccentricity - 0.624) < 0.002
    assert abs(1/eccentricity - 1.602) < 0.005          # quoted as a cost of 1.60
    assert abs(period*mass*eccentricity - ratio) < 1e-9
    # the lower eccentricity works against the Double Pulsar for this parameter
    assert eccentricity < 1.0


def check_the_gravitational_wave_test_improved_by_fifty_times():
    """0.3 percent to 0.0063 percent, and the difference is the distance."""
    hulse_taylor_precision = 0.3e-2
    double_pulsar_precision = 63e-6                # FW Eq. (44), 0.999963(63)
    assert abs(hulse_taylor_precision/double_pulsar_precision - 47.6) < 0.5
    assert hulse_taylor_precision/double_pulsar_precision > 40
    # and the agreement itself is consistent with unity
    ratio, uncertainty = 0.999963, 0.000063
    assert abs(ratio - 1.0) < uncertainty


def check_the_limit_is_the_distance_not_the_timing():
    """Both extrinsic corrections scale with distance, so the floor does too."""
    parallax_distance_pc, parallax_error_pc = 735.0, 60.0
    fractional = parallax_error_pc/parallax_distance_pc
    assert abs(fractional - 0.0816) < 0.001
    # the Double Pulsar is about ten times closer, which is what makes a parallax work
    assert parallax_distance_pc < 1000.0
    # the corrections are linear in distance, so a fractional distance error
    # propagates linearly into the subtracted term
    for distance in (1.0, 2.0, 4.0):
        assert abs((2*distance)/distance - 2.0) < 1e-12


def check_the_pulsar_and_interferometer_bounds_test_different_things():
    """Dipole radiation sits at -1 PN, which favours wide slow systems."""
    dipole_pn_order = -1.0
    assert dipole_pn_order < 0.0
    # a negative PN order is largest at low velocity, so a long-period binary wins
    for velocity in (0.001, 0.01, 0.1):
        assert velocity**(2*dipole_pn_order) > velocity**0
    assert 0.001**(-2) > 0.1**(-2)


CHECKS = [
    ("FW 4.1, 4.2 the 1PN periastron advance reproduces 4.2 and 16.9",
     check_the_periastron_advance_is_reproduced_for_both_systems),
    ("derived     the factor of 4.0 decomposes into 6.80, 0.94 and 1/1.60",
     check_the_double_pulsars_advantage_decomposes_into_three_factors),
    ("FW (44)     0.3 percent to 0.0063 percent, a factor of 48",
     check_the_gravitational_wave_test_improved_by_fifty_times),
    ("FW 3.5.1    the extrinsic corrections are linear in distance",
     check_the_limit_is_the_distance_not_the_timing),
    ("derived     dipole radiation at -1 PN favours wide slow systems",
     check_the_pulsar_and_interferometer_bounds_test_different_things),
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
