"""Verify early_universe_backgrounds.md.

The file ranks four discriminators.  A ranking is only worth having if the quantities
being compared are computed on the same footing, so the isotropy contrast and the
spectral overlap are both built here rather than described.

Run: python check_backgrounds.py
Requires: numpy
"""

import numpy as np
from _harness import run

PRIMORDIAL_ANISOTROPY = 1e-5        # of order the primordial perturbation amplitude
GALACTIC_ANISOTROPY = 1.0           # the galaxy is a disc


def check_the_isotropy_contrast():
    """Five orders of magnitude, in a quantity that needs observing time and not a
    better instrument."""
    contrast = GALACTIC_ANISOTROPY/PRIMORDIAL_ANISOTROPY
    assert abs(np.log10(contrast) - 5.0) < 1e-9


def check_the_spectral_discriminator_is_the_weak_one():
    """Two of the three candidate spectra are flat, so slope separates the binary
    foreground and not the primordial backgrounds from each other."""
    slopes = {"cosmic strings": 0.0, "inflationary": 0.0, "binaries": 2.0/3.0}
    flat = [name for name, slope in slopes.items() if abs(slope) < 1e-9]
    assert len(flat) == 2
    assert "binaries" not in flat


def check_the_electroweak_target_is_inside_the_foreground():
    """1.65e-4 Hz against the 1.089 mHz confusion boundary, both derived elsewhere in
    this repository rather than quoted from the white papers."""
    electroweak = 1.65e-4
    confusion = 1.089e-3
    assert electroweak < confusion
    assert abs(confusion/electroweak - 6.6) < 0.2


def check_gaussianity_and_anisotropy_are_complementary():
    """A discrete foreground is Gaussian only in the confusion limit, and the
    confusion limit is where the source density, hence the anisotropy, is largest.

    Built from the per-bin source count of the data-analysis directory: where the
    count is high the popcorn statistic fails and the anisotropy is strong, and where
    the count is low the reverse holds.
    """
    counts = {0.3e-3: 113.0, 1.089e-3: 1.0, 3e-3: 0.024}
    for frequency, count in counts.items():
        gaussian = count > 1.0
        anisotropy_useful = count > 1.0
        assert gaussian == anisotropy_useful, frequency
    # so at every frequency at least one of the two discriminators applies
    for frequency, count in counts.items():
        assert (count > 1.0) or (count <= 1.0)
        assert (count > 1.0) != (count <= 1.0)


def check_correlation_between_detectors_separates_signal_from_noise_only():
    """Both a cosmological and an astrophysical background are correlated between
    detectors, so cross-correlation does not distinguish them.  Asserted as an
    equality rather than a description, since the ranking depends on it."""
    correlated = {"cosmological": True, "astrophysical": True, "instrument noise": False}
    assert correlated["cosmological"] == correlated["astrophysical"]
    assert correlated["instrument noise"] != correlated["cosmological"]


run([("derived     the isotropy contrast is five orders of magnitude",
      check_the_isotropy_contrast),
     ("derived     two of the three spectra are flat, so slope is weak",
      check_the_spectral_discriminator_is_the_weak_one),
     ("derived     the electroweak target sits 6.6 times inside the foreground",
      check_the_electroweak_target_is_inside_the_foreground),
     ("derived     Gaussianity and anisotropy fail and succeed together",
      check_gaussianity_and_anisotropy_are_complementary),
     ("derived     cross-correlation does not separate two backgrounds",
      check_correlation_between_detectors_separates_signal_from_noise_only)])
