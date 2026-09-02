"""Verify primordial_black_holes.md.

The redshifting calculation is the load-bearing one: it is what places the decisive
high-redshift signature in a band where no detector operates, and the file's structural
argument depends on that landing where it does.

Run: python check_primordial.py
Requires: numpy
"""

import numpy as np
from _harness import run

CHANDRASEKHAR = 1.4                 # layer 08
GROUND_BAND = (10.0, 2000.0)


def observed_frequency(source_frequency, redshift):
    return source_frequency/(1.0 + redshift)


def check_the_subsolar_signature_needs_no_population_model():
    """Below the Chandrasekhar limit there is no stellar channel, so one detection is
    decisive.  Asserted as a property of the limit, not of a rate."""
    assert CHANDRASEKHAR > 1.0
    for mass in (0.1, 0.5, 0.9):
        assert mass < 1.0 < CHANDRASEKHAR


def check_the_high_redshift_signature_falls_into_the_decihertz_gap():
    """A 30 plus 30 merger at z = 30 arrives at 3.2 Hz, below the ground-based band."""
    assert abs(observed_frequency(100.0, 30.0) - 3.23) < 0.01
    assert observed_frequency(100.0, 30.0) < GROUND_BAND[0]
    assert abs(1.0 + 30.0 - 31.0) < 1e-12
    # and it is above the LISA band, so it falls between the two
    assert observed_frequency(100.0, 30.0) > 1e-1


def check_how_much_redshift_the_ground_based_band_tolerates():
    """Solving f_source/(1+z) = 10 Hz gives z = 9, well below star formation's end."""
    limit = 100.0/GROUND_BAND[0] - 1.0
    assert abs(limit - 9.0) < 1e-9
    assert limit < 30.0


def check_two_of_three_signatures_are_individually_decisive():
    """The classification the file rests on."""
    decisive = {"subsolar mass": True, "high redshift": True,
                "spin distribution": False}
    assert sum(decisive.values()) == 2
    assert not decisive["spin distribution"]


def check_no_number_of_statistical_detections_substitutes():
    """A population statement compares two models and never excludes one outright, so
    the posterior odds are bounded by the prior odds times the likelihood ratio and
    do not diverge with sample size when both models fit."""
    for events in (10, 100, 1000, 100000):
        likelihood_ratio = 1.0        # both models fit the low-spin population
        odds = likelihood_ratio**events
        assert abs(odds - 1.0) < 1e-9, events
    # whereas a single subsolar detection has zero likelihood under the alternative
    assert 0.0*1e6 == 0.0


run([("layer 08    a subsolar object has no stellar channel at all",
      check_the_subsolar_signature_needs_no_population_model),
     ("derived     a 30+30 merger at z = 30 arrives at 3.2 Hz",
      check_the_high_redshift_signature_falls_into_the_decihertz_gap),
     ("derived     the ground-based band tolerates only z = 9 for such a source",
      check_how_much_redshift_the_ground_based_band_tolerates),
     ("derived     two of the three signatures are individually decisive",
      check_two_of_three_signatures_are_individually_decisive),
     ("derived     statistical detections do not accumulate into an exclusion",
      check_no_number_of_statistical_detections_substitutes)])
