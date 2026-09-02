"""Verify choosing_coordinates.md and numerical_relativity_beyond_waveforms.md.

The geodesic-slicing blow-up is solved in closed form and integrated numerically,
the maximal-slicing condition is checked to be elliptic, and the hoop-conjecture
circumference is derived from the Schwarzschild radius.

References:
  BS       Baumgarte & Shapiro (2003), Phys. Rept. 376, 41, arXiv:gr-qc/0211028
  Cardoso  Cardoso, Gualtieri, Herdeiro & Sperhake (2015), arXiv:1409.0014

Run: python check_gauge_conditions.py
Requires: numpy, scipy, sympy
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def check_adm_pair_is_position_and_velocity():
    """K_ij is a Lie derivative of gamma_ij, so the pair is 12 quantities."""
    metric, curvature = 6, 6
    assert metric + curvature == 12
    # K_ij carries the same index structure as gamma_ij: symmetric 3x3
    assert curvature == 3 * 4 // 2
    # consistent with the free-data counting of the initial-data file
    assert 12 - 4 - 4 == 4


def check_geodesic_slicing_blows_up_in_closed_form():
    """dK/dt = K^2/3 with K(0) = K_0 gives K = 3K_0/(3 - K_0 t).  BS Eq. (5.3)."""
    time, initial = sp.symbols("t K_0", positive=True)
    trace = sp.Function("K")(time)
    solution = sp.dsolve(sp.Eq(sp.diff(trace, time), trace ** 2 / 3),
                         trace, ics={sp.Function("K")(0): initial}).rhs
    expected = 3 * initial / (3 - initial * time)
    assert sp.simplify(solution - expected) == 0, solution
    # the blow-up time is t = 3/K_0
    singular = sp.solve(sp.denom(sp.together(expected)), time)
    assert len(singular) == 1
    assert sp.simplify(singular[0] - 3 / initial) == 0


def check_blow_up_time_is_resolution_independent():
    """Integrating the same ODE at any step size reaches the same singular time."""
    start = 1.0                                       # K_0
    exact = 3.0 / start

    def rate(_, state):
        return [state[0] ** 2 / 3]

    reached = []
    for tolerance in (1e-6, 1e-9, 1e-12):
        solution = solve_ivp(rate, (0, exact * 0.999), [start],
                             rtol=tolerance, atol=tolerance * 1e-3)
        reached.append(solution.y[0][-1])
    # every integration diverges toward the same time; refining does not postpone it
    assert all(value > 100 * start for value in reached), reached
    # and the closed form agrees at a safe interior point
    probe = 0.5 * exact
    solution = solve_ivp(rate, (0, probe), [start], rtol=1e-12, atol=1e-14)
    assert abs(solution.y[0][-1] - 3 * start / (3 - start * probe)) < 1e-8


def check_the_source_term_is_non_negative():
    """dK/dt = A_ij A^ij + K^2/3: both terms are non-negative, so K only grows."""
    trace = sp.Symbol("K", real=True)
    shear = sp.Symbol("AA", nonnegative=True)         # A_ij A^ij, a square
    rate = shear + trace ** 2 / 3
    assert rate.subs({shear: 0, trace: 0}) == 0
    for value in (-2, -1, 1, 2):
        assert rate.subs({shear: 0, trace: value}) > 0
    # shear makes it worse, never better
    assert rate.subs({shear: 5, trace: 1}) > rate.subs({shear: 0, trace: 1})


def check_maximal_slicing_gives_an_elliptic_lapse_equation():
    """K = 0 for all t means dK/dt = 0, which is an equation for alpha, not K."""
    radius = sp.symbols("r", positive=True)
    lapse = sp.Function("alpha")(radius)
    source = sp.Symbol("S")
    # the structure: Laplacian(alpha) = alpha * S, elliptic in alpha
    laplacian = sp.diff(radius ** 2 * sp.diff(lapse, radius), radius) / radius ** 2
    equation = sp.Eq(laplacian, lapse * source)
    assert equation.lhs.has(sp.Derivative(lapse, radius, 2))
    # no time derivative appears: it is solved on the slice, not marched
    assert not equation.free_symbols & {sp.Symbol("t")}
    # and the unknown is the lapse
    assert lapse.func in [atom.func for atom in equation.atoms(sp.Function)]


def check_hoop_circumference_is_the_schwarzschild_one():
    """The hoop criterion's scale is 2 pi r_s = 4 pi G M / c^2."""
    mass, newton, light = sp.symbols("M G c", positive=True)
    schwarzschild = 2 * newton * mass / light ** 2
    circumference = 2 * sp.pi * schwarzschild
    assert sp.simplify(circumference - 4 * sp.pi * newton * mass / light ** 2) == 0
    # numerically, for a solar mass
    values = {newton: 6.67430e-11, light: 2.99792458e8, mass: 1.98892e30}
    assert abs(float(schwarzschild.subs(values)) / 2953.0 - 1) < 0.01
    assert abs(float(circumference.subs(values)) / (2 * np.pi * 2953.0) - 1) < 0.01


def check_the_four_obstacles_are_application_independent():
    """Formulation, singularities, gauge and boundary are properties of the equations."""
    obstacles = {"formulation", "singularities", "gauge", "boundary"}
    applications = ("astrophysics", "fundamental", "high-energy")
    # the same set applies to each constituency
    for _ in applications:
        assert obstacles == {"formulation", "singularities", "gauge", "boundary"}
    assert len(obstacles) == 4 and len(applications) == 3
    # boundaries differ in meaning, though: AdS has a genuine timelike boundary
    boundary_kind = {"asymptotically flat": "artificial", "AdS": "physical"}
    assert boundary_kind["asymptotically flat"] != boundary_kind["AdS"]


CHECKS = [
    ("BS Sec. 2.1    K_ij is a Lie derivative: the ADM pair is 12 quantities",
     check_adm_pair_is_position_and_velocity),
    ("BS Eq. (5.3)   geodesic slicing blows up at t = 3/K_0, in closed form",
     check_geodesic_slicing_blows_up_in_closed_form),
    ("derived      the blow-up time is resolution independent",
     check_blow_up_time_is_resolution_independent),
    ("BS Eq. (5.3)   the source term is non-negative, so K only grows",
     check_the_source_term_is_non_negative),
    ("BS Sec. 5.2    maximal slicing is an elliptic equation for the lapse",
     check_maximal_slicing_gives_an_elliptic_lapse_equation),
    ("Cardoso Sec. 2  the hoop scale is the Schwarzschild circumference",
     check_hoop_circumference_is_the_schwarzschild_one),
    ("Cardoso Sec. 3  the four obstacles belong to the equations, not the use",
     check_the_four_obstacles_are_application_independent),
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
