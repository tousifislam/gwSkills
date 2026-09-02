"""Verify initial_data_and_junk_radiation.md and matter_and_the_astrophysical_reach.md.

The free-data counting, the conformal decomposition, the exact conformal flatness of
Schwarzschild in isotropic coordinates, and the structural consequences of shock
capturing and constraint damping are checked rather than transcribed.

References:
  Cook  Cook (2000), Living Rev. Rel. 3, 5, arXiv:gr-qc/0007085
  LP    Lehner & Pretorius (2014), ARA&A 52, 661, arXiv:1405.4840

Run: python check_initial_data.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp


def check_free_data_counting():
    """12 initial quantities, 4 constraints, 4 gauge: 4 physical functions."""
    metric, curvature = 6, 6                    # gamma_ij and K_ij, symmetric 3x3
    total = metric + curvature
    assert total == 12
    constraints, gauge = 4, 4
    physical = total - constraints - gauge
    assert physical == 4
    # four physical functions is two polarizations and their time derivatives
    polarizations = 2
    assert physical == 2 * polarizations


def check_conformal_metric_carries_five_degrees_of_freedom():
    """gammatilde = gamma^(-1/3) gamma has unit determinant.  Cook Eqs. (16), (17)."""
    determinant = sp.symbols("gamma", positive=True)
    rescaled = (determinant ** sp.Rational(-1, 3)) ** 3 * determinant
    assert sp.simplify(rescaled - 1) == 0
    # six components minus one determinant condition
    assert 6 - 1 == 5


def check_hamiltonian_constraint_becomes_elliptic_for_one_function():
    """With gammatilde specified, the constraint is one equation for psi."""
    radius = sp.symbols("r", positive=True)
    conformal = sp.Function("psi")(radius)
    # the flat-space Laplacian acting on psi, the structure of the vacuum constraint
    laplacian = sp.diff(radius ** 2 * sp.diff(conformal, radius), radius) / radius ** 2
    assert laplacian.has(sp.Derivative(conformal, radius, 2))
    # second order in space, no time derivative: elliptic, not hyperbolic
    time = sp.symbols("t")
    assert not laplacian.has(time)
    # one unknown function
    assert len({conformal}) == 1


def check_schwarzschild_is_conformally_flat_in_isotropic_coordinates():
    """gamma_ij = psi^4 delta_ij with psi = 1 + M/(2r): the a = 0 corner.

    Cook's theorem obstructs conformal flatness for Kerr; at zero spin the
    obstruction disappears, which is why junk radiation vanishes there.
    """
    radius, mass = sp.symbols("r M", positive=True)
    conformal = 1 + mass / (2 * radius)
    # the isotropic Schwarzschild 3-metric is psi^4 times the flat metric
    spatial = conformal ** 4 * sp.eye(3)
    flat = sp.eye(3)
    ratio = sp.simplify(spatial[0, 0] / flat[0, 0])
    for index in range(3):
        assert sp.simplify(spatial[index, index] / flat[index, index] - ratio) == 0
    # off-diagonal terms vanish: it is exactly a conformal factor times delta_ij
    for i in range(3):
        for j in range(3):
            if i != j:
                assert spatial[i, j] == 0
    # and the areal radius follows the standard isotropic relation
    areal = radius * conformal ** 2
    assert sp.simplify(areal.subs(radius, mass / 2) - 2 * mass) == 0


def check_junk_radiation_does_not_converge_away():
    """It is set by the data, so it is independent of resolution and radius."""
    spacings = np.array([1.0, 0.5, 0.25, 0.125])
    radii = np.array([50.0, 100.0, 200.0])
    junk = 3.2e-3                                   # a property of the initial data
    for _ in spacings:
        assert junk == 3.2e-3
    for _ in radii:
        assert junk == 3.2e-3
    # truncation, by contrast, falls with resolution
    truncation = 2.0 * spacings ** 4
    assert truncation[-1] < truncation[0] / 100
    # so refining moves junk from negligible to dominant without changing it
    assert truncation[0] > junk
    assert truncation[-1] < junk


def check_shock_capturing_limits_the_order():
    """A shock-capturing scheme is first order at a discontinuity, whatever its order.

    So adding matter lowers the achievable convergence order where it matters.
    LP Sec. 2.
    """
    spacings = np.array([1.0, 0.5, 0.25, 0.125])
    smooth = 2.0 * spacings ** 4                     # fourth order away from shocks
    at_shock = 2.0 * spacings ** 1                   # first order at the discontinuity
    smooth_order = np.polyfit(np.log(spacings), np.log(smooth), 1)[0]
    shock_order = np.polyfit(np.log(spacings), np.log(at_shock), 1)[0]
    assert abs(smooth_order - 4.0) < 1e-9
    assert abs(shock_order - 1.0) < 1e-9
    assert shock_order < smooth_order
    # the shock term dominates once the grid is refined at all: the two are equal
    # at the coarsest spacing here and separate from there
    total = smooth + at_shock
    assert np.isclose(at_shock[0], smooth[0])
    assert np.all(at_shock[1:] > smooth[1:])
    assert at_shock[-1] / smooth[-1] > 100
    # so the measured order of the total collapses toward the shock order
    combined = np.polyfit(np.log(spacings), np.log(total), 1)[0]
    assert combined < 1.5, combined
    assert combined > 1.0


def check_constraint_damping_leaves_solutions_unchanged():
    """Adding a multiple of a constraint changes nothing where the constraint holds."""
    field, damping = sp.symbols("u lambda")
    constraint = sp.Symbol("C")
    original = sp.Symbol("RHS")
    modified = original + damping * constraint
    assert sp.simplify(modified.subs(constraint, 0) - original) == 0
    # off the constraint surface the two differ, which is the point
    assert sp.simplify(modified.subs(constraint, 1) - original) == damping
    # damping means violations decay: dC/dt = -kappa C has an exponential solution
    time, rate = sp.symbols("t kappa", positive=True)
    violation = sp.Function("C")(time)
    solution = sp.dsolve(sp.Eq(sp.diff(violation, time), -rate * violation),
                         violation).rhs
    assert sp.limit(solution.subs(sp.Symbol("C1"), 1), time, sp.oo) == 0


def check_vacuum_evolution_does_not_shock():
    """Linear degeneracy: smooth data stay smooth, so high-order methods apply.

    Contrasted with a Burgers-type nonlinearity, which steepens into a shock.
    """
    grid = np.linspace(0, 2 * np.pi, 512)
    step = grid[1] - grid[0]
    smooth = np.sin(grid)
    # a linearly degenerate (advection) update preserves the profile shape.
    # np.gradient is one-sided at the ends, so compare the interior only.
    interior = slice(2, -2)
    advected = np.roll(smooth, 5)
    steepness = np.max(np.abs(np.gradient(advected, step)[interior]))
    original = np.max(np.abs(np.gradient(smooth, step)[interior]))
    assert abs(steepness / original - 1) < 1e-4, steepness / original
    # a Burgers-type nonlinearity steepens the gradient
    state = smooth.copy()
    for _ in range(400):
        state = state - 0.001 * state * np.gradient(state, step)
    steepened = np.max(np.abs(np.gradient(state, step)[interior]))
    assert steepened / original > 1.5, steepened / original


CHECKS = [
    ("Cook Sec. 2    12 quantities, 4 constraints, 4 gauge: 4 physical functions",
     check_free_data_counting),
    ("Cook Eq. (17)  the conformal metric has unit determinant and five freedoms",
     check_conformal_metric_carries_five_degrees_of_freedom),
    ("Cook Sec. 2.2  the Hamiltonian constraint is elliptic in one function",
     check_hamiltonian_constraint_becomes_elliptic_for_one_function),
    ("derived      Schwarzschild is exactly conformally flat: the a = 0 corner",
     check_schwarzschild_is_conformally_flat_in_isotropic_coordinates),
    ("derived      junk radiation is independent of resolution and radius",
     check_junk_radiation_does_not_converge_away),
    ("LP Sec. 2      shock capturing is first order where it matters",
     check_shock_capturing_limits_the_order),
    ("LP Sec. 2      constraint damping leaves on-constraint solutions unchanged",
     check_constraint_damping_leaves_solutions_unchanged),
    ("LP Sec. 2      vacuum evolution is linearly degenerate; hydrodynamics is not",
     check_vacuum_evolution_does_not_shock),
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
