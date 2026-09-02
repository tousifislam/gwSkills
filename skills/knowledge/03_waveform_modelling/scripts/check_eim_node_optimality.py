"""Verify the correction in empirical_interpolation_and_reduced_order_quadrature.md.

Tiglio & Villanueva (arXiv:2009.06151) prove that the EIM greedy chooses nodes to
keep the Vandermonde-type matrix as invertible as possible, and that this is not the
same as optimizing conditioning or the Lebesgue constant.  The proof is constructive
in the paper; here the consequence is measured directly.

The demonstration is a local swap search started AT the EIM nodes.  If the EIM
optimized either quantity, no single-node swap could improve it.  Swaps do improve
both, at every basis size tried, so the EIM nodes are not even a local optimum.

Reference:
  TV21  Tiglio & Villanueva (2021), Class. Quantum Grav. 38, 145014,
        arXiv:2009.06151v2

Run: python check_eim_node_optimality.py
Requires: numpy
"""

import numpy as np


def family(samples=200, side=24):
    """A two-parameter family, oscillatory in time and smooth in both parameters."""
    times = np.linspace(0.0, 1.0, samples)
    frequencies = np.linspace(0.5, 3.0, side)
    decays = np.linspace(0.5, 3.0, side)
    catalog = []
    for frequency in frequencies:
        for decay in decays:
            catalog.append(np.sin(2 * np.pi * frequency * times)
                           * np.exp(-decay * times))
    catalog = np.array(catalog)
    return catalog / np.linalg.norm(catalog, axis=1)[:, None]


def greedy_basis(catalog, size):
    """TV Algorithm 1, returning an orthonormal basis with shape (samples, size)."""
    chosen = [0]
    for _ in range(size - 1):
        basis, _ = np.linalg.qr(catalog[chosen].T)
        residual = np.linalg.norm(catalog - catalog @ basis @ basis.T, axis=1)
        chosen.append(int(np.argmax(residual)))
    basis, _ = np.linalg.qr(catalog[chosen].T)
    return basis


def eim_nodes(basis):
    """The EIM greedy of TV Sec. 10: each step adds the argmax of the residual of
    the next basis element interpolated on the nodes chosen so far."""
    nodes = [int(np.argmax(np.abs(basis[:, 0])))]
    for order in range(1, basis.shape[1]):
        target = basis[:, order]
        matrix = basis[np.ix_(nodes, range(order))]
        coefficients = np.linalg.solve(matrix, target[nodes])
        residual = target - basis[:, :order] @ coefficients
        nodes.append(int(np.argmax(np.abs(residual))))
    return nodes


def lebesgue_constant(basis, nodes):
    """The induced infinity norm of B B[nodes]^-1, i.e. max over t of the Lebesgue
    function.  This is the amplification factor of TV21 Sec. 2."""
    operator = basis @ np.linalg.inv(basis[nodes, :])
    return float(np.abs(operator).sum(axis=1).max())


def condition_number(basis, nodes):
    """The conditioning of the Vandermonde-type matrix the EIM inverts."""
    return float(np.linalg.cond(basis[nodes, :]))


def swap_search(basis, nodes, score, rounds=6):
    """A local search: accept any single-node replacement that lowers the score."""
    nodes = list(nodes)
    best = score(basis, nodes)
    samples = basis.shape[0]
    for _ in range(rounds):
        improved = False
        for slot in range(len(nodes)):
            for candidate in range(samples):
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


SIZES = (10, 12, 14, 16)
CATALOG = family()
BASES = {size: greedy_basis(CATALOG, size) for size in SIZES}
NODES = {size: eim_nodes(BASES[size]) for size in SIZES}


def check_the_eim_produces_a_square_invertible_system():
    """The premise TV21 grants: the EIM does make the matrix invertible."""
    for size in SIZES:
        matrix = BASES[size][NODES[size], :]
        assert matrix.shape == (size, size), matrix.shape
        assert abs(np.linalg.det(matrix)) > 1e-12, size
        assert len(set(NODES[size])) == size


def check_the_eim_nodes_do_not_minimize_the_lebesgue_constant():
    """A single-node swap lowers it, so the EIM nodes are not a local optimum."""
    for size in SIZES:
        start = lebesgue_constant(BASES[size], NODES[size])
        _, best = swap_search(BASES[size], NODES[size], lebesgue_constant)
        assert best < start, (size, start, best)
        assert start / best > 1.6, (size, start / best)


def check_the_eim_nodes_do_not_minimize_the_conditioning():
    """The same, for the conditioning of the Vandermonde-type matrix."""
    for size in SIZES:
        start = condition_number(BASES[size], NODES[size])
        _, best = swap_search(BASES[size], NODES[size], condition_number)
        assert best < start, (size, start, best)
        assert start / best > 2.2, (size, start / best)


def check_the_two_objectives_are_not_the_same_objective():
    """TV21's 'subtle relationship': the nodes minimizing one are not in general the
    nodes minimizing the other, so 'optimal nodes' is ambiguous until named."""
    disagreements = 0
    for size in SIZES:
        by_lebesgue, _ = swap_search(BASES[size], NODES[size], lebesgue_constant)
        by_conditioning, _ = swap_search(BASES[size], NODES[size], condition_number)
        if set(by_lebesgue) != set(by_conditioning):
            disagreements += 1
    assert disagreements >= len(SIZES) - 1, disagreements


def check_the_gap_is_not_an_artifact_of_a_bad_basis():
    """The basis is converged where the comparison is made: the greedy error at
    these sizes is small, so the amplification, not the basis, is what is measured."""
    for size in SIZES:
        basis = BASES[size]
        residual = np.linalg.norm(CATALOG - CATALOG @ basis @ basis.T, axis=1).max()
        assert residual < 1e-2, (size, residual)


def report():
    print(f"  {'n':>3} {'EIM Lambda':>11} {'swapped':>9} {'ratio':>7} "
          f"| {'EIM cond':>9} {'swapped':>9} {'ratio':>7}")
    for size in SIZES:
        basis, nodes = BASES[size], NODES[size]
        lam, cond = lebesgue_constant(basis, nodes), condition_number(basis, nodes)
        _, lam_best = swap_search(basis, nodes, lebesgue_constant)
        _, cond_best = swap_search(basis, nodes, condition_number)
        print(f"  {size:3d} {lam:11.3f} {lam_best:9.3f} {lam/lam_best:7.2f} "
              f"| {cond:9.3f} {cond_best:9.3f} {cond/cond_best:7.2f}")
    print()


def check_fitting_at_the_nodes_amplifies_the_fit_error():
    """Why the conditioning is not cosmetic.

    A surrogate reaches a new parameter by fitting across parameter space.  If the
    fit targets the orthonormal coefficients c, an error dc reaches the waveform
    unamplified, because B has orthonormal columns.  If it targets the node values
    h[P] instead, the error passes through B[P]^-1 and is amplified by up to
    1 / sigma_min(B[P]).  That is the same matrix TV21 shows the EIM does not
    optimize.
    """
    rng = np.random.default_rng(7)
    for size in SIZES:
        basis, nodes = BASES[size], NODES[size]
        smallest = np.linalg.svd(basis[nodes, :], compute_uv=False)[-1]
        bound = 1.0 / smallest
        assert bound > 4.0, (size, bound)
        # the bound is nearly attained, so it is not a pessimistic estimate
        perturbations = rng.normal(size=(2000, size))
        perturbations /= np.linalg.norm(perturbations, axis=1)[:, None]
        worst = max(np.linalg.norm(basis @ np.linalg.solve(basis[nodes, :], delta))
                    for delta in perturbations)
        assert worst <= bound * (1 + 1e-9), (size, worst, bound)
        assert worst > 0.6 * bound, (size, worst, bound)
        # fitting the coefficients instead is an isometry: no amplification at all
        coefficient_error = np.linalg.norm(basis @ perturbations[0])
        assert abs(coefficient_error - 1.0) < 1e-9, coefficient_error


def check_better_conditioned_nodes_reduce_that_amplification():
    """The factor recovered by swapping is a factor off the fit-error budget."""
    for size in SIZES:
        basis, nodes = BASES[size], NODES[size]
        better, _ = swap_search(basis, nodes, condition_number)
        before = 1.0 / np.linalg.svd(basis[nodes, :], compute_uv=False)[-1]
        after = 1.0 / np.linalg.svd(basis[better, :], compute_uv=False)[-1]
        assert after < before, (size, before, after)
        assert before / after > 1.25, (size, before / after)


def check_the_frobenius_objective_brackets_the_amplification():
    """What a production code actually minimizes.

    EigROQ (Morras, Nuno Siles & Garcia-Bellido, arXiv:2307.16610) improves the EIM
    nodes by a local walk that minimizes ||A^-1||_F, with A the Vandermonde-type
    matrix.  Since ||A^-1||_F^2 = sum_i sigma_i^-2, that objective is a smooth
    surrogate for the amplification 1/sigma_min: it brackets it between 1 and
    sqrt(n).  This is the same search performed here, arrived at independently.
    """
    for size in SIZES:
        matrix = BASES[size][NODES[size], :]
        singular = np.linalg.svd(matrix, compute_uv=False)
        frobenius_of_inverse = np.sqrt((singular ** -2.0).sum())
        assert abs(frobenius_of_inverse
                   - np.linalg.norm(np.linalg.inv(matrix))) < 1e-8
        amplification = 1.0 / singular[-1]
        assert frobenius_of_inverse >= amplification * (1 - 1e-9)
        assert frobenius_of_inverse <= np.sqrt(size) * amplification * (1 + 1e-9)


CHECKS = [
    ("TV21 Sec. 3   the EIM does make the system square and invertible",
     check_the_eim_produces_a_square_invertible_system),
    ("TV21 Sec. 3   but the nodes do not minimize the Lebesgue constant",
     check_the_eim_nodes_do_not_minimize_the_lebesgue_constant),
    ("TV21 Sec. 3   and do not minimize the conditioning either",
     check_the_eim_nodes_do_not_minimize_the_conditioning),
    ("TV21 Sec. 4   the two objectives select different nodes",
     check_the_two_objectives_are_not_the_same_objective),
    ("control       the basis is converged, so amplification is what is measured",
     check_the_gap_is_not_an_artifact_of_a_bad_basis),
    ("consequence   fitting at the nodes amplifies fit error by 1/sigma_min",
     check_fitting_at_the_nodes_amplifies_the_fit_error),
    ("consequence   better-conditioned nodes cut that amplification",
     check_better_conditioned_nodes_reduce_that_amplification),
    ("2307.16610    EigROQ's ||A^-1||_F objective brackets 1/sigma_min",
     check_the_frobenius_objective_brackets_the_amplification),
]


def main():
    report()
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
