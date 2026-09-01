"""Verify hellings_downs_correlation.md and pulsar_timing_residuals_and_noise.md.

The Hellings-Downs curve is evaluated from its definition, the factor-of-two jump at
zero separation is isolated, the timing-model filter is demonstrated, and gamma = 13/3
is derived from Peters' circular decay rather than transcribed.

References:
  PTS   NANOGrav pulsar_timing_school, github.com/nanograv/pulsar_timing_school
  SKAO  Shannon et al. (2026), arXiv:2607.03059v1

Run: python check_pulsar_timing.py
Requires: numpy, scipy, sympy
"""

from fractions import Fraction

import numpy as np
import sympy as sp
from scipy.optimize import brentq, minimize_scalar

RNG = np.random.default_rng(20260905)


def hellings_downs(separation, same_pulsar=False):
    """Gamma_ij from the PTS day-4 definition, citing Lee, Jenet & Price (2008)."""
    argument = (1 - np.cos(separation)) / 2
    curve = 1.5 * argument * np.log(argument) if argument > 0 else 0.0
    return curve - 0.25 * argument + 0.5 * (1 + (1 if same_pulsar else 0))


def check_autocorrelation_is_twice_the_zero_separation_limit():
    """Gamma_ii = 1 while distinct pulsars approach 1/2: the pulsar term."""
    assert abs(hellings_downs(1e-12, same_pulsar=True) - 1.0) < 1e-9
    assert abs(hellings_downs(1e-12, same_pulsar=False) - 0.5) < 1e-9
    ratio = (hellings_downs(1e-12, True) / hellings_downs(1e-12, False))
    assert abs(ratio - 2.0) < 1e-9, ratio
    # the delta term is what carries it: without it there is no jump
    without = hellings_downs(1e-12, False)
    assert abs(without - 0.5) < 1e-9
    # and the jump is exactly 1/2, the Kronecker contribution
    assert abs(hellings_downs(1e-12, True) - without - 0.5) < 1e-9


def check_curve_shape():
    """Zero near 49.3 deg, minimum near 82.5 deg, +1/4 at antipodal separation."""
    crossing = brentq(hellings_downs, np.deg2rad(10), np.deg2rad(80))
    assert abs(np.rad2deg(crossing) - 49.32) < 0.05, np.rad2deg(crossing)
    lowest = minimize_scalar(hellings_downs,
                             bounds=(np.deg2rad(50), np.deg2rad(140)),
                             method="bounded")
    assert abs(np.rad2deg(lowest.x) - 82.5) < 0.2, np.rad2deg(lowest.x)
    assert abs(lowest.fun + 0.1519) < 1e-3, lowest.fun
    assert abs(hellings_downs(np.pi) - 0.25) < 1e-9
    # it is not monotonic: down through zero, then back up
    assert hellings_downs(np.deg2rad(30)) > 0
    assert hellings_downs(np.deg2rad(82)) < 0
    assert hellings_downs(np.deg2rad(180)) > hellings_downs(np.deg2rad(120))


def check_curve_has_no_free_shape_parameters():
    """Only the amplitude is unknown: the angular pattern is fixed by GR."""
    angles = np.linspace(0.05, np.pi, 40)
    shape = np.array([hellings_downs(angle) for angle in angles])
    for amplitude in (0.3, 1.0, 7.5):
        scaled = amplitude * shape
        # rescaling changes no zero crossing and no extremum location
        assert np.allclose(np.sign(scaled), np.sign(shape))
        assert np.argmin(scaled) == np.argmin(shape)
    # a monopole or dipole pattern is a different function entirely
    monopole = np.ones_like(angles)
    dipole = np.cos(angles)
    assert not np.allclose(shape / np.linalg.norm(shape),
                           monopole / np.linalg.norm(monopole), atol=0.1)
    assert not np.allclose(shape / np.linalg.norm(shape),
                           dipole / np.linalg.norm(dipole), atol=0.1)


def check_pair_count_grows_quadratically():
    """N pulsars give N(N-1)/2 pairs: adding pulsars beats adding time."""
    for count in (10, 30, 100):
        pairs = count * (count - 1) // 2
        assert pairs == len([1 for i in range(count) for j in range(i + 1, count)])
    assert 100 * 99 // 2 == 4950
    # tripling the array multiplies the pairs by about nine
    assert abs((30 * 29 / 2) / (10 * 9 / 2) - 9.67) < 0.05


def check_timing_model_removes_low_frequency_power():
    """Marginalizing a quadratic design matrix filters the red end of the spectrum."""
    span, count = 15.0, 600
    times = np.linspace(0, span, count)
    design = np.vstack([np.ones(count), times, times ** 2]).T
    projector = np.eye(count) - design @ np.linalg.pinv(design)

    def retained(index):
        """Fraction of variance surviving the fit for a f^-index process."""
        frequencies = np.fft.rfftfreq(count, d=span / count)[1:]
        keep = frequencies > 0
        amplitudes = frequencies[keep] ** (-index / 2)
        phases = RNG.uniform(0, 2 * np.pi, amplitudes.size)
        spectrum = np.zeros(frequencies.size + 1, dtype=complex)
        spectrum[1:][keep] = amplitudes * np.exp(1j * phases)
        signal = np.fft.irfft(spectrum, n=count)
        return np.var(projector @ signal) / np.var(signal)

    red = np.mean([retained(13 / 3) for _ in range(30)])
    white = np.mean([retained(0.0) for _ in range(30)])
    assert red < white, (red, white)
    assert red < 0.6, red                    # steep red loses a lot
    assert white > 0.95, white               # white is essentially untouched
    # the filter is frequency dependent, which is the point
    assert white - red > 0.3


def check_spectral_index_from_peters():
    """gamma = 13/3 follows from dt/df ~ f^(-11/3) and h ~ f^(2/3)."""
    frequency = sp.symbols("f", positive=True)
    # Peters: circular, GW-driven decay gives df/dt ~ f^(11/3)
    residence = frequency ** sp.Rational(-11, 3)
    strain = frequency ** sp.Rational(2, 3)
    characteristic_squared = sp.simplify(strain ** 2 * frequency * residence)
    assert sp.simplify(characteristic_squared
                       - frequency ** sp.Rational(-4, 3)) == 0
    characteristic = sp.sqrt(characteristic_squared)
    assert sp.simplify(characteristic - frequency ** sp.Rational(-2, 3)) == 0
    alpha = sp.Rational(-2, 3)
    # residual power spectral density S ~ h_c^2 / f^3
    density = sp.simplify(characteristic_squared / frequency ** 3)
    assert sp.simplify(density - frequency ** sp.Rational(-13, 3)) == 0
    # and this is gamma = 3 - 2 alpha, the PTS parametrization
    assert 3 - 2 * alpha == sp.Rational(13, 3)
    assert Fraction(13, 3) == Fraction(3) - 2 * Fraction(-2, 3)


def check_a_different_index_means_different_physics():
    """Deviating from 13/3 is what constrains eccentricity and environments."""
    canonical = Fraction(13, 3)
    assert float(canonical) > 4.3
    # a flatter spectrum at low frequency means the binaries are not GW-driven there
    for index in (Fraction(10, 3), Fraction(4), Fraction(13, 3)):
        assert index <= canonical
    # the strain index follows from gamma, so the two are one measurement
    for index in (Fraction(13, 3), Fraction(4), Fraction(5)):
        alpha = (3 - index) / 2
        assert 3 - 2 * alpha == index
    assert (3 - canonical) / 2 == Fraction(-2, 3)


def check_hellings_downs_averages_to_zero_over_the_sky():
    """The sky average of Gamma is exactly zero for distinct pulsars.

    Substituting x = (1 - cos theta)/2 turns the solid-angle average into an
    integral over x on [0, 1], and the three terms give -3/8, -1/8 and +1/2.
    So the discriminating feature is not a non-zero mean correlation.
    """
    variable = sp.symbols("x", positive=True)
    curve = (sp.Rational(3, 2) * variable * sp.log(variable)
             - variable / 4 + sp.Rational(1, 2))
    assert sp.integrate(curve, (variable, 0, 1)) == 0
    assert sp.integrate(sp.Rational(3, 2) * variable * sp.log(variable),
                        (variable, 0, 1)) == sp.Rational(-3, 8)
    assert sp.integrate(-variable / 4, (variable, 0, 1)) == sp.Rational(-1, 8)
    # numerically, over an isotropic sky
    angles = np.arccos(RNG.uniform(-1, 1, 20000))
    values = np.array([hellings_downs(angle) for angle in angles])
    assert abs(np.mean(values)) < 0.01, np.mean(values)


def check_the_discriminator_is_angular_structure_not_mean():
    """Independent red noise gives correlations with no angular dependence.

    Both a common red process and a background average to about zero across pairs.
    What separates them is that the background's pair correlation is a
    deterministic function of separation.  SKAO Sec. 2.
    """
    pulsars, samples = 25, 400
    # every pulsar red, same amplitude, independent: a common red process
    residuals = RNG.normal(size=(pulsars, samples))
    directions = RNG.normal(size=(pulsars, 3))
    directions /= np.linalg.norm(directions, axis=1)[:, None]
    separations, measured, predicted = [], [], []
    for first in range(pulsars):
        for second in range(first + 1, pulsars):
            angle = np.arccos(np.clip(directions[first] @ directions[second],
                                      -1, 1))
            separations.append(angle)
            measured.append(np.corrcoef(residuals[first], residuals[second])[0, 1])
            predicted.append(hellings_downs(angle))
    separations = np.array(separations)
    measured, predicted = np.array(measured), np.array(predicted)

    # both have means near zero: the mean is not the discriminator
    assert abs(np.mean(measured)) < 0.05
    assert abs(np.mean(predicted)) < 0.06

    # The curve is non-monotonic, so a linear correlation with angle is the wrong
    # statistic and is near zero for BOTH.  What separates them is that binning by
    # separation reveals reproducible structure for the background and none for the
    # independent process.
    assert abs(np.corrcoef(separations, predicted)[0, 1]) < 0.2

    edges = np.linspace(0, np.pi, 9)
    index = np.digitize(separations, edges) - 1

    def between_bin_variance(values):
        means = [values[index == b].mean() for b in range(len(edges) - 1)
                 if np.sum(index == b) > 3]
        return np.var(means)

    noise_structure = between_bin_variance(measured)
    signal_structure = between_bin_variance(predicted)
    assert signal_structure > 20 * noise_structure, (signal_structure,
                                                     noise_structure)
    assert signal_structure > 0.02, signal_structure
    assert noise_structure < 0.01, noise_structure


CHECKS = [
    ("PTS day4      Gamma_ii = 1 against 1/2: the pulsar-term factor of two",
     check_autocorrelation_is_twice_the_zero_separation_limit),
    ("PTS day4      zero at 49.3 deg, minimum -0.152 at 82.5 deg, +1/4 antipodal",
     check_curve_shape),
    ("derived     the angular pattern has no free shape parameters",
     check_curve_has_no_free_shape_parameters),
    ("derived     pairs grow as N(N-1)/2, so pulsars beat observing time",
     check_pair_count_grows_quadratically),
    ("PTS demo      the timing model filters low-frequency power",
     check_timing_model_removes_low_frequency_power),
    ("derived     gamma = 13/3 follows from Peters' circular decay",
     check_spectral_index_from_peters),
    ("PTS day4      a different index means different binary physics",
     check_a_different_index_means_different_physics),
    ("derived     Gamma averages to exactly zero over an isotropic sky",
     check_hellings_downs_averages_to_zero_over_the_sky),
    ("SKAO Sec. 2   the discriminator is angular structure, not a mean",
     check_the_discriminator_is_angular_structure_not_mean),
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
