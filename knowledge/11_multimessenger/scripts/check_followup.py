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


def max_mass_ratio(spin, mass_ns=1.4, radius_km=12.0):
    """q below which the neutron star disrupts outside the ISCO."""
    compactness = mass_ns * SOLAR_GM_KM / radius_km
    return (1.0 / (compactness * kerr_isco(spin))) ** 1.5


def check_the_kerr_isco_is_reproduced():
    """Six for Schwarzschild, and shrinking with prograde spin."""
    assert abs(kerr_isco(0.0) - 6.0) < 1e-9
    assert abs(kerr_isco(0.9) - 2.3209) < 1e-3
    assert abs(kerr_isco(0.99) - 1.4545) < 1e-3
    for spin in (0.1, 0.3, 0.5, 0.7, 0.9):
        assert kerr_isco(spin) < kerr_isco(spin - 0.1)


def check_a_non_spinning_black_hole_never_disrupts():
    """q_max falls below one, and the black hole is the heavier object by definition."""
    limit = max_mass_ratio(0.0)
    assert abs(limit - 0.95) < 0.02, limit
    assert limit < 1.0
    # spin is what makes emission possible at all
    assert max_mass_ratio(0.9) > 3.5
    assert abs(max_mass_ratio(0.9) - 3.96) < 0.05
    # and even then a heavy black hole produces nothing
    assert max_mass_ratio(0.9) * 1.4 < 6.0


def check_the_observed_nsbh_events_were_predicted_dark():
    """GW200105 and GW200115 sat at mass ratios well past the limit."""
    for mass_ratio in (6.0, 4.7):
        assert mass_ratio > max_mass_ratio(0.5)
        assert mass_ratio > max_mass_ratio(0.0)
    # only a near-extremal spin would have helped
    assert max_mass_ratio(0.99) > 4.7


def check_the_threshold_measures_the_neutron_star_radius():
    """The condition straddles the range of radii the equation of state allows."""
    assert max_mass_ratio(0.0, radius_km=12.0) < 1.0
    assert max_mass_ratio(0.0, radius_km=13.5) > 1.0
    # and the ordering is monotone, so it is a clean measurement in principle
    limits = [max_mass_ratio(0.9, radius_km=r) for r in (11.0, 12.0, 13.5)]
    assert all(b > a for a, b in zip(limits, limits[1:]))
    assert abs(limits[0] - 3.47) < 0.05
    assert abs(limits[2] - 4.72) < 0.05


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
    ("derived     a non-spinning black hole never disrupts a neutron star",
     check_a_non_spinning_black_hole_never_disrupts),
    ("derived     GW200105 and GW200115 were predicted dark",
     check_the_observed_nsbh_events_were_predicted_dark),
    ("derived     the disruption threshold measures the neutron star radius",
     check_the_threshold_measures_the_neutron_star_radius),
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
