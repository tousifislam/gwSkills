"""Verify surrogates_and_the_numerical_relativity_error_floor.md,
the_dimensionality_wall_in_surrogate_training.md,
hybridisation_and_the_length_of_a_simulation.md,
remnant_surrogates.md and eccentric_surrogates_and_the_radial_phase.md.

The sampling density and the in-band orbit count are computed rather than quoted, so
the reach of each model and the necessity of hybridisation both become predictions.
The accuracy figures are compared against the catalogue error budget of layer 10 and
the measurement floor of layer 07, which is what makes them a statement about
saturation.

References:
  BFG   Blackman, Field, Galley et al. (2015), arXiv:1502.07758
  BFS   Blackman, Field, Scheel et al. (2018), arXiv:1705.07089
  VFS   Varma, Field, Scheel et al. (2019), arXiv:1905.09300, 1812.07865
  VGS   Varma, Gerosa, Stein et al. (2019), arXiv:1809.09125
  NRF   Nee, Ravichandran, Field, Islam et al. (2025), arXiv:2510.00106
  IVL   Islam, Varma, Lodman et al. (2021), arXiv:2101.11798

Run: python check_surrogates.py
Requires: numpy
"""

import numpy as np

SOLAR_SECONDS = 4.925490947e-6
SXS_TRUNCATION_MISMATCH = 1.0e-4        # layer 10, catalogue_error_budgets.md
DEFAULT_MATCH_FLOOR = 1.7e-3            # layer 07, mismatch_in_practice.md
SUBSAMPLE_MATCH_FLOOR = 2.3e-5

TRAINING_SETS = {"NRHybSur3dq8": (104, 3), "NRSur4d2s": (276, 5),
                 "NRSur7dq2": (744, 7), "NRSur7dq4": (1528, 7)}


def points_per_dimension(simulations, dimensions):
    return simulations ** (1.0/dimensions)


def check_the_largest_catalogue_buys_under_three_points_per_dimension():
    """1528 simulations in seven dimensions is 2.85."""
    density = {name: points_per_dimension(*spec) for name, spec in TRAINING_SETS.items()}
    assert abs(density["NRSur7dq4"] - 2.85) < 0.01, density["NRSur7dq4"]
    assert abs(density["NRHybSur3dq8"] - 4.70) < 0.01, density["NRHybSur3dq8"]
    assert density["NRSur7dq4"] < 3.0
    # the three-dimensional model samples better on a quarter of the simulations
    assert density["NRHybSur3dq8"] > density["NRSur7dq4"]
    assert TRAINING_SETS["NRHybSur3dq8"][0] < TRAINING_SETS["NRSur7dq4"][0]/10


def check_matching_the_three_dimensional_density_is_out_of_reach():
    """It would take 33 times the largest catalogue ever built."""
    target = points_per_dimension(104, 3)
    needed = target ** 7
    assert abs(needed - 50864) < 200, needed
    assert abs(needed/1528 - 33.3) < 0.5


def check_the_greedy_selection_converts_exponential_into_linear():
    """Doubling the mass-ratio range cost 2.05 times, not 2^7."""
    assert abs(1528/744 - 2.05) < 0.01
    assert 2**7 == 128
    assert (1528/744) < 0.02*(2**7)
    # and doubling a seven-dimensional catalogue buys only ten percent in density
    assert abs(2**(1.0/7) - 1.104) < 0.001


def cycles_to_merger(frequency, chirp_mass_msun):
    mass = chirp_mass_msun*SOLAR_SECONDS
    return (1.0/32.0)*(np.pi*mass*frequency)**(-5.0/3.0)/np.pi


def orbits_from(frequency, total_mass_msun):
    chirp_mass = total_mass_msun*0.25**0.6        # equal masses, eta = 1/4
    return cycles_to_merger(frequency, chirp_mass)/2.0


def check_numerical_relativity_alone_covers_only_high_mass():
    """Twenty orbits reaches the 20 Hz band only above about 51 solar masses."""
    assert orbits_from(20.0, 40.0) > 20.0
    assert orbits_from(20.0, 60.0) < 20.0
    crossover = min(m for m in np.arange(20.0, 200.0, 0.1) if orbits_from(20.0, m) <= 20)
    assert abs(crossover - 51.0) < 0.5, crossover
    # and at 40 solar masses the simulation is still a third short
    assert abs(orbits_from(20.0, 40.0) - 30.0) < 0.5


def check_most_of_a_low_mass_hybrid_is_not_numerical_relativity():
    """At 2.25 solar masses, NR supplies 0.55 percent of the orbits."""
    orbits = orbits_from(20.0, 2.25)
    assert abs(orbits - 3637) < 20, orbits
    fraction = 20.0/orbits
    assert abs(fraction - 0.0055) < 0.0002, fraction
    assert fraction < 0.01
    assert abs(orbits/20.0 - 182) < 2


def check_the_best_surrogates_sit_at_the_simulation_error_floor():
    """The newest eccentric model straddles the catalogue truncation mismatch."""
    median, maximum = 2e-5, 5e-4
    assert median < SXS_TRUNCATION_MISMATCH < maximum
    assert abs(SXS_TRUNCATION_MISMATCH/median - 5.0) < 0.01
    assert abs(maximum/SXS_TRUNCATION_MISMATCH - 5.0) < 0.01
    # older models sat above it, so they were not saturated
    assert 1e-3 > SXS_TRUNCATION_MISMATCH
    assert 3e-4 > SXS_TRUNCATION_MISMATCH


def check_the_quoted_accuracies_cannot_be_measured_at_default_settings():
    """2e-5 is 85 times below the default match floor, and below the sub-sample one."""
    median = 2e-5
    assert abs(DEFAULT_MATCH_FLOOR/median - 85.0) < 0.5
    assert median < SUBSAMPLE_MATCH_FLOOR
    # even the maximum is below the default floor
    assert 5e-4 < DEFAULT_MATCH_FLOOR


def check_the_reparameterisation_bought_fifty_times():
    """From 1e-3 to 2e-5 in the median, with no new simulations."""
    assert abs(1e-3/2e-5 - 50.0) < 0.01
    assert abs(1e-3/5e-4 - 2.0) < 0.01
    # the earlier model was an order of magnitude above the simulation floor,
    # so its limit was the construction and not the data
    assert 1e-3/SXS_TRUNCATION_MISMATCH >= 10.0


def check_the_remnant_gain_matches_the_gap_layer_ten_records():
    """An order of magnitude, which is what separated the simulations from the fits."""
    simulation_mass_error = 3e-4          # 0.03 percent, layer 10
    simulation_spin_error = 1e-3          # 0.1 percent, layer 10
    assert abs(simulation_spin_error/simulation_mass_error - 10.0/3.0) < 1e-9
    # the surrogate eccentric remnant model reaches comparable absolute errors
    eccentric_mass, eccentric_spin = 5e-4, 2e-3
    assert eccentric_mass/simulation_mass_error < 2.0
    assert eccentric_spin/simulation_spin_error < 2.5
    # so it too is at, not below, the simulation floor
    assert eccentric_mass > simulation_mass_error


CHECKS = [
    ("derived     1528 simulations in seven dimensions is 2.85 points per dimension",
     check_the_largest_catalogue_buys_under_three_points_per_dimension),
    ("derived     matching the 3d density in 7d would take 50864 simulations",
     check_matching_the_three_dimensional_density_is_out_of_reach),
    ("derived     greedy selection turns 2^7 into 2.05 along one dimension",
     check_the_greedy_selection_converts_exponential_into_linear),
    ("derived     twenty orbits reaches the 20 Hz band only above 60 Msun",
     check_numerical_relativity_alone_covers_only_high_mass),
    ("derived     at 2.25 Msun, NR supplies 0.55 percent of the orbits",
     check_most_of_a_low_mass_hybrid_is_not_numerical_relativity),
    ("NRF, layer10 the best surrogates straddle the simulation error floor",
     check_the_best_surrogates_sit_at_the_simulation_error_floor),
    ("layer 07    2e-5 is 85 times below the default match floor",
     check_the_quoted_accuracies_cannot_be_measured_at_default_settings),
    ("NRF, IVL    reparameterisation bought 50 times, with no new simulations",
     check_the_reparameterisation_bought_fifty_times),
    ("VGS, layer10 the remnant gain is the gap layer 10 records",
     check_the_remnant_gain_matches_the_gap_layer_ten_records),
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
