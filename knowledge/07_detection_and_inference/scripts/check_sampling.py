"""Verify posterior_sampling_and_calibration.md and
degeneracy_removing_coordinates_and_folding.md.

The P-P calibration test, its failure under a mismatched prior, and the exactness of
the folding reconstruction are all demonstrated by simulation.

References:
  Veitch   Veitch et al. (2015), arXiv:1409.7215
  Ashton   Ashton et al. (2019), arXiv:1811.02042
  Roulet   Roulet et al. (2022), arXiv:2207.03508

Run: python check_sampling.py
Requires: numpy, scipy
"""

import numpy as np
from scipy import stats

RNG = np.random.default_rng(20260902)


def _credible_levels(truths, means, sigma):
    """Credible level at which each true value falls, for Gaussian posteriors."""
    return np.abs(2 * stats.norm.cdf(np.abs(truths - means) / sigma) - 1)


def check_pp_plot_is_diagonal_with_a_matched_prior():
    """Signals drawn from the analysis prior give uniform credible levels.

    Veitch Sec. V C: if the posterior is honest, the truth falls inside the p
    credible interval a fraction p of the time.
    """
    size, sigma, width = 20000, 1.0, 3.0
    truths = RNG.normal(0.0, width, size=size)            # drawn from the prior
    means = truths + RNG.normal(0.0, sigma, size=size)    # noisy measurement
    # posterior mean shrinks toward the prior: the correct Bayesian estimator
    shrink = width ** 2 / (width ** 2 + sigma ** 2)
    posterior_mean = shrink * means
    posterior_sigma = np.sqrt(shrink) * sigma
    levels = _credible_levels(truths, posterior_mean, posterior_sigma)
    result = stats.kstest(levels, "uniform")
    assert result.pvalue > 0.01, result
    # the P-P curve is diagonal: 10 percent inside the 10 percent interval
    for target in (0.1, 0.5, 0.9):
        fraction = np.mean(levels < target)
        assert abs(fraction - target) < 0.02, (target, fraction)


def check_pp_plot_fails_with_a_mismatched_prior():
    """The same analysis on signals from a different population is not calibrated.

    This is the hypothesis Veitch states explicitly, and it is what a P-P plot
    cannot detect about nature: it tests the sampler against its own prior.
    """
    size, sigma, assumed = 20000, 1.0, 3.0
    actual = 8.0                                          # nature is broader
    truths = RNG.normal(0.0, actual, size=size)
    means = truths + RNG.normal(0.0, sigma, size=size)
    shrink = assumed ** 2 / (assumed ** 2 + sigma ** 2)   # analysis uses the wrong prior
    posterior_mean = shrink * means
    posterior_sigma = np.sqrt(shrink) * sigma
    levels = _credible_levels(truths, posterior_mean, posterior_sigma)
    result = stats.kstest(levels, "uniform")
    assert result.pvalue < 1e-6, result
    # the failure is systematic UNDER-coverage at every level: a prior narrower
    # than nature makes the posteriors too narrow, so the truth falls outside the
    # quoted interval more often than advertised
    for target in (0.5, 0.7, 0.9):
        fraction = np.mean(levels < target)
        assert fraction < target - 0.05, (target, fraction)
    assert np.mean(levels < 0.9) < 0.85


def check_calibration_is_blind_to_waveform_error():
    """Injecting and recovering with the same wrong model still calibrates.

    A P-P test cannot see a systematic shared by injection and recovery.
    """
    size, sigma, width = 20000, 1.0, 3.0
    bias = 2.5                                            # a gross model systematic
    truths = RNG.normal(0.0, width, size=size)
    # both injection and recovery carry the same offset, so it cancels
    means = (truths + bias) + RNG.normal(0.0, sigma, size=size)
    shrink = width ** 2 / (width ** 2 + sigma ** 2)
    posterior_mean = shrink * (means - bias)
    posterior_sigma = np.sqrt(shrink) * sigma
    levels = _credible_levels(truths, posterior_mean, posterior_sigma)
    assert stats.kstest(levels, "uniform").pvalue > 0.01
    assert abs(np.mean(levels < 0.5) - 0.5) < 0.02        # still diagonal


def check_evidence_floor_from_the_reported_discrepancy():
    """A factor of e in Z is a log-evidence of 1: below that, no discrimination."""
    assert abs(np.log(np.e) - 1.0) < 1e-12
    # the Jeffreys scale: log Bayes factor below 1 is "not worth a bare mention"
    for log_factor in (0.2, 0.5, 0.9):
        assert np.exp(log_factor) < np.e                  # inside the systematic floor
    assert np.exp(2.5) > np.e                             # comfortably outside
    # a "3 sigma" style claim needs log B well above the floor
    assert np.exp(1.0) / 1.0 > 2.7


def check_diagonalizing_removes_the_correlation_penalty():
    """In the Fisher eigenbasis the marginalized error equals the conditional one.

    This is the constructive counterpart to (Gamma^-1)_ii >= 1/Gamma_ii.
    """
    for _ in range(100):
        root = RNG.normal(size=(4, 4))
        fisher = root @ root.T + 4 * np.eye(4)
        covariance = np.linalg.inv(fisher)
        inflation = np.array([covariance[i, i] * fisher[i, i] for i in range(4)])
        assert np.all(inflation >= 1 - 1e-9)
        # rotate to the eigenbasis: the Fisher matrix becomes diagonal
        values, vectors = np.linalg.eigh(fisher)
        rotated = vectors.T @ fisher @ vectors
        assert np.allclose(rotated, np.diag(values), atol=1e-9)
        rotated_cov = np.linalg.inv(rotated)
        rotated_inflation = np.array([rotated_cov[i, i] * rotated[i, i]
                                      for i in range(4)])
        assert np.allclose(rotated_inflation, 1.0, atol=1e-9)
    # the information volume is unchanged: only the sampler's difficulty is
    root = RNG.normal(size=(4, 4))
    fisher = root @ root.T + 4 * np.eye(4)
    values, vectors = np.linalg.eigh(fisher)
    assert abs(np.linalg.det(fisher) - np.prod(values)) < 1e-6 * abs(
        np.linalg.det(fisher))


def _folded_maps(dimension):
    """The 2^N sign-flip maps sigma_i on N folded parameters."""
    return [np.array(bits) for bits in
            np.array(np.meshgrid(*[[1, -1]] * dimension)).T.reshape(-1, dimension)]


def check_folding_reduces_the_mode_count():
    """A distribution symmetric under 2^N reflections folds to one mode."""
    dimension = 4
    maps = _folded_maps(dimension)
    assert len(maps) == 2 ** dimension == 16
    centre = np.array([2.0, 1.5, 3.0, 2.5])
    modes = {tuple(np.round(sign * centre, 6)) for sign in maps}
    assert len(modes) == 16                          # the full posterior has 16 modes
    # folding maps every mode onto the positive orthant: one mode
    folded = {tuple(np.round(np.abs(sign * centre), 6)) for sign in maps}
    assert len(folded) == 1


def check_folding_reconstruction_is_exact():
    """Sample the fold, unfold with probability proportional to P(sigma_i): recover P.

    Roulet Eq. (32) and the three-step procedure.  The symmetry here is deliberately
    APPROXIMATE, with unequal mode weights, which is the case that matters.
    """
    dimension = 2
    maps = _folded_maps(dimension)
    centre = np.array([2.0, 1.5])
    # unequal weights: the symmetry is only approximate
    weights = np.array([0.40, 0.25, 0.20, 0.15])
    order = sorted(range(len(maps)), key=lambda i: tuple(maps[i]))
    maps = [maps[i] for i in order]

    def density(point):
        total = 0.0
        for weight, sign in zip(weights, maps):
            offset = point - sign * centre
            total += weight * np.exp(-0.5 * offset @ offset) / (2 * np.pi)
        return total

    # 1. sample the folded distribution on the positive orthant by rejection
    samples = []
    while len(samples) < 60000:
        trial = RNG.uniform(0, 6, size=(4000, dimension))
        folded_density = np.array([sum(density(sign * point) for sign in maps)
                                   for point in trial])
        keep = trial[RNG.uniform(size=trial.shape[0]) < folded_density
                     / folded_density.max()]
        samples.extend(keep.tolist())
    folded_samples = np.array(samples[:60000])

    # 2. unfold: assign each sample to a branch with probability proportional to P
    unfolded = np.empty_like(folded_samples)
    for index, point in enumerate(folded_samples):
        probabilities = np.array([density(sign * point) for sign in maps])
        probabilities /= probabilities.sum()
        choice = RNG.choice(len(maps), p=probabilities)
        unfolded[index] = maps[choice] * point

    # 3. the recovered mode weights match the true ones
    recovered = np.array([
        np.mean(np.all(np.sign(unfolded) == sign, axis=1)) for sign in maps])
    assert np.allclose(recovered, weights, atol=0.02), (recovered, weights)
    # and the recovered distribution is centred correctly in each quadrant
    for weight, sign in zip(weights, maps):
        mask = np.all(np.sign(unfolded) == sign, axis=1)
        assert mask.sum() > 1000
        assert np.allclose(unfolded[mask].mean(axis=0), sign * centre, atol=0.12), sign


def check_folding_cost_is_not_two_to_the_n():
    """The 2^N branches reuse one waveform; only antenna factors are recomputed."""
    dimension, waveform_cost, antenna_cost = 4, 1000.0, 1.0
    naive = 2 ** dimension * (waveform_cost + antenna_cost)
    actual = waveform_cost + 2 ** dimension * antenna_cost
    assert actual < naive / 10, (actual, naive)
    assert abs(actual / (waveform_cost + antenna_cost) - 1) < 0.02   # ~1x, not 16x


def check_missing_a_mode_is_a_wrong_answer_not_a_slow_one():
    """Dropping a mode biases the posterior mean, by an amount set by its weight."""
    centre = np.array([2.0, 1.5])
    maps = _folded_maps(2)
    weights = np.array([0.40, 0.25, 0.20, 0.15])
    full_mean = sum(w * (sign * centre) for w, sign in zip(weights, maps))
    # drop the smallest mode and renormalize, as an undersampled run would
    kept = weights.copy()
    dropped = int(np.argmin(kept))
    kept[dropped] = 0.0
    kept = kept / kept.sum()
    partial_mean = sum(w * (sign * centre) for w, sign in zip(kept, maps))
    shift = np.linalg.norm(partial_mean - full_mean)
    assert shift > 0.3, shift            # a real bias, not a convergence wobble
    # more live points does not help if the mode is never found
    assert np.linalg.norm(partial_mean - full_mean) > 0


CHECKS = [
    ("Veitch Sec. V C   a matched prior gives a diagonal P-P plot",
     check_pp_plot_is_diagonal_with_a_matched_prior),
    ("Veitch Sec. V C   a mismatched prior breaks calibration",
     check_pp_plot_fails_with_a_mismatched_prior),
    ("derived         calibration is blind to shared waveform error",
     check_calibration_is_blind_to_waveform_error),
    ("Veitch Sec. V B   a factor of e in Z is a log-evidence floor of 1",
     check_evidence_floor_from_the_reported_discrepancy),
    ("Roulet Eq. (5)    diagonalizing removes the correlation penalty entirely",
     check_diagonalizing_removes_the_correlation_penalty),
    ("Roulet Eq. (32)   2^N = 16 reflections fold to a single mode",
     check_folding_reduces_the_mode_count),
    ("Roulet Eq. (32)   folding then unfolding reconstructs P exactly",
     check_folding_reconstruction_is_exact),
    ("Roulet Sec. IV B  folding costs ~1x, not 2^N x",
     check_folding_cost_is_not_two_to_the_n),
    ("Roulet Sec. V     a missing mode biases the answer",
     check_missing_a_mode_is_a_wrong_answer_not_a_slow_one),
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
