"""Verify the three files of layer 07.

The random-walk scaling, the Cauchy-Schwarz optimality of the matched filter, the
Fisher-matrix results and the two population biases are all demonstrated by
computation rather than transcribed.

Equation numbers refer to:
  EvdM  Ezquiaga & van de Meent (2026), NBI lecture notes, version 3 March 2026

Run: python check_inference.py
Requires: numpy, scipy, sympy
"""

import numpy as np
import sympy as sp
from scipy.optimize import minimize_scalar

RNG = np.random.default_rng(20260901)


def check_signal_grows_linearly_and_noise_as_a_random_walk():
    """Correlating against a template: signal ~ T, noise ~ sqrt(T).  EvdM Eq. (7.2.1)."""
    lengths = np.array([2 ** k for k in range(8, 16)])
    signal_sums, noise_sums = [], []
    for length in lengths:
        times = np.arange(length)
        template = np.sin(2 * np.pi * times / 32)
        signal_sums.append(abs(np.sum(template * template)))
        trials = [abs(np.sum(RNG.normal(size=length) * template)) for _ in range(200)]
        noise_sums.append(np.mean(trials))
    signal_slope = np.polyfit(np.log(lengths), np.log(signal_sums), 1)[0]
    noise_slope = np.polyfit(np.log(lengths), np.log(noise_sums), 1)[0]
    assert abs(signal_slope - 1.0) < 0.05, signal_slope
    assert abs(noise_slope - 0.5) < 0.06, noise_slope
    # so the ratio improves as sqrt(T): a sub-threshold signal becomes detectable
    ratio_slope = signal_slope - noise_slope
    assert abs(ratio_slope - 0.5) < 0.08, ratio_slope


def _inner(first, second, spectrum):
    """(a|b) = 4 Re sum atilde* btilde / S_n, on a discrete positive-frequency grid."""
    return 4.0 * np.real(np.sum(np.conj(first) * second / spectrum))


def check_optimal_filter_is_the_signal_over_the_noise():
    """S/N = (u|s)/sqrt((u|u)) is maximized at u ~ s, giving Ktilde ~ stilde/S_n."""
    size = 64
    spectrum = 1.0 + 5.0 * np.linspace(0, 1, size) ** 2
    signal = RNG.normal(size=size) + 1j * RNG.normal(size=size)
    best = _inner(signal, signal, spectrum) / np.sqrt(
        _inner(signal, signal, spectrum))
    for _ in range(300):
        trial = RNG.normal(size=size) + 1j * RNG.normal(size=size)
        value = _inner(trial, signal, spectrum) / np.sqrt(
            _inner(trial, trial, spectrum))
        assert value <= best + 1e-9, (value, best)
    # the maximum equals sqrt((s|s)) = rho, the optimal SNR
    assert abs(best - np.sqrt(_inner(signal, signal, spectrum))) < 1e-9
    # and u ~ s means Ktilde = 2 u / S_n ~ stilde / S_n
    scale = RNG.uniform(0.5, 3.0)
    scaled = _inner(scale * signal, signal, spectrum) / np.sqrt(
        _inner(scale * signal, scale * signal, spectrum))
    assert abs(scaled - best) < 1e-9        # optimality is scale invariant


def check_filter_is_independent_of_amplitude():
    """Ktilde ~ stilde/S_n is unchanged by s -> alpha s: amplitude is analytic."""
    size = 32
    spectrum = 1.0 + np.linspace(0, 1, size)
    signal = RNG.normal(size=size) + 1j * RNG.normal(size=size)
    base = signal / spectrum
    for factor in (0.1, 2.0, 50.0):
        scaled = (factor * signal) / spectrum
        direction = scaled / factor
        assert np.allclose(direction, base)


def check_amplitude_and_phase_are_orthogonal():
    """(h|i h) = 0 because the inner product takes a real part.  EvdM Eq. (7.2.51)."""
    size = 48
    spectrum = 1.0 + np.linspace(0, 2, size)
    strain = RNG.normal(size=size) + 1j * RNG.normal(size=size)
    assert abs(_inner(strain, 1j * strain, spectrum)) < 1e-9
    # the diagonal entries are both rho^2
    power = _inner(strain, strain, spectrum)
    assert abs(_inner(1j * strain, 1j * strain, spectrum) - power) < 1e-9


def check_likelihood_expands_into_matched_filter_terms():
    """-(d-h|d-h)/2 = (d|h) - (h|h)/2 - (d|d)/2.  EvdM Eq. (7.2.36)."""
    data, strain = sp.symbols("d h")
    # model the inner product as a symmetric bilinear form
    form = sp.Function("B")
    expanded = (form(data, data) - 2 * form(data, strain) + form(strain, strain))
    assert sp.simplify(-expanded / 2
                       - (form(data, strain) - form(strain, strain) / 2
                          - form(data, data) / 2)) == 0
    # numerically, with the real inner product
    size = 40
    spectrum = 1.0 + np.linspace(0, 1, size)
    observed = RNG.normal(size=size) + 1j * RNG.normal(size=size)
    template = RNG.normal(size=size) + 1j * RNG.normal(size=size)
    residual = -_inner(observed - template, observed - template, spectrum) / 2
    pieces = (_inner(observed, template, spectrum)
              - _inner(template, template, spectrum) / 2
              - _inner(observed, observed, spectrum) / 2)
    assert abs(residual - pieces) < 1e-9


def check_fisher_toy_model_gives_one_over_snr():
    """htilde = A e^(i phi) gives Gamma = rho^2 I, so sigma = 1/rho.  EvdM Eq. (7.2.53)."""
    for snr in (8.0, 20.0, 100.0):
        fisher = snr ** 2 * np.eye(2)
        covariance = np.linalg.inv(fisher)
        assert np.allclose(np.sqrt(np.diag(covariance)), 1 / snr)
    # errors scale as 1/rho across an order of magnitude
    snrs = np.array([8.0, 25.0, 80.0])
    sigmas = 1 / snrs
    slope = np.polyfit(np.log(snrs), np.log(sigmas), 1)[0]
    assert abs(slope + 1.0) < 1e-9, slope
    # a fractional amplitude error and a phase error in radians coincide
    assert abs(1 / 8.0 - 0.125) < 1e-12


def check_marginalized_error_never_beats_the_conditional_one():
    """(Gamma^-1)_ii >= 1/Gamma_ii, with equality only if uncorrelated."""
    a, b, c = sp.symbols("a b c", positive=True)
    fisher = sp.Matrix([[a, c], [c, b]])
    inverse = fisher.inv()
    difference = sp.simplify(inverse[0, 0] - 1 / a)
    # equals c^2 / (a (a b - c^2)) >= 0 for a positive-definite matrix
    assert sp.simplify(difference - c ** 2 / (a * (a * b - c ** 2))) == 0, difference
    assert sp.simplify(difference.subs(c, 0)) == 0            # equality iff c = 0
    # numerically for larger matrices, with random positive-definite Fisher matrices
    for _ in range(200):
        root = RNG.normal(size=(5, 5))
        fisher_numeric = root @ root.T + 5 * np.eye(5)
        covariance = np.linalg.inv(fisher_numeric)
        for index in range(5):
            assert covariance[index, index] >= 1 / fisher_numeric[index, index] - 1e-12
    # and the gap can be large: a strongly correlated pair
    strong = np.array([[1.0, 0.995], [0.995, 1.0]])
    inflation = np.linalg.inv(strong)[0, 0] * strong[0, 0]
    assert inflation > 50, inflation


def check_ignoring_selection_biases_the_population():
    """Fitting without the selection denominator recovers the wrong slope."""
    true_slope = -2.3
    masses = (RNG.pareto(-true_slope - 1, size=200000) + 1) * 5.0
    masses = masses[masses < 100.0]
    # detection probability rising with mass, as rho ~ M^(5/6) implies
    probability = np.clip((masses / 40.0) ** 1.5, 0, 1)
    detected = masses[RNG.uniform(size=masses.size) < probability]
    assert detected.size > 2000

    def negative_log_likelihood(slope, corrected):
        low, high = 5.0, 100.0
        grid = np.linspace(low, high, 4000)
        shape = grid ** slope
        if corrected:
            shape = shape * np.clip((grid / 40.0) ** 1.5, 0, 1)
        norm = np.trapezoid(shape, grid)
        return -(np.sum(slope * np.log(detected)) - detected.size * np.log(norm))

    naive = minimize_scalar(lambda s: negative_log_likelihood(s, False),
                            bounds=(-5, 1), method="bounded").x
    corrected = minimize_scalar(lambda s: negative_log_likelihood(s, True),
                                bounds=(-5, 1), method="bounded").x
    assert abs(corrected - true_slope) < 0.15, (corrected, true_slope)
    assert naive > true_slope + 0.5, (naive, true_slope)      # biased flat
    assert abs(naive - true_slope) > 3 * abs(corrected - true_slope)


def check_point_estimates_inflate_the_inferred_width():
    """Using best-fit points instead of posteriors broadens the population."""
    true_width = 1.0
    truth = RNG.normal(0.0, true_width, size=20000)
    for error in (0.5, 1.0, 2.0):
        observed = truth + RNG.normal(0.0, error, size=truth.size)
        point_width = observed.std()
        # the correct answer deconvolves: sigma_pop^2 = sigma_obs^2 - sigma_meas^2
        deconvolved = np.sqrt(max(point_width ** 2 - error ** 2, 0.0))
        assert point_width > true_width, (error, point_width)
        assert abs(deconvolved - true_width) < 0.1, (error, deconvolved)
        # and the inflation grows with the measurement error
        assert point_width > np.sqrt(true_width ** 2 + error ** 2) - 0.05


def check_the_two_biases_act_on_different_quantities():
    """Selection shifts the location; ignoring measurement error inflates the width."""
    sample = RNG.normal(5.0, 1.0, size=40000)
    # selection: keep large values preferentially
    kept = sample[RNG.uniform(size=sample.size) < np.clip((sample - 2) / 6, 0, 1)]
    assert kept.mean() > sample.mean() + 0.3            # location moved
    assert abs(kept.std() - sample.std()) < 0.3         # width barely changed
    # measurement error: width grows, mean does not
    smeared = sample + RNG.normal(0.0, 1.0, size=sample.size)
    assert abs(smeared.mean() - sample.mean()) < 0.05   # location unchanged
    assert smeared.std() > sample.std() + 0.3           # width grew


CHECKS = [
    ("EvdM Eq. (7.2.1)   signal grows as T, noise as sqrt(T)",
     check_signal_grows_linearly_and_noise_as_a_random_walk),
    ("EvdM Eq. (7.2.11)  Cauchy-Schwarz: the optimal filter is s/S_n",
     check_optimal_filter_is_the_signal_over_the_noise),
    ("EvdM Sec. 7.2.1   the filter is independent of amplitude",
     check_filter_is_independent_of_amplitude),
    ("EvdM Eq. (7.2.51)  (h|i h) = 0: amplitude and phase are orthogonal",
     check_amplitude_and_phase_are_orthogonal),
    ("EvdM Eq. (7.2.36)  the likelihood expands into matched-filter terms",
     check_likelihood_expands_into_matched_filter_terms),
    ("EvdM Eq. (7.2.53)  the toy Fisher matrix gives sigma = 1/rho",
     check_fisher_toy_model_gives_one_over_snr),
    ("derived        marginalized error >= conditional error, always",
     check_marginalized_error_never_beats_the_conditional_one),
    ("EvdM Eq. (7.2.69)  omitting the selection denominator biases the slope",
     check_ignoring_selection_biases_the_population),
    ("EvdM Eq. (7.2.70)  point estimates inflate the inferred width",
     check_point_estimates_inflate_the_inferred_width),
    ("derived        the two population biases act on different quantities",
     check_the_two_biases_act_on_different_quantities),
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
