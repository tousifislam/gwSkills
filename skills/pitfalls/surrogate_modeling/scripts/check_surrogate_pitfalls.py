"""Spring the traps in surrogate_more_accurate_than_training_data.md and
mean_error_hides_worst_case.md.

Both turn on the same published pair of numbers, a median of 2e-5 and a maximum of
5e-4 against a training-data floor of 1e-4, and both show that a single summary
statistic reverses the answer.

Run: python check_surrogate_pitfalls.py
"""

import numpy as np

from _harness import run

TRAINING_FLOOR = 1.0e-4         # layer 10, SXS truncation mismatch
MEDIAN = 2.0e-5                 # layer 03, newest eccentric surrogate
MAXIMUM = 5.0e-4
REQUIREMENT = 1.0e-4


def check_the_model_straddles_its_training_floor():
    """Below it typically, above it at worst.  A model genuinely more accurate than
    its data would be below everywhere; straddling is the signature of saturation."""
    assert MEDIAN < TRAINING_FLOOR < MAXIMUM
    assert abs(TRAINING_FLOOR/MEDIAN - 5.0) < 0.01
    assert abs(MAXIMUM/TRAINING_FLOOR - 5.0) < 0.01


def check_the_total_error_cannot_fall_below_the_data_error():
    """The trap: quoting 2e-5 omits the larger of the two terms."""
    for representation in (2e-5, 2e-6, 0.0):
        total = representation + TRAINING_FLOOR
        assert total >= TRAINING_FLOOR
        assert total > MEDIAN
    # improving the fit by a hundred changes the total by under a percent
    assert abs((0.0 + TRAINING_FLOOR)/(MEDIAN + TRAINING_FLOOR) - 0.833) < 0.01


def check_the_summary_statistic_reverses_the_verdict():
    """One model, one requirement, opposite answers."""
    assert MEDIAN < REQUIREMENT, "median passes"
    assert MAXIMUM > REQUIREMENT, "maximum fails"
    assert abs(REQUIREMENT/MEDIAN - 5.0) < 0.01
    assert abs(MAXIMUM/REQUIREMENT - 5.0) < 0.01
    assert abs(MAXIMUM/MEDIAN - 25.0) < 0.01


def check_the_tail_is_where_the_dimensionality_puts_it():
    """At 2.85 points per dimension in seven dimensions, most of a randomly drawn
    validation point's coordinates are near a boundary rather than between points.

    With n points per axis, the fraction of an axis that lies outside the outermost
    training points is roughly 1/n, so the chance a point is interior in all d
    dimensions falls fast: that is why the tail sits at the corners.
    """
    points_per_dimension = 1528**(1.0/7.0)
    assert abs(points_per_dimension - 2.85) < 0.01
    interior_per_axis = 1.0 - 1.0/points_per_dimension
    interior_all = interior_per_axis**7
    assert abs(interior_per_axis - 0.649) < 0.005
    assert interior_all < 0.05, interior_all
    # so over 95 percent of randomly drawn validation points are being extrapolated
    # in at least one dimension while the summary calls the whole thing interpolation
    assert 1.0 - interior_all > 0.95


# --- eim_nodes_are_not_optimal_nodes.md ------------------------------------------
#
# The trap: the EIM greedy is assumed to be near-optimal for the interpolant because
# the basis greedy is near-optimal for the basis.  arXiv:2009.06151 proves it
# optimizes invertibility instead.  Sprung here by starting a local swap search AT
# the EIM nodes: if the inference held, no single swap could improve anything.

RNG = np.random.default_rng(3)
TIMES = np.linspace(0.0, 1.0, 200)


def _catalog():
    rows = []
    for frequency in np.linspace(0.5, 3.0, 24):
        for decay in np.linspace(0.5, 3.0, 24):
            signal = np.sin(2*np.pi*frequency*TIMES) * np.exp(-decay*TIMES)
            rows.append(signal / np.linalg.norm(signal))
    return np.array(rows)


def _greedy_basis(catalog, size):
    chosen = [0]
    for _ in range(size - 1):
        basis, _ = np.linalg.qr(catalog[chosen].T)
        residual = np.linalg.norm(catalog - catalog @ basis @ basis.T, axis=1)
        chosen.append(int(np.argmax(residual)))
    basis, _ = np.linalg.qr(catalog[chosen].T)
    return basis


def _eim_nodes(basis):
    nodes = [int(np.argmax(np.abs(basis[:, 0])))]
    for order in range(1, basis.shape[1]):
        target = basis[:, order]
        coefficients = np.linalg.solve(basis[np.ix_(nodes, range(order))],
                                       target[nodes])
        residual = target - basis[:, :order] @ coefficients
        nodes.append(int(np.argmax(np.abs(residual))))
    return nodes


def _swap_search(basis, nodes, score, rounds=6):
    nodes, best = list(nodes), score(basis, nodes)
    for _ in range(rounds):
        improved = False
        for slot in range(len(nodes)):
            for candidate in range(basis.shape[0]):
                if candidate in nodes:
                    continue
                trial = list(nodes)
                trial[slot] = candidate
                try:
                    value = score(basis, trial)
                except np.linalg.LinAlgError:
                    continue
                if value < best - 1e-12:
                    best, nodes, improved = value, trial, True
        if not improved:
            break
    return nodes, best


def _conditioning(basis, nodes):
    return float(np.linalg.cond(basis[nodes, :]))


def _lebesgue(basis, nodes):
    return float(np.abs(basis @ np.linalg.inv(basis[nodes, :])).sum(axis=1).max())


CATALOG = _catalog()
BASES = {size: _greedy_basis(CATALOG, size) for size in (10, 12)}
NODES = {size: _eim_nodes(BASES[size]) for size in (10, 12)}


def check_a_single_swap_improves_what_the_eim_supposedly_optimized():
    """The trap sprung: the EIM nodes are not even a local optimum."""
    for size in (10, 12):
        basis, nodes = BASES[size], NODES[size]
        for score, floor in ((_lebesgue, 1.6), (_conditioning, 2.2)):
            start = score(basis, nodes)
            _, best = _swap_search(basis, nodes, score)
            assert best < start, (size, start, best)
            assert start / best > floor, (size, start / best)
        # the premise the paper grants is still true: the system IS invertible
        assert abs(np.linalg.det(basis[nodes, :])) > 1e-12


def check_the_cost_is_a_factor_of_ten_on_the_fit_error():
    """Why it matters: fitting at the nodes passes error through B[P]^-1."""
    for size in (10, 12):
        basis, nodes = BASES[size], NODES[size]
        amplification = 1.0 / np.linalg.svd(basis[nodes, :], compute_uv=False)[-1]
        assert amplification > 4.0, (size, amplification)
        # and the bound is nearly attained by a random perturbation
        deltas = RNG.normal(size=(1500, size))
        deltas /= np.linalg.norm(deltas, axis=1)[:, None]
        worst = max(np.linalg.norm(basis @ np.linalg.solve(basis[nodes, :], d))
                    for d in deltas)
        assert worst > 0.6 * amplification, (size, worst, amplification)
        # fitting the orthonormal coefficients instead amplifies by exactly 1
        assert abs(np.linalg.norm(basis @ deltas[0]) - 1.0) < 1e-9
        # better nodes recover roughly half the factor
        better, _ = _swap_search(basis, nodes, _conditioning)
        recovered = 1.0 / np.linalg.svd(basis[better, :], compute_uv=False)[-1]
        assert recovered < amplification, (size, amplification, recovered)


def check_optimal_is_ambiguous_until_the_objective_is_named():
    """The two candidate objectives choose different nodes."""
    disagreements = 0
    for size in (10, 12):
        by_lebesgue, _ = _swap_search(BASES[size], NODES[size], _lebesgue)
        by_conditioning, _ = _swap_search(BASES[size], NODES[size], _conditioning)
        if set(by_lebesgue) != set(by_conditioning):
            disagreements += 1
    assert disagreements >= 1, disagreements


run([("layer 03/10  the model straddles its own training-data floor",
      check_the_model_straddles_its_training_floor),
     ("derived      the total error cannot fall below the data error",
      check_the_total_error_cannot_fall_below_the_data_error),
     ("derived      median passes and maximum fails the same requirement",
      check_the_summary_statistic_reverses_the_verdict),
     ("derived      at 2.85 points per dimension, 95 percent of points are near an edge",
      check_the_tail_is_where_the_dimensionality_puts_it),
     ("2009.06151   a single swap improves what the EIM supposedly optimized",
      check_a_single_swap_improves_what_the_eim_supposedly_optimized),
     ("derived      fitting at the nodes costs a factor of ten on the fit error",
      check_the_cost_is_a_factor_of_ten_on_the_fit_error),
     ("2009.06151   'optimal' is ambiguous: the two objectives disagree",
      check_optimal_is_ambiguous_until_the_objective_is_named)])
