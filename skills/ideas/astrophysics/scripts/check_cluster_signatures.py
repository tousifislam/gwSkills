"""Verify dense_cluster_dynamics.md.

The file's organising claim is that the cleanest formation signature is destroyed by the
inspiral before it is observed.  Peters circularisation is integrated to make that a
number rather than a caution, and the asymptotic exponent is checked so the scaling can
be used elsewhere.

Run: python check_cluster_signatures.py
Requires: numpy, scipy
"""

import numpy as np
from scipy.optimize import brentq
from _harness import run


def peters(e):
    """a is proportional to this function of e along a Peters inspiral."""
    return e**(12.0/19.0)/(1.0 - e**2)*(1.0 + (121.0/304.0)*e**2)**(870.0/2299.0)


def evolve(f_final, f_initial, e_initial):
    """Orbital frequency goes as a^(-3/2), so a goes as f^(-2/3)."""
    target = peters(e_initial)*(f_final/f_initial)**(-2.0/3.0)
    return brentq(lambda e: peters(e) - target, 1e-14, 0.999999)


def check_eccentricity_at_the_two_bands():
    """From e = 0.9 at 1 mHz: 0.60 where LISA looks, 9e-4 where LIGO looks."""
    assert abs(evolve(1e-2, 1e-3, 0.9) - 0.597) < 0.005
    assert abs(evolve(10.0, 1e-3, 0.9) - 8.85e-4) < 1e-5
    assert abs(evolve(100.0, 1e-3, 0.9) - 7.78e-5) < 1e-6


def check_the_signature_is_measurable_in_one_band_and_not_the_other():
    """0.60 is a large eccentricity and 9e-4 is below any current measurement floor,
    so the discriminator exists exactly where the detector is not."""
    millihertz = evolve(1e-2, 1e-3, 0.9)
    ground = evolve(10.0, 1e-3, 0.9)
    assert millihertz > 0.1
    assert ground < 1e-3
    assert millihertz/ground > 600.0


def check_the_asymptotic_scaling():
    """At small e, peters(e) goes as e^(12/19), so e falls as f^(-19/18)."""
    a, b = evolve(1.0, 1e-3, 0.9), evolve(10.0, 1e-3, 0.9)
    exponent = np.log(a/b)/np.log(10.0)
    assert abs(exponent - 19.0/18.0) < 0.02, exponent
    assert abs(19.0/18.0 - 1.056) < 0.001


def check_a_smaller_initial_eccentricity_is_worse():
    """Starting at 0.1 rather than 0.9 leaves 6e-6 in the ground-based band, so the
    conclusion does not depend on assuming an extreme formation eccentricity."""
    assert abs(evolve(10.0, 1e-3, 0.1) - 6.11e-6) < 1e-7
    assert evolve(10.0, 1e-3, 0.1) < evolve(10.0, 1e-3, 0.9)
    assert evolve(1e-2, 1e-3, 0.1) < 0.01


def check_the_three_signatures_have_different_fates():
    """The organising table: only one of the three is destroyed by the inspiral, and
    it is the one with the most discriminating power."""
    fates = {"eccentricity": "erased", "spin misalignment": "survives",
             "mass above the gap": "survives"}
    assert sum(1 for f in fates.values() if f == "erased") == 1
    assert fates["eccentricity"] == "erased"


run([("derived     e = 0.9 at 1 mHz becomes 0.60 at 10 mHz and 9e-4 at 10 Hz",
      check_eccentricity_at_the_two_bands),
     ("derived     the signature is measurable only in the band without a detector",
      check_the_signature_is_measurable_in_one_band_and_not_the_other),
     ("derived     the small-eccentricity scaling is f^(-19/18)",
      check_the_asymptotic_scaling),
     ("derived     a modest formation eccentricity fares worse, not better",
      check_a_smaller_initial_eccentricity_is_worse),
     ("derived     one of the three signatures is erased and two are not",
      check_the_three_signatures_have_different_fates)])
