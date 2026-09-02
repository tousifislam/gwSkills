"""Verify unmodelled_discovery_space.md.

The file puts a number on the discovery-potential argument, which the white papers make
qualitatively.  The number is the sensitivity cost of searching without a template, so
it is built from the pixel count rather than quoted, and the two halves of the file's
reading of it, weak in the exponent and brutal in the volume, are both checked.

References:
  CBH   Cornish, Berti, Holley-Bockelmann et al. (2019), arXiv:1904.01438

Run: python check_discovery_space.py
Requires: numpy
"""

import numpy as np
from _harness import YEAR, run

MISSION = 4.0*YEAR
BANDWIDTH = 1e-2                    # Hz, the millihertz band searched


def pixels(duration=MISSION, bandwidth=BANDWIDTH):
    """Independent time-frequency cells in an observation."""
    return duration*bandwidth


def snr_penalty(count):
    """Threshold for a fixed false alarm rate over N independent cells."""
    return count**0.25


def volume_penalty(count):
    """Reach goes as 1/SNR, volume as its cube."""
    return snr_penalty(count)**3


def check_the_pixel_count():
    """A four-year millihertz observation is 1.26e6 cells."""
    assert abs(pixels() - 1.262e6) < 5e3, pixels()
    assert abs(MISSION - 1.262e8) < 1e6


def check_the_sensitivity_penalty():
    """33.5 in signal-to-noise ratio, 3.8e4 in volume."""
    assert abs(snr_penalty(pixels()) - 33.5) < 0.2, snr_penalty(pixels())
    assert abs(volume_penalty(pixels())/3.77e4 - 1.0) < 0.02, volume_penalty(pixels())


def check_the_penalty_is_weak_in_the_exponent():
    """Ten times more cells costs only 1.78, so broadening a search is cheap."""
    broader = snr_penalty(10.0*pixels())/snr_penalty(pixels())
    assert abs(broader - 10.0**0.25) < 1e-9
    assert abs(broader - 1.778) < 0.001
    # a thousand times more cells costs only 5.6
    assert abs(1000.0**0.25 - 5.62) < 0.01


def check_the_two_readings_are_both_true():
    """The file says the penalty is weak in the exponent and brutal in the volume, and
    both must hold at once or the framing is wrong."""
    count = pixels()
    assert snr_penalty(10.0*count)/snr_penalty(count) < 2.0        # weak
    assert volume_penalty(count) > 1e4                             # brutal
    # and the volume penalty is the cube of a number that is itself a fourth root,
    # so it goes as N^(3/4)
    assert abs(volume_penalty(count) - count**0.75) < 1e-6*count**0.75


def check_the_conclusion_survives_a_different_band():
    """The result is not an artefact of the assumed bandwidth: a hundredfold narrower
    search still costs an order of magnitude in signal-to-noise ratio."""
    for bandwidth in (1e-4, 1e-3, 1e-2, 1e-1):
        assert snr_penalty(pixels(bandwidth=bandwidth)) > 10.0, bandwidth
    assert abs(snr_penalty(pixels(bandwidth=1e-4)) - 10.6) < 0.2


run([("derived     a four-year millihertz search is 1.26e6 cells",
      check_the_pixel_count),
     ("derived     33.5 in SNR and 3.8e4 in volume",
      check_the_sensitivity_penalty),
     ("derived     ten times more cells costs only 1.78",
      check_the_penalty_is_weak_in_the_exponent),
     ("derived     weak in the exponent and brutal in the volume, both at once",
      check_the_two_readings_are_both_true),
     ("derived     the conclusion is not an artefact of the assumed bandwidth",
      check_the_conclusion_survives_a_different_band)])
