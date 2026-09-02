"""Verify kilonova_timescales_and_the_opacity_split.md.

The peak timescale is evaluated from Metzger's closed form rather than from his quoted
normalisation, so the beta = 3 convention is checked rather than assumed, and the
adiabatic-loss factor is computed so that "radioactivity is not optional" has a number.

References:
  Metzger  Metzger (2020), Living Rev. Relativ. 23, 1, arXiv:1910.01617, Eqs. (6)-(8)

Run: python check_kilonova.py
Requires: numpy
"""

import numpy as np

SOLAR_MASS_G = 1.98892e33
LIGHT_CM = 2.99792458e10
DAY = 86400.0
MERGER_RADIUS_CM = 1e6
BLUE_OPACITY = 0.5
RED_OPACITY = 30.0


def peak_time(mass_msun, velocity_c, opacity, beta=3.0):
    """Metzger Eq. (7): diffusion time equals expansion time."""
    mass = mass_msun*SOLAR_MASS_G
    velocity = velocity_c*LIGHT_CM
    return np.sqrt(3*mass*opacity/(4*np.pi*beta*velocity*LIGHT_CM))


def check_the_closed_form_reproduces_the_quoted_normalisation():
    """1.54 d against Metzger's 1.6 d, with beta = 3."""
    reference = peak_time(1e-2, 0.1, 1.0)/DAY
    assert abs(reference - 1.536) < 0.005, reference
    assert abs(reference - 1.6)/1.6 < 0.05
    # beta is the density-profile constant and it matters
    assert abs(peak_time(1e-2, 0.1, 1.0, beta=1.0)/DAY - 2.660) < 0.005


def check_every_dependence_is_a_square_root():
    """Four times the mass is twice the duration, and so on."""
    base = peak_time(1e-2, 0.1, 1.0)
    assert abs(peak_time(4e-2, 0.1, 1.0)/base - 2.0) < 1e-9
    assert abs(peak_time(1e-2, 0.4, 1.0)/base - 0.5) < 1e-9
    assert abs(peak_time(1e-2, 0.1, 4.0)/base - 2.0) < 1e-9


def check_the_opacity_split_is_a_square_root_of_sixty():
    """A factor of 60 in opacity is 7.75 in timescale, one day against one week."""
    blue = peak_time(1e-2, 0.2, BLUE_OPACITY)/DAY
    red = peak_time(1e-2, 0.2, RED_OPACITY)/DAY
    assert abs(blue - 0.77) < 0.01, blue
    assert abs(red - 5.95) < 0.02, red
    assert abs(red/blue - np.sqrt(RED_OPACITY/BLUE_OPACITY)) < 1e-9
    assert abs(np.sqrt(60.0) - 7.746) < 0.001
    # which is Metzger's stated range of about a day to about a week
    assert 0.5 < blue < 1.5
    assert 4.0 < red < 8.0


def check_adiabatic_expansion_removes_nine_orders_of_magnitude():
    """So the merger's own heat cannot power the transient."""
    losses = {}
    for tag, opacity in (("blue", BLUE_OPACITY), ("red", RED_OPACITY)):
        radius = 0.2*LIGHT_CM*peak_time(1e-2, 0.2, opacity)
        losses[tag] = MERGER_RADIUS_CM/radius
    assert abs(losses["blue"] - 2.51e-9) < 0.05e-9, losses
    assert abs(losses["red"] - 3.25e-10) < 0.1e-10, losses
    for value in losses.values():
        assert value < 1e-8
    # the redder component expands further, so it loses more
    assert losses["red"] < losses["blue"]


def check_ten_hours_is_most_of_the_blue_rise():
    """GW170817's campaign began 10 hours late, which the red component forgives."""
    delay_days = 10.0/24.0
    blue = peak_time(1e-2, 0.2, BLUE_OPACITY)/DAY
    red = peak_time(1e-2, 0.2, RED_OPACITY)/DAY
    assert abs(delay_days/blue - 0.543) < 0.01
    assert abs(delay_days/red - 0.070) < 0.005
    assert delay_days/blue > 0.5
    assert delay_days/red < 0.1
    # so the same delay costs the two components very differently
    assert (delay_days/blue)/(delay_days/red) > 7.0


def check_only_two_ejecta_components_survive_in_a_black_hole_merger():
    """Metzger Table 2: the polar shocked component needs two surfaces."""
    components = {"tidal tails": True, "polar shocked": False,
                  "magnetar wind": False, "disk outflows": True}
    assert sum(components.values()) == 2
    assert components["tidal tails"] and components["disk outflows"]
    assert not components["polar shocked"]
    # and the velocity range across all four spans a factor of about thirty
    velocities = [0.03, 1.0]
    assert velocities[1]/velocities[0] > 30


CHECKS = [
    ("Metzger (7) the closed form gives 1.54 d against the quoted 1.6",
     check_the_closed_form_reproduces_the_quoted_normalisation),
    ("derived     every dependence in t_peak is a square root",
     check_every_dependence_is_a_square_root),
    ("derived     60 in opacity is 7.75 in timescale, a day against a week",
     check_the_opacity_split_is_a_square_root_of_sixty),
    ("derived     adiabatic expansion removes nine orders of magnitude",
     check_adiabatic_expansion_removes_nine_orders_of_magnitude),
    ("derived     ten hours is 54 percent of the blue rise and 7 of the red",
     check_ten_hours_is_most_of_the_blue_rise),
    ("Metzger T2  only tidal and disk ejecta survive without a second surface",
     check_only_two_ejecta_components_survive_in_a_black_hole_merger),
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
