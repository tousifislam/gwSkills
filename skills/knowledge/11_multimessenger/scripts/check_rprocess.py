"""Verify r_process_heating_and_the_kilonova_luminosity.md.

The late-time heating law is obtained as the asymptotic limit of the full fit rather
than treated as a separate expression, and the three exponents in the peak luminosity
are composed from the timescale and the decay index, so Metzger Eq. (24) becomes a
prediction rather than a quotation.

References:
  Metzger  Metzger (2020), Living Rev. Relativ. 23, 1, arXiv:1910.01617, Eqs. (21)-(25)

Run: python check_rprocess.py
Requires: numpy
"""

import numpy as np

SOLAR_MASS_G = 1.98892e33
LIGHT_CM = 2.99792458e10
DAY = 86400.0
SOLAR_LUMINOSITY = 3.828e33
BOLOMETRIC_SUN = 4.74

ONSET_TIME = 1.3            # s, Metzger Eq. (22)
ONSET_WIDTH = 0.11          # s
DECAY_INDEX = 1.3
MWEG_PER_GPC3 = 1.17e-2*1e9        # layer 08, merger_rate_densities.md


def peak_time(mass_msun, velocity_c, opacity, beta=3.0):
    mass = mass_msun*SOLAR_MASS_G
    return np.sqrt(3*mass*opacity/(4*np.pi*beta*velocity_c*LIGHT_CM*LIGHT_CM))


def heating_rate_full(time, efficiency=1.0):
    """Metzger Eq. (22), the Korobkin fit."""
    bracket = 0.5 - np.arctan((time - ONSET_TIME)/ONSET_WIDTH)/np.pi
    return 4e18*efficiency*bracket**DECAY_INDEX


def heating_rate_asymptotic(time, efficiency=1.0):
    """The large-t limit of Eq. (22), with no fitted constant."""
    return 4e18*efficiency*(ONSET_WIDTH/(np.pi*time))**DECAY_INDEX


def heating_rate_quoted(time, efficiency=1.0):
    """Metzger Eq. (23)."""
    return 2e10*efficiency*(time/DAY)**-DECAY_INDEX


def check_the_late_time_law_is_the_asymptotic_limit():
    """Eq. (23) is not a separate fit, and its 2e10 is a rounded 1.96e10."""
    derived = heating_rate_asymptotic(DAY)
    assert abs(derived - 1.96e10)/1.96e10 < 0.01, derived
    assert abs(derived - 2e10)/2e10 < 0.03
    # and the asymptotic form tracks the full expression from half a day onward
    for days in (0.5, 1.0, 5.0, 20.0):
        time = days*DAY
        assert abs(heating_rate_asymptotic(time)/heating_rate_full(time) - 1.0) < 1e-4


def check_the_heating_is_constant_before_the_r_process_ends():
    """The bracket saturates for t below t_0, which is the physical content."""
    early = [heating_rate_full(t) for t in (0.01, 0.1, 0.5)]
    assert max(early)/min(early) < 3.0
    # and falls steeply afterwards
    assert heating_rate_full(DAY)/heating_rate_full(1.0) < 1e-6


def check_the_luminosity_exponents_are_composed_not_fitted():
    """1 - 1.3/2, +1.3/2 and -1.3/2 give Metzger Eq. (24)'s 0.35, 0.65, -0.65."""
    assert abs((1 - DECAY_INDEX*0.5) - 0.35) < 1e-9
    assert abs((DECAY_INDEX*0.5) - 0.65) < 1e-9
    # verify numerically by scaling each input in turn
    base = peak_luminosity(1e-2, 0.1, 1.0)
    assert abs(np.log(peak_luminosity(2e-2, 0.1, 1.0)/base)/np.log(2) - 0.35) < 1e-6
    assert abs(np.log(peak_luminosity(1e-2, 0.2, 1.0)/base)/np.log(2) - 0.65) < 1e-6
    assert abs(np.log(peak_luminosity(1e-2, 0.1, 2.0)/base)/np.log(2) + 0.65) < 1e-6


def peak_luminosity(mass_msun, velocity_c, opacity, efficiency=0.5):
    """Arnett: L_peak = M edot(t_peak)."""
    return (mass_msun*SOLAR_MASS_G
            * heating_rate_quoted(peak_time(mass_msun, velocity_c, opacity), efficiency))


def check_the_normalisation_and_the_range():
    """1.14e41 against the quoted 1e41, and the same three-decade span."""
    reference = peak_luminosity(1e-2, 0.1, 1.0)
    assert abs(reference - 1.14e41)/1.14e41 < 0.02, reference
    assert abs(reference - 1e41)/1e41 < 0.2
    values = [peak_luminosity(mass, velocity, opacity)
              for mass in (1e-3, 1e-2, 0.1)
              for velocity in (0.1, 0.3)
              for opacity in (0.5, 30.0)]
    assert min(values) > 1e39 and min(values) < 1e40
    assert max(values) > 1e41 and max(values) < 1e42


def check_reading_a_mass_off_a_luminosity_cubes_the_error():
    """M ~ L^(1/0.35) = L^2.86, so a factor of two is seven."""
    exponent = 1.0/0.35
    assert abs(exponent - 2.857) < 0.002
    for factor, expected in ((1.5, 3.2), (2.0, 7.2), (3.0, 23.1)):
        assert abs(factor**exponent - expected) < 0.15, (factor, factor**exponent)
    # the weak dependence is a near-cancellation, not a small effect
    assert abs((1.0 - 0.65) - 0.35) < 1e-9


def check_the_light_curve_falls_by_sixty_in_a_week():
    """Two declines at once: the decay index and the thermalisation efficiency."""
    decay = (7.0/1.0)**DECAY_INDEX
    thermalisation = 0.5/0.1
    assert abs(decay - 12.6) < 0.1, decay
    assert abs(thermalisation - 5.0) < 1e-9
    assert abs(decay*thermalisation - 63.0) < 1.0
    # and a factor of 3 in eps_th alone propagates to 23 in an inferred mass
    assert abs(3.0**(1.0/0.35) - 23.1) < 0.15


def check_the_brightness_lands_where_at2017gfo_did():
    """Blue estimate -14.9 against an observed -15.7, a factor of two."""
    blue = peak_luminosity(1e-2, 0.2, 0.5)
    magnitude = BOLOMETRIC_SUN - 2.5*np.log10(blue/SOLAR_LUMINOSITY)
    assert abs(magnitude + 14.92) < 0.05, magnitude
    observed = -15.7
    assert abs(magnitude - observed) < 1.0
    # 0.8 magnitudes is a factor of about two in luminosity
    assert abs(10**(0.8/2.5) - 2.09) < 0.02
    # the red component is nearly three magnitudes fainter and much later
    red = peak_luminosity(1e-2, 0.2, 30.0)
    red_magnitude = BOLOMETRIC_SUN - 2.5*np.log10(red/SOLAR_LUMINOSITY)
    assert red_magnitude - magnitude > 2.5


def check_the_r_process_budget_closes_to_a_factor_of_a_few():
    """Sufficient to make mergers the leading candidate, too loose to exclude others."""
    required = 1e4/1e10                # Msun per yr per galaxy
    assert abs(required - 1e-6) < 1e-12
    ratios = []
    for rate_per_gpc3 in (300.0, 1000.0):
        per_mweg = rate_per_gpc3/MWEG_PER_GPC3
        for yield_msun in (0.01, 0.05):
            ratios.append(per_mweg*yield_msun/required)
    assert min(ratios) > 0.2, ratios
    assert max(ratios) < 10.0, ratios
    # a factor of a few either way, which is sufficiency and not exclusion
    assert max(ratios)/min(ratios) > 10


def check_gw170817_needed_the_disk_outflow():
    """Too much mass and too slow for dynamical ejection, on Metzger's own table."""
    observed_mass, observed_velocity = 0.02, 0.1
    dynamical_max_mass, dynamical_min_velocity = 1e-2, 0.15
    assert observed_mass > dynamical_max_mass
    assert observed_velocity < dynamical_min_velocity
    # the disk outflow covers both
    disk_max_mass, disk_velocity_range = 0.1, (0.03, 0.1)
    assert disk_max_mass > observed_mass
    assert disk_velocity_range[0] <= observed_velocity <= disk_velocity_range[1]
    # and GRMHD unbinds about 40 percent of a torus up to 0.2 Msun
    assert abs(0.4*0.2 - 0.08) < 1e-9
    assert 0.08 > observed_mass


CHECKS = [
    ("Metzger (23) the late-time law is the asymptotic limit, 1.96e10",
     check_the_late_time_law_is_the_asymptotic_limit),
    ("Metzger (22) heating is constant until the r-process ends",
     check_the_heating_is_constant_before_the_r_process_ends),
    ("Metzger (24) 0.35, 0.65 and -0.65 are composed, not fitted",
     check_the_luminosity_exponents_are_composed_not_fitted),
    ("Metzger (24) 1.14e41 against the quoted 1e41, over the same span",
     check_the_normalisation_and_the_range),
    ("derived     M ~ L^2.86, so a factor of two in L is seven in mass",
     check_reading_a_mass_off_a_luminosity_cubes_the_error),
    ("derived     the light curve falls by 63 in its first week",
     check_the_light_curve_falls_by_sixty_in_a_week),
    ("derived     the blue estimate lands within 0.8 mag of AT2017gfo",
     check_the_brightness_lands_where_at2017gfo_did),
    ("layer 08    the r-process budget closes to a factor of a few",
     check_the_r_process_budget_closes_to_a_factor_of_a_few),
    ("Metzger 5   GW170817 needed the disk outflow, on mass and velocity",
     check_gw170817_needed_the_disk_outflow),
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
