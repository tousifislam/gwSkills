"""Verify neural_posterior_estimation_and_js_divergence.md and
amortized_inference_and_the_training_prior.md.

The Jensen-Shannon divergence is built from its definition, so both its bounds and
the small-separation law are derived rather than quoted, and the version printed in
the review is evaluated alongside to show what it returns.  The importance-sampling
cost is derived analytically and confirmed by simulation, including the bias of the
effective-sample-size estimator itself.

References:
  CCHKM  Cuoco, Cavaglia, Heng, Keitel & Messenger (2024), arXiv:2412.15046,
         Sec. 8.2, Eqs. (2) and (3); Sec. 8.5

Run: python check_neural_posteriors.py
Requires: numpy, scipy
"""

import numpy as np
from scipy.optimize import brentq

GRID = np.linspace(-60.0, 60.0, 600001)
STEP = GRID[1] - GRID[0]
FLOOR = 0.002                       # nats, Romero-Shaw et al. (2020)
RNG = np.random.default_rng(20260901)


def gaussian(mean, width=1.0):
    density = np.exp(-0.5 * ((GRID - mean) / width) ** 2) / (width * np.sqrt(2 * np.pi))
    return density / (density.sum() * STEP)


def kullback_leibler(first, second):
    """Int p log(p/q).  The logarithm is of the ratio."""
    support = first > 1e-300
    return float(np.sum(first[support]
                        * np.log(first[support] / np.maximum(second[support], 1e-300)))
                 * STEP)


def jensen_shannon(first, second):
    mixture = 0.5 * (first + second)
    return 0.5 * (kullback_leibler(first, mixture) + kullback_leibler(second, mixture))


def jensen_shannon_as_printed(first, second):
    """CCHKM Eq. (3) literally: a ratio of logarithms, and q in place of the mixture."""
    def wrong(numerator, denominator):
        support = (numerator > 1e-300) & (denominator > 1e-300)
        return float(np.sum(numerator[support]
                            * np.log(numerator[support]) / np.log(denominator[support]))
                     * STEP)
    return 0.5 * (wrong(first, second) + wrong(second, first))


def check_the_divergence_is_bounded_by_log_two():
    """Zero for identical distributions, ln 2 for disjoint ones, never more."""
    reference = gaussian(0.0)
    assert abs(jensen_shannon(reference, reference)) < 1e-12
    assert abs(jensen_shannon(reference, gaussian(30.0)) - np.log(2)) < 1e-12
    for separation in (0.0, 0.5, 1.0, 2.0, 5.0, 10.0, 20.0, 30.0):
        assert jensen_shannon(reference, gaussian(separation)) <= np.log(2) + 1e-9
    assert abs(np.log(2) - 0.6931471805599453) < 1e-15


def check_the_printed_definition_contradicts_the_next_sentence():
    """CCHKM Eq. (3) gives JS(p, p) = 1, while the following line states it is 0."""
    reference = gaussian(0.0)
    assert abs(jensen_shannon_as_printed(reference, reference) - 1.0) < 1e-6
    assert abs(jensen_shannon(reference, reference)) < 1e-12


def check_the_small_separation_law():
    """JS -> d^2 / 8, so the physical quantity is sqrt(8 JS) in units of the width."""
    for separation in (0.05, 0.1, 0.2):
        exact = jensen_shannon(gaussian(0.0), gaussian(separation))
        assert abs(exact / (separation ** 2 / 8) - 1.0) < 0.006
    # and it degrades once the distributions really separate
    exact = jensen_shannon(gaussian(0.0), gaussian(0.8))
    assert exact / (0.8 ** 2 / 8) < 0.94


def check_the_published_results_straddle_the_floor():
    """A CVAE sits above the resolution of the test, a normalising flow below it."""
    def shift(target):
        return brentq(lambda d: jensen_shannon(gaussian(0.0), gaussian(d)) - target,
                      1e-4, 3.0)

    vitamin, dingo = 1e-2, 1e-3
    assert vitamin > FLOOR > dingo
    assert abs(vitamin / FLOOR - 5.0) < 1e-9
    assert abs(dingo / FLOOR - 0.5) < 1e-9
    # a factor of ten in nats is only a factor of about three in posterior shift
    assert abs(shift(vitamin) / shift(dingo) - np.sqrt(10.0)) < 0.02
    for target, expected in ((dingo, 0.0895), (FLOOR, 0.1266), (vitamin, 0.2843)):
        assert abs(shift(target) - expected) < 0.001
        assert abs(shift(target) / np.sqrt(8 * target) - 1.0) < 0.01
    # the useful range of the statistic is a third of a percent of its range
    assert abs(FLOOR / np.log(2) - 0.00289) < 1e-5


def check_a_divergence_of_a_few_nats_is_impossible():
    """CCHKM Sec. 8.5 quotes O(few) nats, which exceeds the ceiling."""
    assert 3.0 > np.log(2)
    assert abs(3.0 / np.log(2) - 4.33) < 0.01


def check_effective_sample_size_falls_as_a_gaussian():
    """ESS/N = exp(-d^2) for a unit-variance target displaced by d."""
    size = 400000
    for displacement in (0.25, 0.5, 1.0):
        draws = RNG.normal(0.0, 1.0, size)
        log_weight = -0.5 * (draws - displacement) ** 2 + 0.5 * draws ** 2
        weight = np.exp(log_weight - log_weight.max())
        measured = weight.sum() ** 2 / np.sum(weight ** 2) / size
        predicted = np.exp(-displacement ** 2)
        assert abs(measured / predicted - 1.0) < 0.05, (displacement, measured, predicted)
    # half a width is nearly free, three widths costs four orders of magnitude
    assert np.exp(-0.5 ** 2) > 0.77
    assert np.exp(-3.0 ** 2) < 1.3e-4
    assert np.exp(-0.5 ** 2) / np.exp(-3.0 ** 2) > 6000


def check_the_effective_sample_size_estimator_is_optimistic_when_it_matters():
    """Once the weights are dominated by a few draws, the estimate of their spread is too."""
    size = 200000
    displacement = 3.0
    draws = RNG.normal(0.0, 1.0, size)
    log_weight = -0.5 * (draws - displacement) ** 2 + 0.5 * draws ** 2
    weight = np.exp(log_weight - log_weight.max())
    measured = weight.sum() ** 2 / np.sum(weight ** 2) / size
    predicted = np.exp(-displacement ** 2)
    assert measured > 5 * predicted
    # the same estimator is reliable where the proposal is good
    draws = RNG.normal(0.0, 1.0, size)
    log_weight = -0.5 * (draws - 0.5) ** 2 + 0.5 * draws ** 2
    weight = np.exp(log_weight - log_weight.max())
    good = weight.sum() ** 2 / np.sum(weight ** 2) / size
    assert abs(good / np.exp(-0.25) - 1.0) < 0.05


def check_importance_sampling_reintroduces_the_likelihood():
    """The 1e6 to 1e3 reduction is a thousandfold gain, paid for with a noise model."""
    assert 1e6 / 1e3 == 1000.0
    # a good proposal is what makes 1e3 enough: at 1e3 draws it must be within ~1 width
    for displacement in (0.5, 1.0):
        assert 1e3 * np.exp(-displacement ** 2) > 300
    assert 1e3 * np.exp(-3.0 ** 2) < 1.0


CHECKS = [
    ("derived     JS is zero for identical, ln 2 for disjoint, never more",
     check_the_divergence_is_bounded_by_log_two),
    ("CCHKM (3)   the printed definition returns JS(p,p) = 1, not 0",
     check_the_printed_definition_contradicts_the_next_sentence),
    ("derived     JS -> d^2/8, so the physical quantity is sqrt(8 JS)",
     check_the_small_separation_law),
    ("derived     0.089 sigma and 0.284 sigma straddle the 0.002 nat floor",
     check_the_published_results_straddle_the_floor),
    ("CCHKM 8.5   a JS of a few nats exceeds the ceiling by 4.3 times",
     check_a_divergence_of_a_few_nats_is_impossible),
    ("derived     ESS/N = exp(-d^2), Gaussian not linear in the drift",
     check_effective_sample_size_falls_as_a_gaussian),
    ("derived     the ESS estimator is optimistic exactly when it matters",
     check_the_effective_sample_size_estimator_is_optimistic_when_it_matters),
    ("CCHKM 8.2   1e6 to 1e3 evaluations needs a proposal within about one width",
     check_importance_sampling_reintroduces_the_likelihood),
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
