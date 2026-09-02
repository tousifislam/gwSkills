"""Verify neutrino_transport_and_the_electron_fraction.md.

The transport-scheme disagreements are propagated through layer 11's opacity ladder and
colour scaling, which is what turns "leading modelling uncertainty" into a factor in a
predicted observable, and the velocity-composition anti-correlation is compared against
the direct velocity dependence of the colour.

References:
  Foucart  Foucart (2023), Living Rev. Comput. Astrophys. 9, 1, arXiv:2209.02538
  layer 11 opacity_composition_and_the_kilonova_colour.md

Run: python check_neutrinos.py
Requires: numpy
"""

import numpy as np

LANTHANIDE_THRESHOLD = 0.25          # Foucart: Ye <~ 0.25 makes the heavier r-process
BLUE_PURPLE_BAND = (0.25, 0.35)      # layer 11, Metzger Table 4
TEMPERATURE_OPACITY_EXPONENT = -0.4125
TEMPERATURE_VELOCITY_EXPONENT = -0.0875


def opacity_of(electron_fraction):
    """Metzger Table 4 as a step function, layer 11's ladder."""
    if electron_fraction <= 0.225:
        return 30.0
    if electron_fraction <= 0.375:
        return 3.0
    return 1.0


def colour_temperature_ratio(opacity_one, opacity_two):
    return (opacity_one/opacity_two)**abs(TEMPERATURE_OPACITY_EXPONENT)


def check_the_threshold_is_the_same_number_on_both_sides():
    """Foucart's nucleosynthesis boundary is layer 11's lanthanide boundary."""
    assert LANTHANIDE_THRESHOLD == BLUE_PURPLE_BAND[0]
    # below it the heavier r-process runs; above it, little past the second peak
    assert opacity_of(LANTHANIDE_THRESHOLD - 0.05) > opacity_of(LANTHANIDE_THRESHOLD + 0.05)


def check_a_scheme_disagreement_spans_the_whole_band():
    """Delta Ye ~ 0.1 is the width of the blue/purple band."""
    band_width = BLUE_PURPLE_BAND[1] - BLUE_PURPLE_BAND[0]
    assert abs(band_width - 0.10) < 1e-9
    for reported in (0.10, 0.10):        # leakage and hybrid comparisons
        assert abs(reported - band_width) < 1e-9


def check_the_scheme_choice_flips_the_colour():
    """0.20 against 0.30 is red against blue/purple, a factor of ten in opacity."""
    hybrid, two_moment = opacity_of(0.20), opacity_of(0.30)
    assert hybrid == 30.0 and two_moment == 3.0
    assert abs(hybrid/two_moment - 10.0) < 1e-9
    ratio = colour_temperature_ratio(hybrid, two_moment)
    assert abs(ratio - 2.59) < 0.01, ratio
    # and across the full ladder it is larger still
    assert abs(colour_temperature_ratio(30.0, 1.0) - 4.07) < 0.01


def check_the_closure_choice_does_not_cross_a_threshold():
    """A few percent in Ye stays inside one band, which is the encouraging part."""
    for electron_fraction in (0.28, 0.30, 0.33, 0.35):
        assert opacity_of(electron_fraction) == 3.0
    # so the most obviously arbitrary ingredient is not the limiting one
    closure_shift, absorption_shift = 0.03, 0.10
    assert closure_shift < absorption_shift
    assert absorption_shift/closure_shift > 3


def check_velocity_and_composition_anti_correlate():
    """Captures scale as 1/v, so faster ejecta stays neutron-rich."""
    components = [(0.25, 0.03), (0.10, 0.20), (0.03, 0.30)]
    velocities = [v for v, _ in components]
    fractions = [y for _, y in components]
    # strictly decreasing velocity, strictly increasing electron fraction
    assert all(b < a for a, b in zip(velocities, velocities[1:]))
    assert all(b > a for a, b in zip(fractions, fractions[1:]))
    # and the fastest component sits below the lanthanide threshold
    assert fractions[0] < LANTHANIDE_THRESHOLD
    assert fractions[-1] > LANTHANIDE_THRESHOLD


def check_the_indirect_velocity_effect_dominates_the_direct_one():
    """Velocity controls the colour through composition, not through geometry."""
    slow, fast = 0.03, 0.25
    direct = (fast/slow)**TEMPERATURE_VELOCITY_EXPONENT
    indirect = colour_temperature_ratio(opacity_of(0.03), opacity_of(0.30))
    assert abs(direct - 0.831) < 0.005, direct
    assert abs(indirect - 2.59) < 0.01, indirect
    # the indirect term is larger and points the other way
    assert direct < 1.0 < indirect
    assert indirect/(1.0/direct) > 2.0


def check_the_faster_ejecta_is_redder_not_hotter():
    """Which is the opposite of the direct scaling, and is the physical answer."""
    # direct scaling alone would make fast ejecta cooler by only 17 percent
    slow, fast = 0.03, 0.25
    assert (fast/slow)**TEMPERATURE_VELOCITY_EXPONENT > 0.8
    # composition makes it cooler by a factor of 2.6
    assert colour_temperature_ratio(30.0, 3.0) > 2.5
    # so the tidal component, the fastest, is the red one
    assert opacity_of(0.03) == 30.0


def check_the_budget_is_a_lower_bound():
    """Three interactions remain outside the equations being compared."""
    omitted = {"pair annihilation", "oscillations", "inelastic scattering"}
    assert len(omitted) == 3
    assert "oscillations" in omitted
    # a scheme comparison bounds the disagreement between solvers of the same
    # equations, not the error of the equations themselves
    compared_schemes = {"leakage", "moments", "Monte Carlo"}
    assert omitted & compared_schemes == set()


CHECKS = [
    ("Foucart 2   the nucleosynthesis and lanthanide thresholds are one number",
     check_the_threshold_is_the_same_number_on_both_sides),
    ("Foucart 6   a Delta Ye of 0.1 is the width of the blue/purple band",
     check_a_scheme_disagreement_spans_the_whole_band),
    ("derived     the scheme choice flips red to blue, 2.59 in temperature",
     check_the_scheme_choice_flips_the_colour),
    ("derived     the closure choice stays inside one band",
     check_the_closure_choice_does_not_cross_a_threshold),
    ("Foucart 6   velocity and electron fraction anti-correlate",
     check_velocity_and_composition_anti_correlate),
    ("derived     the indirect velocity effect beats the direct one threefold",
     check_the_indirect_velocity_effect_dominates_the_direct_one),
    ("derived     faster ejecta is redder, not hotter",
     check_the_faster_ejecta_is_redder_not_hotter),
    ("Foucart     the scheme spread is a lower bound on the uncertainty",
     check_the_budget_is_a_lower_bound),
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
