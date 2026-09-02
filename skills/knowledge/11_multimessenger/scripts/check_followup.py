"""Verify counterpart_searches_and_the_galaxy_count.md and
what_emits_light_and_what_does_not.md.

The searchable volume is built from the solid angle and the distance shell, so the
galaxy count is derived rather than asserted, and the tidal-disruption condition is
compared against the Kerr innermost stable orbit so the spin requirement falls out
instead of being quoted.

References:
  NA     Nicholl & Andreoni (2024), arXiv:2410.18274
  Corsi  Corsi et al. (2024), Front. Astron. Space Sci. 11, 1386748
  SPBWKB Singhal et al. (2022), arXiv:2204.05648
  KST    Kyutoku, Shibata & Taniguchi (2021), arXiv:2110.06218, Eq. (14)

Run: python check_followup.py
Requires: numpy
"""

import numpy as np

SKY_DEG2 = 41252.96
GALAXY_DENSITY = 5e-3          # Mpc^-3, above roughly a tenth of L*
SOLAR_GM_KM = 1.476625038      # G Msun / c^2 in km


def searchable_volume(area_deg2, distance, half_width):
    inner = max(distance - half_width, 0.0)
    outer = distance + half_width
    return (area_deg2 / SKY_DEG2) * (4 * np.pi / 3) * (outer ** 3 - inner ** 3)


def check_gw170817_had_one_candidate_galaxy():
    """28 deg^2 at 40 Mpc is a volume of 221 Mpc^3."""
    volume = searchable_volume(28.0, 40.0, 8.0)
    assert abs(volume - 221.0) < 2.0, volume
    assert volume * GALAXY_DENSITY < 2.0
    # the LIGO-only map held about eight, which is still a tractable list
    ligo_only = searchable_volume(190.0, 40.0, 8.0)
    assert 6 < ligo_only * GALAXY_DENSITY < 10
    # so the Virgo null was worth a factor of seven in the candidate list
    assert abs(ligo_only / volume - 190.0 / 28.0) < 1e-9 * (190.0 / 28.0)


def check_a_typical_o3_candidate_had_fifteen_hundred():
    """Galaxy targeting is not a strategy at 200 Mpc."""
    volume = searchable_volume(200.0, 200.0, 60.0)
    count = volume * GALAXY_DENSITY
    assert abs(count - 1506.0) < 20.0, count
    assert count > 1000


def check_the_advantage_was_a_factor_of_more_than_a_thousand():
    """Area times distance cubed, and GW170817 won on both."""
    favourable = searchable_volume(28.0, 40.0, 8.0)
    typical = searchable_volume(200.0, 200.0, 60.0)
    assert abs(typical / favourable - 1363.0) < 20.0, typical / favourable
    # distance enters cubed, so it is the larger of the two factors
    area_factor = 200.0 / 28.0
    assert (typical / favourable) / area_factor > area_factor


def check_the_volume_scales_as_area_times_distance_cubed():
    """Doubling the distance costs eight times more than doubling the area."""
    base = searchable_volume(100.0, 100.0, 30.0)
    wider = searchable_volume(200.0, 100.0, 30.0)
    further = searchable_volume(100.0, 200.0, 60.0)
    assert abs(wider / base - 2.0) < 1e-9
    assert abs(further / base - 8.0) < 1e-9


def check_the_ten_square_degree_target_is_one_rubin_pointing():
    """Corsi's requirement was reverse-engineered from an instrument."""
    rubin_fov = 9.6
    assert abs(10.0 / rubin_fov - 1.04) < 0.01
    # against the telescope that actually found GW170817
    swope_fov = 0.25
    assert 200.0 / swope_fov == 800.0
    assert 200.0 / rubin_fov < 25.0
    assert (200.0 / swope_fov) / (200.0 / rubin_fov) > 38.0


def kerr_isco(spin):
    """Bardeen, Press & Teukolsky prograde ISCO in units of GM/c^2."""
    first = 1 + (1 - spin ** 2) ** (1 / 3) * ((1 + spin) ** (1 / 3)
                                              + (1 - spin) ** (1 / 3))
    second = np.sqrt(3 * spin ** 2 + first ** 2)
    return 3 + second - np.sign(spin) * np.sqrt((3 - first) * (3 + first + 2 * second))


FLUID_ROCHE_COEFFICIENT = 2.42          # incompressible-body tidal radius


def max_mass_ratio(spin, mass_ns=1.4, radius_km=12.0,
                   coefficient=FLUID_ROCHE_COEFFICIENT):
    """q below which the neutron star disrupts outside the ISCO.

    q_max goes as C_t^(3/2), where C_t is the coefficient in
    r_tidal = C_t R_NS (M_BH/M_NS)^(1/3).  Version 0.1.0 of
    what_emits_light_and_what_does_not.md set C_t = 1 and concluded that a non-spinning
    black hole never disrupts; that was wrong by a factor of 3.77.
    """
    compactness = mass_ns * SOLAR_GM_KM / radius_km
    return (coefficient / (compactness * kerr_isco(spin))) ** 1.5


def check_the_kerr_isco_is_reproduced():
    """Six for Schwarzschild, and shrinking with prograde spin."""
    assert abs(kerr_isco(0.0) - 6.0) < 1e-9
    assert abs(kerr_isco(0.9) - 2.3209) < 1e-3
    assert abs(kerr_isco(0.99) - 1.4545) < 1e-3
    for spin in (0.1, 0.3, 0.5, 0.7, 0.9):
        assert kerr_isco(spin) < kerr_isco(spin - 0.1)


def check_the_tidal_coefficient_enters_as_the_three_halves_power():
    """The correction: setting C_t = 1 moves q_max by 3.77, not by tens of percent."""
    naive = max_mass_ratio(0.0, coefficient=1.0)
    correct = max_mass_ratio(0.0)
    assert abs(naive - 0.95) < 0.02, naive
    assert abs(correct - 3.58) < 0.02, correct
    # q_max = (C_t / (C r_ISCO))^(3/2), so the coefficient enters to the 3/2 power
    assert abs(correct / naive - FLUID_ROCHE_COEFFICIENT ** 1.5) < 1e-9
    assert abs(FLUID_ROCHE_COEFFICIENT ** 1.5 - 3.765) < 0.001
    # and it is emphatically not "tens of percent"
    assert correct / naive > 3.0
    # the withdrawn claim was that q_max(0) sits below one.  It does not.
    assert correct > 1.0


def check_a_non_spinning_black_hole_disrupts_up_to_about_four():
    """The corrected threshold, and what spin buys above it."""
    limit = max_mass_ratio(0.0)
    assert abs(limit - 3.58) < 0.02, limit
    assert 3.0 < limit < 4.0
    assert abs(max_mass_ratio(0.9) - 14.89) < 0.05
    assert max_mass_ratio(0.9) / limit > 4.0


def check_the_observed_nsbh_events_are_dark_but_only_just():
    """Both exceed q_max(0), but modest spin would have sufficed."""
    thresholds = {}
    for name, mass_ratio in (("GW200105", 6.0), ("GW200115", 4.7)):
        assert mass_ratio > max_mass_ratio(0.0)
        thresholds[name] = min(spin for spin in np.arange(0.0, 1.0, 0.001)
                               if max_mass_ratio(spin) >= mass_ratio)
    assert abs(thresholds["GW200105"] - 0.49) < 0.01, thresholds
    assert abs(thresholds["GW200115"] - 0.29) < 0.01, thresholds
    assert all(value < 0.6 for value in thresholds.values())


def check_the_threshold_measures_the_neutron_star_radius():
    """q_max scales as R^(3/2), across the range the equation of state allows."""
    limits = {radius: max_mass_ratio(0.0, radius_km=radius)
              for radius in (11.0, 12.0, 13.5)}
    assert abs(limits[11.0] - 3.14) < 0.02, limits
    assert abs(limits[12.0] - 3.58) < 0.02, limits
    assert abs(limits[13.5] - 4.27) < 0.02, limits
    ordered = [limits[r] for r in (11.0, 12.0, 13.5)]
    assert all(b > a for a, b in zip(ordered, ordered[1:]))
    assert abs(limits[13.5] / limits[11.0] - (13.5 / 11.0) ** 1.5) < 1e-6
    assert abs((13.5 / 11.0) ** 1.5 - 1.360) < 0.001
    assert 3.0 < limits[12.0] < 6.0


def check_against_the_independent_mass_shedding_condition():
    """KST Eq. (14): disruption must sit below mass shedding, and does, by 15 to 20 percent."""
    for spin, coefficient in ((0.0, 4.6), (0.5, 7.8), (0.9, 19.0)):
        shedding = coefficient * (12.0 / 10.0) ** 1.5 / 1.4
        disruption = max_mass_ratio(spin)
        assert disruption < shedding, (spin, disruption, shedding)
        assert 0.78 < disruption / shedding < 0.87, (spin, disruption / shedding)
    # the naive coefficient would have sat a factor of four below instead
    naive = max_mass_ratio(0.0, coefficient=1.0)
    assert naive / (4.6 * (12.0 / 10.0) ** 1.5 / 1.4) < 0.25


def check_grb_170817a_was_thousands_of_times_underluminous():
    """It was detectable only because it was seventy times closer than its population."""
    near, far = 40.0, 2900.0                  # Mpc, GW170817 and z ~ 0.5
    assert abs((far / near) ** 2 - 5256.0) < 20.0
    assert abs(far / near - 72.5) < 0.1
    assert (far / near) ** 2 > 1000


CHECKS = [
    ("derived     GW170817's final map held one candidate galaxy",
     check_gw170817_had_one_candidate_galaxy),
    ("derived     a typical O3 candidate held fifteen hundred",
     check_a_typical_o3_candidate_had_fifteen_hundred),
    ("derived     the GW170817 advantage was 1363 in volume",
     check_the_advantage_was_a_factor_of_more_than_a_thousand),
    ("derived     volume goes as area times distance cubed",
     check_the_volume_scales_as_area_times_distance_cubed),
    ("Corsi 4     the 10 deg^2 target is one Rubin pointing",
     check_the_ten_square_degree_target_is_one_rubin_pointing),
    ("derived     the Kerr prograde ISCO, 6 to 1.45",
     check_the_kerr_isco_is_reproduced),
    ("CORRECTION  the tidal coefficient enters as C_t^(3/2): a factor of 3.77",
     check_the_tidal_coefficient_enters_as_the_three_halves_power),
    ("derived     a non-spinning black hole disrupts up to q ~ 3.6",
     check_a_non_spinning_black_hole_disrupts_up_to_about_four),
    ("derived     GW200105 and GW200115 dark, but only just",
     check_the_observed_nsbh_events_are_dark_but_only_just),
    ("derived     q_max scales as R^(3/2), a nuclear-physics probe",
     check_the_threshold_measures_the_neutron_star_radius),
    ("KST (14)    disruption sits 15 to 20 percent below mass shedding",
     check_against_the_independent_mass_shedding_condition),
    ("NA 3(a)     GRB 170817A was 5000 times underluminous",
     check_grb_170817a_was_thousands_of_times_underluminous),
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
