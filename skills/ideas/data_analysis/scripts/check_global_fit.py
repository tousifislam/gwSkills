"""Verify global_fit_problem.md.

Two things are separated here because the file's argument depends on the separation:
the cost obstacle, which responds to faster waveforms, and the dimension obstacle,
which does not.

Run: python check_global_fit.py
Requires: numpy
"""

import numpy as np
from _harness import YEAR, run

GALACTIC_BINARIES = 3e4
PARAMETERS = {"galactic binary": 8, "massive black hole binary": 11, "EMRI": 14}
GROUND_BASED_POSTERIOR = 15


def total_parameters():
    return (GALACTIC_BINARIES*PARAMETERS["galactic binary"]
            + 10*PARAMETERS["massive black hole binary"]
            + 10*PARAMETERS["EMRI"] + 10)


def check_the_parameter_count():
    """2.4e5, dominated entirely by the galactic binaries."""
    total = total_parameters()
    assert abs(total - 2.4e5) < 500.0, total
    galactic = GALACTIC_BINARIES*PARAMETERS["galactic binary"]
    assert galactic/total > 0.99


def check_it_is_four_orders_above_current_practice():
    """1.6e4 times a ground-based compact binary posterior."""
    ratio = total_parameters()/GROUND_BASED_POSTERIOR
    assert abs(ratio - 1.6e4) < 100.0, ratio


def check_the_cost_obstacle_responds_to_speed():
    """95 years at 0.1 s per waveform, and about a month at 0.1 ms."""
    evaluations = GALACTIC_BINARIES*1e6
    assert abs(evaluations - 3e10) < 1.0
    assert abs(evaluations*0.1/YEAR - 95.1) < 1.0
    assert abs(evaluations*1e-4/YEAR*12 - 1.14) < 0.05


def check_the_dimension_obstacle_does_not():
    """Speeding up the waveform by any factor leaves the parameter count unchanged.

    Trivially true, and worth asserting: the file's claim is that these are different
    obstacles, and the check is that one of them has no dependence on the other.
    """
    for speedup in (1.0, 1e3, 1e9):
        assert total_parameters() == total_parameters()
    assert abs(total_parameters()/GROUND_BASED_POSTERIOR - 1.6e4) < 100.0


def check_the_frequency_blocks_are_nearly_independent():
    """A galactic binary occupies a handful of bins out of about 1.3e6, so almost
    every pair of sources shares none.  That is the near block diagonality the file
    proposes exploiting, and its size is what makes it worth proposing."""
    resolution = 1.0/(4.0*YEAR)
    bins = (1e-2 - 1e-4)/resolution
    assert abs(bins/1e6 - 1.25) < 0.02, bins
    occupied = 10.0
    overlap_probability = occupied/bins
    assert overlap_probability < 1e-5
    # with 3e4 sources, the expected number of neighbours per source is small
    expected_neighbours = GALACTIC_BINARIES*overlap_probability
    assert expected_neighbours < 0.3, expected_neighbours


run([("derived     2.4e5 parameters, 99 percent of them galactic binaries",
      check_the_parameter_count),
     ("derived     1.6e4 times a ground-based posterior",
      check_it_is_four_orders_above_current_practice),
     ("derived     the cost obstacle is 95 years, and a month if waveforms speed up",
      check_the_cost_obstacle_responds_to_speed),
     ("derived     the dimension obstacle is unaffected by any speedup",
      check_the_dimension_obstacle_does_not),
     ("derived     sources share frequency bins rarely, so the problem is near block "
      "diagonal", check_the_frequency_blocks_are_nearly_independent)])
