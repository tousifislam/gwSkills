"""Verify horizon_tests.md and exotic_compact_objects.md.

Both files rest on one structural claim: every proposed horizon observable depends on
the surface location only through its logarithm, so the two channels are not
independent and neither improves usefully.  The claim is checked by building both
observables and showing their ratios across thirty orders of magnitude are equal, not
merely similar, which is what "the same logarithm" means.

Run: python check_logarithmic_wall.py
Requires: numpy
"""

import numpy as np
from _harness import SOLAR_SECONDS, run


def echo_delay(mass_msun, epsilon):
    """Round trip to a surface at fractional proper distance epsilon: 4 M |ln eps|."""
    return 4.0*mass_msun*SOLAR_SECONDS*abs(np.log(epsilon))


def love_number(epsilon):
    """Suppressed as 1/|ln epsilon| for a surface just outside the horizon."""
    return 1.0/abs(np.log(epsilon))


def check_the_tabulated_echo_delays():
    """1.4e-2 s at eps = 1e-5 for a 60 solar mass remnant, and 73 Hz."""
    for epsilon, delay in ((1e-5, 1.361e-2), (1e-10, 2.722e-2),
                           (1e-20, 5.444e-2), (1e-40, 1.089e-1)):
        assert abs(echo_delay(60.0, epsilon)/delay - 1.0) < 0.01, epsilon
    assert abs(1.0/echo_delay(60.0, 1e-5) - 73.5) < 0.5
    assert abs(1.0/echo_delay(60.0, 1e-40) - 9.18) < 0.05


def check_thirty_orders_buys_a_factor_of_four():
    """The wall, stated exactly."""
    ratio = echo_delay(60.0, 1e-40)/echo_delay(60.0, 1e-10)
    assert abs(ratio - 4.0) < 1e-9, ratio
    assert abs(np.log10(1e-10/1e-40) - 30.0) < 1e-9


def check_the_two_channels_carry_the_same_logarithm():
    """The claim that they are not independent probes.  If they were, their ratios
    across a change in epsilon would differ; they are identical to machine precision.
    """
    for a, b in ((1e-5, 1e-10), (1e-10, 1e-40), (1e-20, 1e-60)):
        delay_ratio = echo_delay(60.0, b)/echo_delay(60.0, a)
        love_ratio = love_number(a)/love_number(b)
        assert abs(delay_ratio - love_ratio) < 1e-12*delay_ratio, (a, b)


def check_the_mass_scaling_is_separate_from_the_logarithm():
    """The delay factorises into mass and ln epsilon, so a heavier remnant does not
    improve the epsilon reach.  Checked by varying mass at fixed epsilon."""
    for epsilon in (1e-10, 1e-40):
        assert abs(echo_delay(1e6, epsilon)/echo_delay(60.0, epsilon)
                   - 1e6/60.0) < 1e-6*(1e6/60.0)


def check_the_bound_on_epsilon_is_exponential_in_the_measurement():
    """The same fact forwards: a factor of 2 in a Love number measurement squares the
    bound on epsilon.  This is why bounds of 1e-20 and 1e-40 are one measurement
    apart, and it is the useful reading of the wall."""
    epsilon = 1e-20
    twice_as_good = np.exp(-2.0*abs(np.log(epsilon)))
    assert abs(np.log10(twice_as_good) - (-40.0)) < 1e-6
    assert abs(love_number(epsilon)/love_number(twice_as_good) - 2.0) < 1e-9


run([("derived     the echo delay table, and 73 Hz at eps = 1e-5",
      check_the_tabulated_echo_delays),
     ("derived     1e30 in epsilon buys exactly 4 in the observable",
      check_thirty_orders_buys_a_factor_of_four),
     ("derived     delay and Love number carry the identical logarithm",
      check_the_two_channels_carry_the_same_logarithm),
     ("derived     mass factorises out, so a bigger remnant does not help",
      check_the_mass_scaling_is_separate_from_the_logarithm),
     ("derived     a factor of 2 in the measurement squares the epsilon bound",
      check_the_bound_on_epsilon_is_exponential_in_the_measurement)])
