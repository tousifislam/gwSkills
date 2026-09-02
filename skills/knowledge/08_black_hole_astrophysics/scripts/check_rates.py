"""Verify merger_rate_densities.md.

The mass weighting of a detected catalogue is derived from the chirp scaling rather
than asserted, which is what makes the rate and the mass function one inference, and
the unit conversions are carried out so the factors are on the record.

References:
  MB  Mandel & Broekgaarden (2022), Living Rev. Relativ. 25, 1, arXiv:2107.14239, Sec. 2

Run: python check_rates.py
Requires: numpy
"""

import numpy as np

MWEG_PER_MPC3 = 1.17e-2
LSUN_B_PER_MWEG = 1.7e10
SUPERNOVA_RATE = 1.06e5          # Gpc^-3 yr^-1


def volume_weighting(chirp_mass_factor):
    """SNR ~ Mc^(5/6)/D, so horizon ~ Mc^(5/6) and volume ~ Mc^(5/2)."""
    return chirp_mass_factor**2.5


def check_a_factor_of_two_in_chirp_mass_is_six_in_volume():
    """Which is why a detected catalogue is not the underlying population."""
    assert abs(volume_weighting(2.0) - 5.657) < 0.005
    assert abs(volume_weighting(1.5) - 2.756) < 0.005
    assert abs(volume_weighting(3.0) - 15.588) < 0.005
    # the horizon is the 5/6 power, the volume its cube
    assert abs(2.0**(5.0/6.0) - 1.782) < 0.001
    assert abs((2.0**(5.0/6.0))**3 - volume_weighting(2.0)) < 1e-9


def check_the_mweg_conversion():
    """1.17e-2 per Mpc^3 is 1.17e7 per Gpc^3, so per-MWEG-per-Myr is x11.7."""
    per_gpc3 = MWEG_PER_MPC3*1e9
    assert abs(per_gpc3 - 1.17e7) < 1e3
    # a rate R per MWEG per Myr becomes R * 1.17e7 * 1e-6 per Gpc^3 per yr
    factor = per_gpc3*1e-6
    assert abs(factor - 11.7) < 0.01
    for rate_per_mweg_per_myr in (1.0, 10.0, 100.0):
        converted = rate_per_mweg_per_myr*factor
        assert abs(converted/rate_per_mweg_per_myr - 11.7) < 0.01
    # a hundred per MWEG per Myr, the classic binary neutron star figure,
    # is about a thousand per Gpc^3 per year
    assert abs(100.0*factor - 1170.0) < 1.0


def check_the_supernova_fraction_conversion():
    """A rate quoted as a fraction of core collapses."""
    for fraction, expected in ((1e-4, 10.6), (1e-3, 106.0)):
        assert abs(fraction*SUPERNOVA_RATE - expected) < 0.1


def check_the_time_unit_is_where_the_errors_happen():
    """Getting Myr wrong is a further factor of a million on top of 11.7."""
    per_gpc3 = MWEG_PER_MPC3*1e9
    with_myr = per_gpc3*1e-6
    without_myr = per_gpc3
    assert abs(without_myr/with_myr - 1e6) < 1.0
    assert with_myr < 100.0
    assert without_myr > 1e6


def check_sensitivity_beats_rate_in_a_detection_forecast():
    """N = R V T, and V goes as D^3, so the two uncertainties are not comparable."""
    for factor in (1.5, 2.0, 3.0):
        rate_effect = factor
        distance_effect = factor**3
        assert distance_effect > rate_effect
    assert abs(2.0**3 - 8.0) < 1e-9
    # a factor of two in each: two against eight
    assert 2.0**3/2.0 == 4.0


def check_the_banded_rate_avoids_the_weighting():
    """Which is why a 20 to 30 Msun rate is quoted separately from a total."""
    band_low, band_high = 20.0, 30.0
    within_band = volume_weighting(band_high/band_low)
    assert abs(within_band - 2.756) < 0.005
    # the weighting across the whole black hole mass range is far larger
    across_range = volume_weighting(50.0/5.0)
    assert across_range/within_band > 100
    # and the two published banded values overlap, as a measurement should
    roulet_low, roulet_high = 1.5, 5.3
    lvk_central = 3.7
    assert roulet_low < lvk_central < roulet_high


CHECKS = [
    ("derived     a factor of two in chirp mass is 5.66 in volume",
     check_a_factor_of_two_in_chirp_mass_is_six_in_volume),
    ("MB 2        per MWEG per Myr converts by 11.7",
     check_the_mweg_conversion),
    ("MB 2        a fraction of core collapses converts by 1.06e5",
     check_the_supernova_fraction_conversion),
    ("derived     the time unit is a further factor of a million",
     check_the_time_unit_is_where_the_errors_happen),
    ("derived     sensitivity enters cubed and rate linearly",
     check_sensitivity_beats_rate_in_a_detection_forecast),
    ("MB 6        a banded rate removes the mass weighting",
     check_the_banded_rate_avoids_the_weighting),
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
