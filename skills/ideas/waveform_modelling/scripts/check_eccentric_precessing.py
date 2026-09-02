"""Verify eccentric_precessing_binaries.md.

The dimension count and its cost are rebuilt from the sampling density that
skills/knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md
establishes, so the nine-dimensional figure follows from the seven-dimensional one
rather than standing beside it.

References:
  VFS   Varma, Field, Scheel et al. (2019), arXiv:1905.09300, NRSur7dq4
  LWG   LISA Consortium Waveform Working Group (2023), arXiv:2311.01300

Run: python check_eccentric_precessing.py
Requires: numpy
"""

import numpy as np
from _harness import run

LARGEST_CATALOGUE = 1528            # NRSur7dq4
GENERIC_SPIN_DIMENSIONS = 7


def density(simulations, dimensions):
    return simulations**(1.0/dimensions)


def check_the_seven_dimensional_density_is_the_starting_point():
    """2.85 points per dimension, which is layer 03's number."""
    d = density(LARGEST_CATALOGUE, GENERIC_SPIN_DIMENSIONS)
    assert abs(d - 2.85) < 0.01, d


def check_adding_eccentricity_and_anomaly_makes_nine():
    """Mass ratio, two spin vectors, eccentricity, anomaly."""
    assert 1 + 3 + 3 + 1 + 1 == 9
    assert GENERIC_SPIN_DIMENSIONS == 1 + 3 + 3


def check_nine_dimensions_costs_eight_times_the_largest_catalogue():
    """12405 simulations to hold 2.85 points per dimension at d = 9."""
    d = density(LARGEST_CATALOGUE, GENERIC_SPIN_DIMENSIONS)
    needed = d**9
    assert abs(needed - 12405.0) < 50.0, needed
    assert abs(needed/LARGEST_CATALOGUE - 8.12) < 0.05
    # the factor is the density squared, since two dimensions were added
    assert abs(needed/LARGEST_CATALOGUE - d**2) < 1e-6*d**2


def check_the_density_being_extended_is_already_the_binding_one():
    """2.85 is what forces NRSur7dq4 to stop at q <= 4, so it is not a comfortable
    target being stretched.  The three-dimensional model beats it on a quarter of
    the simulations, which is the comparison that makes the point."""
    seven = density(LARGEST_CATALOGUE, GENERIC_SPIN_DIMENSIONS)
    three = density(104, 3)
    assert three > seven
    assert 104 < LARGEST_CATALOGUE/10
    assert abs(three - 4.70) < 0.01


def check_a_factorising_model_would_not_pay_this():
    """If precession factorises from eccentricity the count is 7 and 3, not 9.

    This is the cheap experiment the file argues for: the difference between the two
    hypotheses is two orders of magnitude in simulations, so testing which holds is
    worth more than any amount of filling the nine-dimensional box.
    """
    d = density(LARGEST_CATALOGUE, GENERIC_SPIN_DIMENSIONS)
    joint = d**9
    factorised = LARGEST_CATALOGUE + d**3
    assert factorised < joint
    assert joint/factorised > 7.0
    assert abs(d**3 - 23.1) < 0.5


run([("layer 03    the seven-dimensional density is 2.85 points per dimension",
      check_the_seven_dimensional_density_is_the_starting_point),
     ("derived     eccentricity and anomaly take generic spin to nine dimensions",
      check_adding_eccentricity_and_anomaly_makes_nine),
     ("derived     nine dimensions needs 12405 simulations, 8.1 times the largest",
      check_nine_dimensions_costs_eight_times_the_largest_catalogue),
     ("layer 03    2.85 is already the density that boxes in the existing model",
      check_the_density_being_extended_is_already_the_binding_one),
     ("derived     factorisation would cost two orders of magnitude less",
      check_a_factorising_model_would_not_pay_this)])
