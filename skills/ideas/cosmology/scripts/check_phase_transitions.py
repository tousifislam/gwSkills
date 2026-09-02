"""Verify phase_transitions.md.

The temperature-to-frequency map is evaluated and then inverted, because the file's
claim is about which energy scales a band covers and that is the inverse direction.
The insensitivity to the relativistic degree-of-freedom count is checked too, since it
is what makes the map usable at all.

Run: python check_phase_transitions.py
Requires: numpy
"""

import numpy as np
from _harness import run


def peak_frequency(temperature_gev, bubble_scale=10.0, degrees_of_freedom=100.0):
    """Redshifted Hubble frequency at the transition."""
    return (1.65e-5*bubble_scale*(temperature_gev/100.0)
            * (degrees_of_freedom/100.0)**(1.0/6.0))


def temperature_from(frequency, bubble_scale=10.0, degrees_of_freedom=100.0):
    return 100.0*frequency/(1.65e-5*bubble_scale
                            * (degrees_of_freedom/100.0)**(1.0/6.0))


def check_the_tabulated_mapping():
    """The electroweak scale lands at 1.65e-4 Hz."""
    for temperature, frequency in ((0.1, 1.65e-7), (1.0, 1.65e-6), (100.0, 1.65e-4),
                                   (1e3, 1.65e-3), (1e5, 1.65e-1)):
        assert abs(peak_frequency(temperature)/frequency - 1.0) < 1e-9, temperature


def check_the_map_is_linear_in_temperature():
    """Which is why the QCD and electroweak scales land in different bands rather than
    by any coincidence of scales."""
    assert abs(peak_frequency(200.0)/peak_frequency(100.0) - 2.0) < 1e-12
    assert abs(peak_frequency(1e4)/peak_frequency(100.0) - 100.0) < 1e-9


def check_the_inversion_of_the_lisa_band():
    """1e-4 to 1e-1 Hz is 60 GeV to 6e4 GeV, three decades in energy."""
    low = temperature_from(1e-4)
    high = temperature_from(1e-1)
    assert abs(low - 60.6) < 0.5, low
    assert abs(high - 6.06e4) < 500.0, high
    assert abs(np.log10(high/low) - 3.0) < 1e-9
    # and the electroweak scale is inside it
    assert low < 100.0 < high


def check_the_degrees_of_freedom_barely_matter():
    """A factor of 10 in g_* moves the frequency by 1.47, less than a bin."""
    ratio = peak_frequency(100.0, degrees_of_freedom=1000.0)/peak_frequency(100.0)
    assert abs(ratio - 10.0**(1.0/6.0)) < 1e-12
    assert abs(ratio - 1.468) < 0.001


def check_the_bubble_scale_is_the_real_uncertainty():
    """It enters linearly, so an order of magnitude in it is an order of magnitude in
    the inferred temperature.  This is the degeneracy the file names."""
    ratio = peak_frequency(100.0, bubble_scale=1.0)/peak_frequency(100.0)
    assert abs(ratio - 0.1) < 1e-12
    # the peak frequency measures the product, so two models fit identically
    assert abs(peak_frequency(100.0, bubble_scale=10.0)
               - peak_frequency(1000.0, bubble_scale=1.0)) < 1e-12


def check_the_electroweak_target_sits_inside_the_galactic_foreground():
    """1.65e-4 Hz against the 1.09 mHz confusion boundary derived in data_analysis."""
    confusion_boundary = 1.089e-3
    assert peak_frequency(100.0) < confusion_boundary
    assert abs(confusion_boundary/peak_frequency(100.0) - 6.6) < 0.2


run([("derived     the tabulated temperature to frequency mapping",
      check_the_tabulated_mapping),
     ("derived     the map is linear in the transition temperature",
      check_the_map_is_linear_in_temperature),
     ("derived     the LISA band inverts to 60 GeV to 6e4 GeV",
      check_the_inversion_of_the_lisa_band),
     ("derived     a factor of 10 in g_* moves the frequency by 1.47",
      check_the_degrees_of_freedom_barely_matter),
     ("derived     the bubble scale is degenerate with the temperature",
      check_the_bubble_scale_is_the_real_uncertainty),
     ("derived     the electroweak target sits 6.6 times inside the foreground",
      check_the_electroweak_target_sits_inside_the_galactic_foreground)])
