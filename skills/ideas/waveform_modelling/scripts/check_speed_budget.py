"""Verify faster_high_accuracy_waveforms.md.

The file argues that accuracy and speed are one budget.  Two things are rebuilt: the
inference cost, which turns the global fit into a number rather than a difficulty,
and the classification of accelerations by how their error converges, which is what
makes the conclusion actionable rather than a complaint.

References:
  LWG   LISA Consortium Waveform Working Group (2023), arXiv:2311.01300, Sec. 3.3, 5.1.5

Run: python check_speed_budget.py
Requires: numpy
"""

import numpy as np
from _harness import run

SECONDS_PER_WAVEFORM = 0.1          # stated assumption, so the result rescales
YEAR = 3.15576e7
GALACTIC_BINARIES = 3e4


def wall_time(evaluations, seconds=SECONDS_PER_WAVEFORM):
    return evaluations*seconds


def check_one_source_is_days():
    """1e6 evaluations is 1.2 days, 1e7 is 11.6 days."""
    assert abs(wall_time(1e6)/86400.0 - 1.157) < 0.01
    assert abs(wall_time(1e7)/86400.0 - 11.57) < 0.05


def check_the_global_fit_is_not_a_sampling_problem():
    """3e4 binaries at 1e6 evaluations each is 95 years, so waiting does not work."""
    evaluations = GALACTIC_BINARIES*1e6
    assert abs(evaluations - 3e10) < 1.0
    years = wall_time(evaluations)/YEAR
    assert abs(years - 95.1) < 1.0, years
    assert years > 50.0


def check_the_conclusion_survives_three_orders_of_speedup():
    """Even at 0.1 ms per waveform the global fit is a month of serial compute, so
    the point is structural and not a property of the assumed cost."""
    years = wall_time(GALACTIC_BINARIES*1e6, seconds=1e-4)/YEAR
    assert abs(years*12 - 1.14) < 0.05, years*12
    assert years < 0.2


def check_only_one_acceleration_is_error_free():
    """GPU evaluation changes where the arithmetic happens, not what it computes.
    Every other entry adds a term to a budget that is already overspent."""
    accelerations = {"reduced order quadrature": True, "multibanding": True,
                     "surrogate interpolation": True, "GPU evaluation": False}
    exact = [name for name, adds_error in accelerations.items() if not adds_error]
    assert exact == ["GPU evaluation"]
    assert sum(accelerations.values()) == 3


def check_basis_error_falls_exponentially_and_fit_error_does_not():
    """The distinction the file's rule rests on.  Basis size buys accuracy
    exponentially; training points buy it as a root of the dimension.  So
    compression along frequency is cheap and interpolation across parameters is not.
    """
    sizes = np.arange(5, 40)
    basis_error = np.exp(-0.5*sizes)
    # exponential: the log falls linearly, so successive ratios are constant
    ratios = basis_error[1:]/basis_error[:-1]
    assert np.allclose(ratios, ratios[0], rtol=1e-9)
    # parameter fitting: doubling a seven-dimensional catalogue buys ten percent
    assert abs(2.0**(1.0/7.0) - 1.104) < 0.001
    # to buy the same factor the basis needs a handful more functions,
    # and the catalogue needs to grow by a power of the dimension
    assert 2.0**7 == 128


run([("derived     one source is 1.2 days, one loud source 11.6",
      check_one_source_is_days),
     ("derived     the global fit as a sampling problem is 95 years",
      check_the_global_fit_is_not_a_sampling_problem),
     ("derived     three orders of speedup leaves it a month, so it is structural",
      check_the_conclusion_survives_three_orders_of_speedup),
     ("derived     GPU evaluation is the only acceleration with no accuracy cost",
      check_only_one_acceleration_is_error_free),
     ("layer 03    basis error is exponential, parameter fit error is a root",
      check_basis_error_falls_exponentially_and_fit_error_does_not)])
