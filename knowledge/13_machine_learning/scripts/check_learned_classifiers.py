"""Verify learned_classifiers_and_the_likelihood_ratio.md.

The chain is built from the definitions rather than quoted: the minimiser of the
binary cross entropy is the class posterior, the posterior is strictly monotone in
the likelihood ratio, and a monotone reparametrisation leaves the receiver operating
characteristic unchanged.  The loss as printed in the review is also evaluated, and
collapses.

References:
  CCHKM  Cuoco, Cavaglia, Heng, Keitel & Messenger (2024), arXiv:2412.15046, Eq. (1)

Run: python check_learned_classifiers.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

RNG = np.random.default_rng(20260901)


def check_the_printed_loss_is_independent_of_the_label():
    """CCHKM Eq. (1) prints log(yhat) twice, so the label cancels."""
    label, prediction = sp.symbols("y yhat", positive=True)
    printed = label * sp.log(prediction) + (1 - label) * sp.log(prediction)
    assert sp.simplify(printed - sp.log(prediction)) == 0
    assert sp.simplify(sp.diff(printed, label)) == 0
    # the correct form does depend on the label, which is the point of a loss
    correct = label * sp.log(prediction) + (1 - label) * sp.log(1 - prediction)
    assert sp.simplify(sp.diff(correct, label)) != 0


def check_cross_entropy_is_minimised_by_the_class_posterior():
    """argmin over q of -(p log q + (1-p) log(1-q)) is q = p, symbolically and numerically."""
    truth, guess = sp.symbols("p q", positive=True)
    risk = -(truth * sp.log(guess) + (1 - truth) * sp.log(1 - guess))
    assert sp.solve(sp.diff(risk, guess), guess) == [truth]
    # second derivative positive, so it is a minimum and not a maximum
    curvature = sp.simplify(sp.diff(risk, guess, 2).subs(guess, truth))
    assert sp.simplify(curvature - (1 / (truth * (1 - truth)))) == 0

    probability = 0.37
    grid = np.linspace(1e-6, 1 - 1e-6, 2000001)
    empirical = -(probability * np.log(grid) + (1 - probability) * np.log(1 - grid))
    assert abs(grid[np.argmin(empirical)] - probability) < 1e-6


def check_the_posterior_is_strictly_monotone_in_the_likelihood_ratio():
    """P(signal | d) = 1 / (1 + (1-pi)/(pi Lambda)) increases with Lambda, for any prior."""
    ratio = np.logspace(-3, 8, 4001)
    for prior in (1e-6, 1e-4, 0.5, 0.99):
        posterior = 1.0 / (1.0 + (1 - prior) / (prior * ratio))
        assert np.all(np.diff(posterior) > 0)
    # and it is a reparametrisation, not a rescaling: the map depends on the prior
    low = 1.0 / (1.0 + (1 - 1e-6) / (1e-6 * ratio))
    high = 1.0 / (1.0 + (1 - 0.5) / (0.5 * ratio))
    assert not np.allclose(low, high)


def check_the_two_detectors_have_identical_roc_curves():
    """A converged classifier and a matched filter rank events identically."""
    amplitude = 3.0
    size = 400000
    noise = RNG.normal(0.0, 1.0, size)
    signal = RNG.normal(amplitude, 1.0, size)

    def curve(under_noise, under_signal, thresholds):
        false_alarm = np.array([np.mean(under_noise > t) for t in thresholds])
        efficiency = np.array([np.mean(under_signal > t) for t in thresholds])
        return false_alarm, efficiency

    def posterior(statistic, prior=0.5):
        likelihood_ratio = np.exp(amplitude * statistic - amplitude ** 2 / 2)
        return 1.0 / (1.0 + (1 - prior) / (prior * likelihood_ratio))

    thresholds = np.linspace(-4.0, 8.0, 400)
    far_mf, eff_mf = curve(noise, signal, thresholds)
    far_nn, eff_nn = curve(posterior(noise), posterior(signal), posterior(thresholds))

    # exactly equal, because each threshold maps to the threshold that selects the same set
    assert np.max(np.abs(far_mf - far_nn)) == 0.0
    assert np.max(np.abs(eff_mf - eff_nn)) == 0.0
    # and the curves are not degenerate: the detector actually works
    assert eff_mf[np.argmin(np.abs(far_mf - 0.01))] > 0.5


def check_a_non_monotone_map_does_change_the_roc():
    """The equality is due to monotonicity, so breaking it must break the equality."""
    amplitude = 3.0
    size = 200000
    noise = RNG.normal(0.0, 1.0, size)
    signal = RNG.normal(amplitude, 1.0, size)
    folded_noise = np.abs(noise - amplitude / 2)
    folded_signal = np.abs(signal - amplitude / 2)
    thresholds = np.linspace(0.0, 6.0, 200)
    far_plain = np.array([np.mean(noise > t) for t in thresholds])
    far_folded = np.array([np.mean(folded_noise > t) for t in thresholds])
    eff_plain = np.array([np.mean(signal > t) for t in thresholds])
    eff_folded = np.array([np.mean(folded_signal > t) for t in thresholds])
    assert np.max(np.abs(far_plain - far_folded)) > 0.1
    assert np.max(np.abs(eff_plain - eff_folded)) > 0.1


def check_training_balance_is_not_the_deployment_prior():
    """A network trained near class balance does not output an astrophysical probability."""
    likelihood_ratio = 30.0
    balanced = 1.0 / (1.0 + (1 - 0.5) / (0.5 * likelihood_ratio))
    realistic = 1.0 / (1.0 + (1 - 1e-6) / (1e-6 * likelihood_ratio))
    assert balanced > 0.95
    assert realistic < 1e-4
    # the same evidence, four orders of magnitude apart in probability
    assert balanced / realistic > 1e4


CHECKS = [
    ("CCHKM (1)   the printed loss simplifies to log(yhat), losing the label",
     check_the_printed_loss_is_independent_of_the_label),
    ("derived     cross entropy is minimised by the class posterior",
     check_cross_entropy_is_minimised_by_the_class_posterior),
    ("derived     the posterior is strictly monotone in the likelihood ratio",
     check_the_posterior_is_strictly_monotone_in_the_likelihood_ratio),
    ("derived     classifier and matched filter have identical ROC curves",
     check_the_two_detectors_have_identical_roc_curves),
    ("derived     a non-monotone map does change the ROC",
     check_a_non_monotone_map_does_change_the_roc),
    ("derived     network output is not a probability of astrophysical origin",
     check_training_balance_is_not_the_deployment_prior),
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
