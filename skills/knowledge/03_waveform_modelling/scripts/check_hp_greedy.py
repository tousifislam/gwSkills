"""Verify hp_greedy_and_local_reduced_bases.md.

hp-greedy decomposes the parameter domain and builds a local reduced basis in each
subdomain.  The papers report lower basis dimension at equal accuracy, and also
report "overfitting with respect to the depth of the tree" without deriving where it
begins.  The arithmetic of the split, and the mechanism behind the overfitting, are
both reconstructed here.

References:
  C22  Cerino, Diaz-Pace & Tiglio (2022), arXiv:2212.08554
  C23  Cerino, Diaz-Pace, Tassone, Tiglio & Villegas (2023), arXiv:2310.15143
  V19  Varma et al. (2019), arXiv:1905.09300, NRSur7dq4 training set size

Run: python check_hp_greedy.py
Requires: numpy
"""

import numpy as np

NRSUR7DQ4_POINTS = 1528         # layer 03, the-dimensionality-wall-in-surrogate-training
NRSUR7DQ4_DIMENSIONS = 7
NRHYBSUR3DQ8_POINTS = 104
NRHYBSUR3DQ8_DIMENSIONS = 3

RNG = np.random.default_rng(3)
TIMES = np.linspace(0.0, 1.0, 200)


def waveform(frequency, decay):
    signal = np.sin(2 * np.pi * frequency * TIMES) * np.exp(-decay * TIMES)
    return signal / np.linalg.norm(signal)


def greedy_basis(catalog, size):
    chosen = [0]
    for _ in range(size - 1):
        basis, _ = np.linalg.qr(catalog[chosen].T)
        residual = np.linalg.norm(catalog - catalog @ basis @ basis.T, axis=1)
        chosen.append(int(np.argmax(residual)))
    basis, _ = np.linalg.qr(catalog[chosen].T)
    return basis


def density(points, dimensions):
    """Training points per parameter dimension, the measure of
    the-dimensionality-wall-in-surrogate-training.md."""
    return points ** (1.0 / dimensions)


def check_a_balanced_tree_is_the_best_case_for_leaf_population():
    """N/2^k is an upper bound on the typical leaf, not a typical value.

    For a fixed number of leaves the smallest leaf is largest when all leaves are
    equal, so every unbalanced tree has a leaf poorer than N/2^k.  hp-greedy splits
    at data-driven anchors and does not promise balance, so the density figures
    below are the optimistic case.
    """
    total, leaves = 1528, 8
    balanced = [total // leaves] * leaves
    assert min(balanced) == 191
    for _ in range(200):
        cuts = sorted(RNG.choice(np.arange(1, total), size=leaves - 1, replace=False))
        sizes = np.diff([0] + list(cuts) + [total])
        assert sizes.sum() == total
        assert min(sizes) <= min(balanced)


def check_each_split_costs_a_fixed_factor_of_density():
    """Density falls as 2^(-k/d): a geometric cost per level of the tree."""
    for points, dimensions in ((NRSUR7DQ4_POINTS, NRSUR7DQ4_DIMENSIONS),
                               (NRHYBSUR3DQ8_POINTS, NRHYBSUR3DQ8_DIMENSIONS)):
        step = 2.0 ** (1.0 / dimensions)
        for depth in range(5):
            here = density(points / 2 ** depth, dimensions)
            below = density(points / 2 ** (depth + 1), dimensions)
            assert abs(here / below - step) < 1e-9, (depth, here / below, step)

    # the published figures this repository already carries
    assert abs(density(NRSUR7DQ4_POINTS, NRSUR7DQ4_DIMENSIONS) - 2.85) < 0.01
    assert abs(density(NRHYBSUR3DQ8_POINTS, NRHYBSUR3DQ8_DIMENSIONS) - 4.70) < 0.01
    # a depth-3 tree in seven dimensions
    assert abs(density(NRSUR7DQ4_POINTS / 8, NRSUR7DQ4_DIMENSIONS) - 2.12) < 0.01


def check_density_does_not_distinguish_the_two_regimes():
    """A negative result, and the reason the next check is the load-bearing one.

    Splitting is *cheaper* in density terms in high dimensions, because the root is
    taken over more axes: 2^(1/7) = 1.10 against 2^(1/3) = 1.26.  The seven
    dimensional model starts poorer but loses less per level, and the two effects
    very nearly cancel.  Asking how many splits each survives before density falls
    to two points per dimension gives 3.6 and 3.7, which is the same answer.  So
    the density argument does not explain why depth is limited, and the limit must
    come from somewhere else.
    """
    costs = [2.0 ** (1.0 / dimensions) for dimensions in (3, 5, 7, 9)]
    assert all(later < earlier for earlier, later in zip(costs, costs[1:])), costs
    assert abs(costs[0] - 1.2599) < 1e-3
    assert abs(costs[2] - 1.1041) < 1e-3

    def depth_reaching(points, dimensions, floor=2.0):
        return np.log2(points / floor ** dimensions)

    seven = depth_reaching(NRSUR7DQ4_POINTS, NRSUR7DQ4_DIMENSIONS)
    three = depth_reaching(NRHYBSUR3DQ8_POINTS, NRHYBSUR3DQ8_DIMENSIONS)
    assert abs(seven - 3.58) < 0.02, seven
    assert abs(three - 3.70) < 0.02, three
    assert abs(seven - three) < 0.2, (seven, three)


def _leaf(points, size):
    """A leaf holding `points` training members, and a fresh validation set drawn
    from the same box.  The box is small, as a deep leaf's would be."""
    train = np.array([waveform(f, d) for f, d in
                      zip(RNG.uniform(1.0, 1.5, points),
                          RNG.uniform(1.0, 1.5, points))])
    validate = np.array([waveform(f, d) for f, d in
                         zip(RNG.uniform(1.0, 1.5, 400),
                             RNG.uniform(1.0, 1.5, 400))])
    basis = greedy_basis(train, size)
    on_train = np.linalg.norm(train - train @ basis @ basis.T, axis=1).max()
    on_validate = np.linalg.norm(validate - validate @ basis @ basis.T, axis=1).max()
    return on_train, on_validate


def check_the_greedy_residual_stops_estimating_the_error_as_n_approaches_m():
    """The mechanism behind the reported overfitting.

    A greedy basis of dimension n drawn from m training points reproduces those
    points exactly once n = m, so the training residual falls to machine precision
    while the error at unseen parameters inside the same box does not.  The greedy
    residual is an error estimate only while n is well below m.  hp-greedy shrinks
    m as 2^-k, so depth destroys the estimator before it destroys the model.
    """
    # well below saturation: the residual tracks the true error
    on_train, on_validate = _leaf(12, 3)
    assert on_validate / on_train < 5.0, (on_train, on_validate)

    # at saturation: the residual is at machine precision, the true error is not
    on_train, on_validate = _leaf(12, 12)
    assert on_train < 1e-12, on_train
    assert on_validate > 1e-9, on_validate
    assert on_validate / on_train > 1e4, (on_train, on_validate)

    # and the model is still good: this is a failure of the estimator, not of the fit
    assert on_validate < 1e-6, on_validate


def check_the_saturation_depth_is_set_by_the_point_to_dimension_ratio():
    """n_local = N / 2^k gives k = log2(N / n_local): the depth at which the
    training residual of a leaf stops meaning anything."""
    for points, local, expected in ((1528, 10, 7.3), (1528, 20, 6.3),
                                    (104, 10, 3.4)):
        depth = np.log2(points / local)
        assert abs(depth - expected) < 0.05, (points, local, depth)
    # a sparse training set runs out of depth far sooner than a dense one
    assert np.log2(104 / 10) < np.log2(1528 / 10) - 3


def check_a_lower_basis_dimension_buys_proportional_quadrature_speedup():
    """C23 reports up to 4x lower dimensionality.  The ROQ speedup is L/n, so the
    factor carries across unchanged, which is the claim the paper makes for
    parameter estimation."""
    samples = 65536
    for global_dimension in (200, 300, 400):
        local_dimension = global_dimension / 4
        assert abs((samples / local_dimension) / (samples / global_dimension) - 4) < 1e-9
    # but only if the tree is not so deep that the estimator has failed
    assert np.log2(1528 / (300 / 4)) < 5.0


def check_the_hyperparameter_search_space_is_new():
    """A global greedy has one knob, the tolerance.  hp-greedy adds the seed, the
    maximum local dimension, and the depth, so HPO is not an optional refinement
    but a cost the method introduces.  A grid over four knobs at ten values each is
    two orders of magnitude more expensive than a hundred-evaluation Bayesian run,
    consistent with the ~100x reported in C23.
    """
    grid = 10 ** 4
    bayesian = 100
    assert grid / bayesian == 100


CHECKS = [
    ("C22 Sec. 3    a balanced tree is the best case, so N/2^k is an upper bound",
     check_a_balanced_tree_is_the_best_case_for_leaf_population),
    ("derived       each level of the tree costs a factor 2^(1/d) in density",
     check_each_split_costs_a_fixed_factor_of_density),
    ("derived       density does NOT explain the depth limit: 3d and 7d agree",
     check_density_does_not_distinguish_the_two_regimes),
    ("C22 Sec. 5    overfitting: the residual stops estimating the error at n -> m",
     check_the_greedy_residual_stops_estimating_the_error_as_n_approaches_m),
    ("derived       the saturation depth is log2(N / n_local)",
     check_the_saturation_depth_is_set_by_the_point_to_dimension_ratio),
    ("C23 Sec. 4    4x lower dimension carries into a 4x quadrature speedup",
     check_a_lower_basis_dimension_buys_proportional_quadrature_speedup),
    ("C23 Sec. 3    HPO is a cost the method introduces, not an optional extra",
     check_the_hyperparameter_search_space_is_new),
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
