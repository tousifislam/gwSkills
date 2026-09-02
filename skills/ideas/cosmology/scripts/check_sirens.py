"""Verify standard_sirens.md.

The counting argument is trivial and the coincidence it produces is not, so both are
built: how many events reach a target precision, and at what count a common systematic
overtakes the statistics.  The file's claim is that those two numbers are the same one.

Run: python check_sirens.py
Requires: numpy
"""

import numpy as np
from _harness import run

GW170817_PRECISION = 0.14


def events_for(target, single=GW170817_PRECISION):
    return (single/target)**2


def statistical_error(events, single=GW170817_PRECISION):
    return single/np.sqrt(events)


def check_the_event_counts():
    """49 events for 2 percent."""
    assert abs(events_for(0.10) - 1.96) < 0.01
    assert abs(events_for(0.05) - 7.84) < 0.01
    assert abs(events_for(0.02) - 49.0) < 0.1
    assert abs(events_for(0.01) - 196.0) < 0.5


def check_the_target_is_set_by_the_tension():
    """A 9 percent disagreement needs better than about 2 percent to adjudicate."""
    tension = 0.09
    assert 0.02 < tension/2.0
    assert events_for(0.02) > events_for(tension)


def check_a_common_bias_does_not_average_down():
    """The statistical error falls as 1/sqrt(N); a shared waveform bias does not fall
    at all.  Checked by evolving both."""
    bias = 0.02
    significance = {n: bias/statistical_error(n) for n in (1, 10, 49, 1000)}
    # the bias, measured in units of the statistical error, grows as sqrt(N)
    for n in (10, 49, 1000):
        assert abs(significance[n]/significance[1] - np.sqrt(n)) < 1e-9, n
    assert significance[1] < 1.0 < significance[1000]
    assert abs(significance[49] - 1.0) < 0.01
    assert statistical_error(1) > statistical_error(49) > statistical_error(1000)


def check_the_precision_target_and_the_systematic_floor_coincide():
    """The file's point: N = 49 is both where 2 percent is reached and where a
    2 percent common bias equals the statistical error.  They are the same equation."""
    target = 0.02
    events = events_for(target)
    assert abs(statistical_error(events) - target) < 1e-9
    # so past that count the total error stops improving
    total = lambda n: np.sqrt(statistical_error(n)**2 + target**2)
    assert total(1000)/total(49) > 0.7
    assert abs(total(1e6) - target) < 1e-4
    assert total(49) > target


def check_the_improvement_past_the_floor_is_negligible():
    """Twenty times more events buys 29 percent, so the fiftieth event is where the
    systematics work has to already be finished."""
    target = 0.02
    total = lambda n: np.sqrt(statistical_error(n)**2 + target**2)
    gain = total(49)/total(1000)
    assert abs(gain - 1.40) < 0.02, gain
    assert gain < np.sqrt(1000.0/49.0)


run([("derived     49 events reach 2 percent from GW170817's 14",
      check_the_event_counts),
     ("derived     a 9 percent tension needs better than 2 percent",
      check_the_target_is_set_by_the_tension),
     ("derived     a common bias does not fall with the event count",
      check_a_common_bias_does_not_average_down),
     ("derived     the precision target and the systematic floor arrive together",
      check_the_precision_target_and_the_systematic_floor_coincide),
     ("derived     twenty times more events past the floor buys 1.40",
      check_the_improvement_past_the_floor_is_negligible)])
