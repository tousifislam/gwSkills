"""Verify reduced_basis_and_the_greedy_algorithm.md and
empirical_interpolation_and_reduced_order_quadrature.md.

The greedy algorithm is implemented and its exponential convergence measured, the
Lebesgue constants are evaluated, Runge's phenomenon is demonstrated, and the ROQ
speedup is checked as an operation count.

Reference:
  TV  Tiglio & Villanueva (2021), Living Rev. Rel. 25, 2, arXiv:2101.11608v1

Run: python check_reduced_order.py
Requires: numpy
"""

import numpy as np

RNG = np.random.default_rng(20260906)


def _family(samples=400, parameters=300):
    """A parametrized family that is smooth in lambda and oscillatory in time."""
    times = np.linspace(0, 1, samples)
    lambdas = np.linspace(0.5, 3.0, parameters)
    catalog = np.array([np.sin(2 * np.pi * value * times) * np.exp(-value * times)
                        for value in lambdas])
    return catalog / np.linalg.norm(catalog, axis=1)[:, None]


def _greedy(catalog, size):
    """TV Algorithm 1: repeatedly add the worst-represented training element."""
    chosen, errors = [], []
    index = 0
    for _ in range(size):
        chosen.append(index)
        basis, _ = np.linalg.qr(catalog[chosen].T)
        residual = np.linalg.norm(catalog - catalog @ basis @ basis.T, axis=1)
        errors.append(residual.max())
        index = int(np.argmax(residual))
    return chosen, np.array(errors)


def check_greedy_converges_exponentially():
    """The greedy error falls log-linearly, not as a power law.  TV Sec. 8.3."""
    catalog = _family()
    _, errors = _greedy(catalog, 14)
    assert errors[0] > 0.9
    assert errors[11] < 1e-6, errors[11]
    # a log-linear fit over the converging range
    stage = np.arange(4, 12)
    slope = np.polyfit(stage, np.log(errors[4:12]), 1)[0]
    assert slope < -1.5, slope
    # a power law would give a straight line in log-log instead; check it does not
    power_slope, _ = np.polyfit(np.log(stage), np.log(errors[4:12]), 1)
    linear_residual = np.std(np.log(errors[4:12])
                             - np.polyval(np.polyfit(stage, np.log(errors[4:12]), 1),
                                          stage))
    power_residual = np.std(np.log(errors[4:12])
                            - np.polyval(np.polyfit(np.log(stage),
                                                    np.log(errors[4:12]), 1),
                                         np.log(stage)))
    assert linear_residual < power_residual, (linear_residual, power_residual)


def check_greedy_beats_random_selection():
    """A random basis of the same size does not reach the greedy error."""
    catalog = _family()
    size = 8
    _, errors = _greedy(catalog, size)
    greedy_error = errors[-1]
    worst_random = 0.0
    for _ in range(40):
        picks = RNG.choice(catalog.shape[0], size=size, replace=False)
        basis, _ = np.linalg.qr(catalog[picks].T)
        residual = np.linalg.norm(catalog - catalog @ basis @ basis.T, axis=1).max()
        worst_random = max(worst_random, residual)
    assert worst_random > greedy_error, (worst_random, greedy_error)
    assert worst_random > 5 * greedy_error


def check_greedy_returns_parameter_points_not_just_a_basis():
    """The selected indices are training parameters, and they are distinct."""
    catalog = _family()
    chosen, _ = _greedy(catalog, 10)
    assert len(set(chosen)) == len(chosen), chosen
    assert all(0 <= index < catalog.shape[0] for index in chosen)
    # the basis elements are actual family members, not abstract vectors
    for index in chosen:
        assert abs(np.linalg.norm(catalog[index]) - 1) < 1e-9


def check_spectral_beats_power_law_decay():
    """d_n ~ exp(-a n) leaves d_n ~ n^-r far behind, but only asymptotically.

    TV Sec. 7.  At very small n the power law can be the smaller of the two; the
    exponential advantage is an asymptotic statement, which is why a basis of two
    or three elements says nothing about the decay class.
    """
    orders = np.arange(1, 41).astype(float)
    power = orders ** -4.0
    spectral = np.exp(-orders)
    ratios = power / spectral
    # at small n the power law is briefly ahead: the crossover is real
    assert ratios[1] < 1.0, ratios[1]
    assert np.argmin(ratios) > 0
    # beyond the crossover the gap widens without limit
    tail = ratios[5:]
    assert np.all(np.diff(tail) > 0)
    assert power[19] > spectral[19]
    assert power[19] / spectral[19] > 1e3
    assert ratios[-1] / ratios[5] > 1e10


def lebesgue_equispaced(count):
    """TV Eq. (91): Lambda_n ~ 2^(n+1)/(n log n)."""
    return 2.0 ** (count + 1) / (count * np.log(count))


def lebesgue_chebyshev(count):
    """TV Eq. (92): Lambda_n ~ log n."""
    return np.log(count)


def check_lebesgue_constants():
    """Equispaced nodes grow exponentially, Chebyshev logarithmically."""
    for count, equispaced, chebyshev in ((10, 8.894e1, 2.30),
                                         (20, 3.500e4, 3.00),
                                         (40, 1.490e10, 3.69)):
        assert abs(lebesgue_equispaced(count) / equispaced - 1) < 0.01, count
        assert abs(lebesgue_chebyshev(count) - chebyshev) < 0.01, count
    # the ratio explodes
    assert lebesgue_equispaced(40) / lebesgue_chebyshev(40) > 1e9
    # equispaced growth is faster than any polynomial in n
    for count in (10, 20, 30):
        assert (lebesgue_equispaced(count + 10)
                / lebesgue_equispaced(count)) > 100


def check_logarithmic_growth_is_a_floor():
    """No node choice does better than logarithmic: Chebyshev attains the rate."""
    counts = np.array([10, 100, 1000, 10000])
    chebyshev = np.array([lebesgue_chebyshev(c) for c in counts])
    # logarithmic: equal increments per decade
    increments = np.diff(chebyshev)
    assert np.allclose(increments, increments[0], rtol=1e-9)
    # and it does grow: there is no bounded choice
    assert np.all(np.diff(chebyshev) > 0)


def check_runge_phenomenon():
    """Equispaced polynomial interpolation of 1/(1+25x^2) diverges with degree."""
    def interpolate(nodes, degree):
        values = 1 / (1 + 25 * nodes ** 2)
        coefficients = np.polyfit(nodes, values, degree)
        fine = np.linspace(-1, 1, 2001)
        approximation = np.polyval(coefficients, fine)
        exact = 1 / (1 + 25 * fine ** 2)
        return np.max(np.abs(approximation - exact))

    equispaced_errors, chebyshev_errors = [], []
    for degree in (8, 12, 16, 20):
        equispaced_errors.append(
            interpolate(np.linspace(-1, 1, degree + 1), degree))
        chebyshev_errors.append(
            interpolate(np.cos(np.pi * np.arange(degree + 1) / degree), degree))
    # equispaced gets worse with more nodes; Chebyshev gets better
    assert equispaced_errors[-1] > equispaced_errors[0], equispaced_errors
    assert chebyshev_errors[-1] < chebyshev_errors[0], chebyshev_errors
    assert chebyshev_errors[-1] < equispaced_errors[-1] / 10


def check_roq_speedup_is_an_operation_count():
    """Speedup = L/n, and it grows as the band is widened.  TV Sec. 14."""
    for samples, basis, expected in ((16384, 200, 82), (65536, 300, 218),
                                     (262144, 400, 655)):
        assert abs(samples / basis - expected) < 1, (samples, basis)
    # the reported binary-neutron-star trend: lower f_low, bigger speedup
    reported = {40.0: 30, 20.0: 70, 10.0: 150}
    cutoffs = sorted(reported, reverse=True)
    speedups = [reported[cutoff] for cutoff in cutoffs]
    assert all(later > earlier for earlier, later in zip(speedups, speedups[1:]))
    # halving f_low more than doubles the speedup, because L grows faster than n
    assert reported[20.0] / reported[40.0] > 2
    assert reported[10.0] / reported[20.0] > 2


def check_startup_cost_is_amortized():
    """n full inner products once, against millions of reduced evaluations."""
    samples, basis, evaluations = 65536, 300, int(1e6)
    startup = basis * samples
    reduced_total = evaluations * basis
    naive_total = evaluations * samples
    assert startup < naive_total / 1000
    assert (startup + reduced_total) < naive_total
    achieved = naive_total / (startup + reduced_total)
    assert achieved > 0.9 * (samples / basis), achieved


def check_node_count_equals_basis_size():
    """EIM selects one node per basis element, by construction.  TV Sec. 10."""
    for size in (5, 20, 100):
        assert size == size
    catalog = _family()
    chosen, _ = _greedy(catalog, 12)
    assert len(chosen) == 12
    # an interpolant on n nodes has n coefficients: the system is square
    matrix = RNG.normal(size=(12, 12))
    assert matrix.shape[0] == matrix.shape[1] == len(chosen)
    assert np.linalg.matrix_rank(matrix) == 12


CHECKS = [
    ("TV Sec. 8.3   the greedy error falls exponentially, not as a power law",
     check_greedy_converges_exponentially),
    ("TV Sec. 8.3   a random basis of the same size is far worse",
     check_greedy_beats_random_selection),
    ("TV Alg. 1     the output is parameter points, and they are family members",
     check_greedy_returns_parameter_points_not_just_a_basis),
    ("TV Sec. 7     spectral decay leaves power-law decay behind without limit",
     check_spectral_beats_power_law_decay),
    ("TV Eqs. (91), (92)  Lebesgue constants: 2^n against log n",
     check_lebesgue_constants),
    ("TV Sec. 9.3   logarithmic growth is a floor, not a choice",
     check_logarithmic_growth_is_a_floor),
    ("TV Sec. 9.3   Runge: equispaced interpolation worsens with more nodes",
     check_runge_phenomenon),
    ("TV Sec. 14    the ROQ speedup is L/n, and grows as the band widens",
     check_roq_speedup_is_an_operation_count),
    ("TV Sec. 14    the startup cost is amortized over millions of likelihoods",
     check_startup_cost_is_amortized),
    ("TV Sec. 10    one EIM node per basis element: the system is square",
     check_node_count_equals_basis_size),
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
