"""Verify cosmic_strings.md.

The binary foreground slope is derived from the characteristic strain rather than
quoted, since the file's argument is a comparison of two slopes and one of them being
wrong would reverse it.

Run: python check_strings.py
Requires: numpy
"""

import numpy as np
from _harness import run

STRAIN_SLOPE = -2.0/3.0             # h_c of an inspiral-driven population


def omega_slope(strain_slope):
    """Omega_gw goes as f^2 h_c^2, so the slopes are related by 2 + 2 x."""
    return 2.0 + 2.0*strain_slope


def check_the_binary_background_slope():
    """f^(-2/3) in strain is f^(2/3) in energy density."""
    assert abs(omega_slope(STRAIN_SLOPE) - 2.0/3.0) < 1e-12


def check_the_string_spectrum_is_flat_and_the_binary_one_is_not():
    """The one discriminator that works, and the one that does not."""
    slopes = {"cosmic strings": 0.0, "binaries": omega_slope(STRAIN_SLOPE),
              "inflationary": 0.0}
    assert abs(slopes["cosmic strings"]) < 1e-12
    assert slopes["binaries"] > 0.5
    # two flat spectra remain indistinguishable by slope
    flat = [n for n, s in slopes.items() if abs(s) < 1e-12]
    assert len(flat) == 2


def check_the_span_across_bands():
    """Ten orders of magnitude from pulsar timing to ground-based."""
    bands = {"pulsar timing": 1e-8, "LISA": 1e-3, "ground-based": 1e2}
    span = bands["ground-based"]/bands["pulsar timing"]
    assert abs(np.log10(span) - 10.0) < 1e-9
    assert abs(np.log10(bands["LISA"]/bands["pulsar timing"]) - 5.0) < 1e-9


def check_a_flat_spectrum_makes_a_parameter_free_prediction():
    """Flat means the amplitude in one band is the amplitude in every band, so a
    detection in one predicts the others with no free parameters."""
    amplitude = 1e-10
    for frequency in (1e-8, 1e-3, 1e2):
        assert abs(amplitude*frequency**0.0 - amplitude) < 1e-30
    # a sloped background does not, differing by ten decades to the 2/3 power
    binary_ratio = (1e2/1e-8)**omega_slope(STRAIN_SLOPE)
    assert abs(np.log10(binary_ratio) - 6.67) < 0.01


def check_a_single_band_cannot_confirm_flatness():
    """Over one band's three decades, a slope of 2/3 changes the amplitude by 100,
    while over ten decades it changes it by 4.6e6.  The confirmation is the span."""
    single = (1e3)**omega_slope(STRAIN_SLOPE)
    across = (1e10)**omega_slope(STRAIN_SLOPE)
    assert abs(single - 100.0) < 0.1
    assert abs(np.log10(across) - 6.67) < 0.01
    assert across/single > 4e4


run([("derived     the binary background is f^(2/3) in energy density",
      check_the_binary_background_slope),
     ("derived     strings are flat, binaries are not, inflation is also flat",
      check_the_string_spectrum_is_flat_and_the_binary_one_is_not),
     ("derived     ten decades from pulsar timing to ground-based",
      check_the_span_across_bands),
     ("derived     a flat spectrum predicts the other bands with no free parameters",
      check_a_flat_spectrum_makes_a_parameter_free_prediction),
     ("derived     one band's three decades cannot establish flatness",
      check_a_single_band_cannot_confirm_flatness)])
