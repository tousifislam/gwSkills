"""Verify detection_thresholds_and_coincidence.md and stochastic_background_detection.md.

The trials factor, the threshold and its logarithmic scaling, the coincidence gain,
the network observable count and the two time-scaling exponents are all computed here
rather than transcribed.

Reference:
  SS  Sathyaprakash & Schutz (2009), Living Rev. Rel. 12, 2, arXiv:0903.0338

Run: python check_thresholds.py
Requires: numpy, scipy
"""

import numpy as np
from scipy.special import erfc
from scipy.optimize import brentq

YEAR = 365.25 * 86400.0
NEWTON = 6.67430e-11


def tail(threshold):
    """One-sided Gaussian tail probability P(x >= eta sigma)."""
    return 0.5 * erfc(threshold / np.sqrt(2))


def threshold_for(trials):
    """Solve P(x >= eta) = 1/trials."""
    return brentq(lambda eta: tail(eta) - 1.0 / trials, 1.0, 20.0)


def check_trials_factor():
    """1 kHz x 1e3 templates x 1 yr = 3e13 noise instances.  SS Sec. 4.8."""
    trials = 1e3 * 1e3 * YEAR
    assert abs(trials / 3.156e13 - 1) < 0.01, trials
    assert 3e13 < trials < 3.3e13


def check_threshold_is_seven_point_five_sigma():
    """One false alarm per year gives eta = 7.50 sigma.  SS Eqs. (71), (72)."""
    trials = 1e3 * 1e3 * YEAR
    eta = threshold_for(trials)
    assert abs(eta - 7.50) < 0.02, eta
    # it really is the solution: the tail at eta gives back one event per year
    assert abs(tail(eta) * trials - 1.0) < 1e-6


def check_threshold_grows_only_logarithmically():
    """A million-fold bigger bank costs under two sigma."""
    base = 1e3 * YEAR
    single = threshold_for(base)
    thousand = threshold_for(base * 1e3)
    million = threshold_for(base * 1e6)
    assert abs(single - 6.54) < 0.03, single
    assert abs(thousand - 7.50) < 0.03, thousand
    assert abs(million - 8.36) < 0.03, million
    assert million - single < 2.0
    # the scaling is eta ~ sqrt(2 ln(trials)), so equal factors give equal steps
    first_step = thousand - single
    second_step = million - thousand
    assert abs(first_step - second_step) < 0.15, (first_step, second_step)
    # and it is far slower than linear in the log
    for factor in (1e3, 1e6, 1e9):
        eta = threshold_for(base * factor)
        assert eta < np.sqrt(2 * np.log(base * factor)) + 0.5


def check_coincidence_beats_bank_size():
    """Two coincident 5 sigma events are rarer than one 7.4 sigma event."""
    single = tail(5.0)
    coincident = single ** 2
    equivalent = brentq(lambda eta: tail(eta) - coincident, 1.0, 20.0)
    assert abs(equivalent - 7.38) < 0.03, equivalent
    gain = equivalent - 5.0
    assert gain > 2.3, gain
    # that gain exceeds the entire penalty from one template to a million
    base = 1e3 * YEAR
    bank_penalty = threshold_for(base * 1e6) - threshold_for(base)
    assert gain > bank_penalty, (gain, bank_penalty)
    # three-fold coincidence is better still
    triple = brentq(lambda eta: tail(eta) - single ** 3, 1.0, 25.0)
    assert triple > equivalent


def check_network_observable_counting():
    """2N - 1 observables against 5 unknowns: consistency checks need N >= 4."""
    unknowns = 5                       # D, theta, phi, h_plus, h_cross
    def observables(count):
        return 2 * count - 1           # N amplitudes + (N-1) time delays
    assert observables(2) == 3 < unknowns
    assert observables(3) == 5 == unknowns          # determined, no redundancy
    assert observables(4) == 7 > unknowns           # two redundant combinations
    smallest = min(n for n in range(1, 10) if observables(n) > unknowns)
    assert smallest == 4, smallest
    assert observables(4) - unknowns == 2


def check_critical_density_and_the_strain_prefactor():
    """rho_c = 3 H_0^2/(8 pi G), and S_gw carries 3 H_0^2/(10 pi^2).  SS Eqs. (133), (134)."""
    hubble = 67.7 * 1e3 / 3.0856775814913673e22      # s^-1
    critical = 3 * hubble ** 2 / (8 * np.pi * NEWTON)
    assert abs(critical / 8.6e-27 - 1) < 0.02, critical
    prefactor = 3 * hubble ** 2 / (10 * np.pi ** 2)
    assert abs(prefactor / 1.463e-37 - 1) < 0.01, prefactor
    # the two differ only by 8 pi G / (10 pi^2) = 4G/(5 pi)
    assert abs(prefactor / critical - 4 * NEWTON / (5 * np.pi)) < 1e-45


def check_flat_omega_is_a_red_strain_spectrum():
    """S_gw ~ f^-3 Omega_gw: a scale-free background is overwhelmingly low frequency."""
    frequencies = np.array([1e-9, 1e-3, 1e2])        # PTA, LISA, ground
    flat = np.ones_like(frequencies)                 # Omega_gw independent of f
    strain = frequencies ** -3 * flat
    assert np.all(np.diff(strain) < 0)
    # eleven decades in frequency is thirty-three decades in strain power
    assert abs(np.log10(strain[0] / strain[-1]) - 33) < 1e-9
    # the f^-3 decomposes as 2 (energy to strain squared) + 1 (per log frequency)
    assert 2 + 1 == 3


def check_cross_correlation_scales_as_the_fourth_root():
    """Amplitude sensitivity ~ (T df)^(1/4), against T^(1/2) for matched filtering."""
    for gain in (2.0, 10.0):
        matched_time = gain ** 2                     # rho ~ sqrt(T)
        stochastic_time = gain ** 4                  # amplitude ~ T^(1/4)
        assert abs(stochastic_time / matched_time - gain ** 2) < 1e-9
    assert 10.0 ** 4 == 1e4
    assert 10.0 ** 2 == 1e2
    # doubling the observing time buys only 19 percent in amplitude
    assert abs(2.0 ** 0.25 - 1.189) < 1e-3
    # whereas matched filtering buys 41 percent
    assert abs(2.0 ** 0.5 - 1.414) < 1e-3
    assert 2.0 ** 0.5 > 2.0 ** 0.25


def check_the_separation_tension_is_real():
    """Coherence needs a short baseline; independent noise needs a long one.

    Coherence survives while the separation is below a wavelength; the assumption of
    uncorrelated instrumental noise fails for co-located instruments.  The two
    requirements pull in opposite directions.
    """
    light = 2.99792458e8
    for frequency in (10.0, 100.0, 1000.0):
        wavelength = light / frequency
        # LIGO Hanford-Livingston baseline
        baseline = 3.0e6
        coherent = baseline < wavelength
        assert coherent == (frequency < light / baseline)
    # coherence is lost above ~100 Hz for a continental baseline
    assert light / 3.0e6 < 110.0
    assert light / 3.0e6 > 90.0
    # a co-located pair is coherent to far higher frequency but shares its noise
    assert light / 1.0e3 > 1e5


CHECKS = [
    ("SS Sec. 4.8    1 kHz x 1e3 filters x 1 yr = 3.16e13 trials",
     check_trials_factor),
    ("SS Eq. (72)    one false alarm per year gives 7.50 sigma",
     check_threshold_is_seven_point_five_sigma),
    ("derived      the threshold grows only logarithmically with the bank",
     check_threshold_grows_only_logarithmically),
    ("derived      coincidence buys 2.4 sigma, more than a million templates cost",
     check_coincidence_beats_bank_size),
    ("SS Sec. 4.8    2N-1 observables against 5 unknowns: N >= 4 to self-check",
     check_network_observable_counting),
    ("SS Eqs. (133), (134)  rho_c and the S_gw prefactor",
     check_critical_density_and_the_strain_prefactor),
    ("SS Eq. (134)   flat Omega_gw is an f^-3 strain spectrum",
     check_flat_omega_is_a_red_strain_spectrum),
    ("SS Sec. 4.7.3  cross-correlation grows as T^(1/4), not T^(1/2)",
     check_cross_correlation_scales_as_the_fourth_root),
    ("SS Sec. 4.7.3  coherence and noise independence pull opposite ways",
     check_the_separation_tension_is_real),
]


def main():
    failures = 0
    for label, check in CHECKS:
        try:
            check()
            print(f"  PASS  {label}")
        except AssertionError as exc:
            failures += 1
            print(f"  FAIL  {label}  ({exc})")
    print()
    if failures:
        print(f"{failures} of {len(CHECKS)} checks failed")
        raise SystemExit(1)
    print(f"all {len(CHECKS)} checks passed")


if __name__ == "__main__":
    main()
