"""Verify galactic_ultracompact_binaries.md.

The claim the file turns on is that the confusion boundary and the resolvable catalogue
size are one calculation, so the catalogue size is obtained by integrating the same
population above the same threshold rather than by quoting a population synthesis.  If
that produced a number unlike the tens of thousands the white papers expect, the
identification would be wrong, so the agreement is part of the check.

References:
  LBB   Littenberg, Breivik, Brown et al. (2019), arXiv:1903.05583

Run: python check_ultracompact.py
Requires: numpy, scipy
"""

import numpy as np
from scipy.optimize import brentq
from _harness import YEAR, run

MISSION = 4.0*YEAR
POPULATION = 3e7
REFERENCE_FREQUENCY = 1e-4


def cumulative(frequency, population=POPULATION):
    return population*(frequency/REFERENCE_FREQUENCY)**(-8.0/3.0)


def per_bin(frequency, duration=MISSION, population=POPULATION):
    return (8.0/3.0)*cumulative(frequency, population)/frequency/duration


def boundary(duration=MISSION, population=POPULATION):
    return brentq(lambda f: per_bin(f, duration, population) - 1.0, 1e-6, 1e-1)


def check_the_boundary_matches_the_data_analysis_file():
    """1.089 mHz, the same number, computed the same way."""
    assert abs(boundary() - 1.089e-3) < 5e-6


def check_the_resolvable_catalogue_is_fifty_thousand():
    """Integrating the population above the confusion boundary."""
    resolvable = cumulative(boundary())
    assert abs(resolvable - 5.15e4) < 500.0, resolvable
    # which is the tens of thousands the white papers expect, so the identification
    # of "resolvable" with "above the confusion boundary" reproduces the literature
    assert 1e4 < resolvable < 1e5


def check_the_resolvable_fraction():
    """One in six hundred, so the population is overwhelmingly unresolved."""
    fraction = cumulative(boundary())/POPULATION
    assert abs(fraction - 1.72e-3) < 2e-5, fraction
    assert abs(1.0/fraction - 582.0) < 5.0


def check_the_boundary_is_a_half_hour_period():
    """f_gw = 2/P for a circular binary, so 1.089 mHz is 30.6 minutes."""
    period_seconds = 2.0/boundary()
    assert abs(period_seconds/60.0 - 30.6) < 0.2, period_seconds/60.0
    # the white paper's definition of an ultracompact binary is P < 1 hour,
    # so the boundary sits inside the defined population rather than outside it
    assert period_seconds < 3600.0


def check_the_catalogue_size_inherits_the_weak_scalings():
    """N_resolvable goes as N0^(3/11) T^(8/11), derived rather than asserted.

    Setting the per-bin count to one gives f_c proportional to (N0/T)^(3/11), and
    substituting into the cumulative gives N0^(1 - 8/11) T^(8/11).  Both exponents are
    checked by re-solving under a changed assumption, because the point of the file is
    that the catalogue size survives the uncertainty in both.
    """
    base = cumulative(boundary())
    for factor in (2.0, 4.0, 10.0):
        longer = cumulative(boundary(duration=factor*MISSION))
        assert abs(longer/base - factor**(8.0/11.0)) < 1e-6*longer/base, factor
    assert abs(2.0**(8.0/11.0) - 1.656) < 0.001

    for factor in (0.1, 10.0):
        richer = cumulative(boundary(population=factor*POPULATION),
                            population=factor*POPULATION)
        assert abs(richer/base - factor**(3.0/11.0)) < 1e-6*max(richer/base, 1.0), factor
    assert abs(10.0**(3.0/11.0) - 1.874) < 0.001
    # ten times the binaries buys under twice the catalogue, which is the whole point
    assert 10.0**(3.0/11.0) < 2.0


run([("derived     the confusion boundary is 1.089 mHz, as in data_analysis",
      check_the_boundary_matches_the_data_analysis_file),
     ("derived     integrating above it gives 5.15e4 resolvable binaries",
      check_the_resolvable_catalogue_is_fifty_thousand),
     ("derived     the resolvable fraction is one in 582",
      check_the_resolvable_fraction),
     ("derived     the boundary is an orbital period of 30.6 minutes",
      check_the_boundary_is_a_half_hour_period),
     ("derived     the catalogue size scales weakly with both assumptions",
      check_the_catalogue_size_inherits_the_weak_scalings)])
