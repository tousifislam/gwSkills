"""Verify overlapping_lisa_sources.md.

The crossing frequency is solved for rather than quoted, and then the two scalings the
file rests on are checked by re-solving under a changed mission duration and a changed
population normalisation.  A scaling exponent that is only asserted is a scaling
exponent that can be wrong by a factor everywhere it is used.

Run: python check_confusion.py
Requires: numpy, scipy
"""

import numpy as np
from scipy.optimize import brentq
from _harness import YEAR, run

MISSION = 4.0*YEAR
POPULATION = 3e7            # galactic binaries above 0.1 mHz, an assumption
REFERENCE_FREQUENCY = 1e-4


def cumulative(frequency, population=POPULATION):
    """Steady state driven by gravitational radiation: N(>f) goes as f^(-8/3)."""
    return population*(frequency/REFERENCE_FREQUENCY)**(-8.0/3.0)


def per_bin(frequency, duration=MISSION, population=POPULATION):
    """Sources in one frequency resolution element of width 1/T."""
    return (8.0/3.0)*cumulative(frequency, population)/frequency/duration


def crossing(duration=MISSION, population=POPULATION):
    return brentq(lambda f: per_bin(f, duration, population) - 1.0, 1e-6, 1e-1)


def check_the_resolution_bandwidth():
    """A four-year mission resolves 7.9 nHz."""
    assert abs(1.0/MISSION - 7.92e-9) < 1e-11


def check_the_tabulated_counts():
    """113 sources per bin at 0.3 mHz, 0.024 at 3 mHz."""
    for frequency, expected in ((3e-4, 112.8), (5e-4, 17.34), (1e-3, 1.365),
                                (3e-3, 0.0243)):
        assert abs(per_bin(frequency)/expected - 1.0) < 0.01, (frequency, expected)


def check_the_crossing_is_near_one_millihertz():
    """1.09 mHz, solved rather than quoted."""
    f = crossing()
    assert abs(f - 1.089e-3) < 5e-6, f
    assert abs(per_bin(f) - 1.0) < 1e-9


def check_the_boundary_does_not_depend_on_the_detector():
    """No instrument noise curve enters per_bin at all.  The check is that the
    function's arguments are the population and the duration and nothing else."""
    import inspect
    arguments = set(inspect.signature(per_bin).parameters)
    assert arguments == {"frequency", "duration", "population"}


def check_the_duration_scaling():
    """Doubling the mission moves the boundary by 2^(3/11) = 1.208, re-solved."""
    for factor in (2.0, 4.0, 10.0):
        moved = crossing()/crossing(duration=factor*MISSION)
        assert abs(moved - factor**(3.0/11.0)) < 1e-6*moved, (factor, moved)
    assert abs(2.0**(3.0/11.0) - 1.208) < 0.001
    assert abs(crossing(duration=2.0*MISSION) - 0.901e-3) < 5e-6


def check_the_population_scaling_is_weak():
    """Ten times more binaries moves the boundary by only 1.87, so the conclusion
    survives the uncertainty in the normalisation."""
    for factor in (0.1, 10.0):
        moved = crossing(population=factor*POPULATION)/crossing()
        assert abs(moved - factor**(3.0/11.0)) < 1e-6*max(moved, 1.0)
    assert abs(10.0**(3.0/11.0) - 1.874) < 0.001
    assert abs(crossing(population=10.0*POPULATION) - 2.040e-3) < 1e-5


run([("derived     a four-year mission resolves 7.9 nHz",
      check_the_resolution_bandwidth),
     ("derived     113 sources per bin at 0.3 mHz, 0.024 at 3 mHz",
      check_the_tabulated_counts),
     ("derived     the crossing at one source per bin is 1.09 mHz",
      check_the_crossing_is_near_one_millihertz),
     ("derived     no detector property enters the calculation",
      check_the_boundary_does_not_depend_on_the_detector),
     ("derived     doubling the mission moves the boundary by 2^(3/11)",
      check_the_duration_scaling),
     ("derived     ten times the population moves it by only 1.87",
      check_the_population_scaling_is_weak)])
