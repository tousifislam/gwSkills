"""Verify tidally_perturbed_black_holes.md and exact_black_holes_in_matter.md.

The bound on the tidal parameter, the identification of CG's exponent with twice
the Newtonian potential, and the cancellation of the redshift in Omega/lambda are
derived here rather than transcribed.

Equation numbers refer to:
  CG  Cardoso, Biswas & Sarkar (2025), arXiv:2511.14841

Run: python check_strong_field_environments.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

RADIUS, SCALE = sp.symbols("r a_0", positive=True)
HALO, HOLE = sp.symbols("M M_BH", positive=True)


def check_tidal_parameter_is_dimensionless():
    """eps = M^2 M_c/R^3 is dimensionless in geometric units.  CG Eq. (4.8.54)."""
    length = sp.symbols("L", positive=True)
    assert sp.simplify(length ** 2 * length / length ** 3) == 1
    # and it is eps = q (M/R)^3 with q the mass ratio
    mass, companion, distance = sp.symbols("M M_c R", positive=True)
    parameter = mass ** 2 * companion / distance ** 3
    ratio = companion / mass
    assert sp.simplify(parameter - ratio * (mass / distance) ** 3) == 0


def check_tidal_solution_is_a_polynomial():
    """H_2 ~ r^2 - 2Mr: degree l = 2, no decaying piece, zero at the horizon."""
    mass = sp.symbols("M", positive=True)
    solution = sp.expand(RADIUS ** 2 * (1 - 2 * mass / RADIUS))
    assert sp.simplify(solution - (RADIUS ** 2 - 2 * mass * RADIUS)) == 0
    assert sp.simplify(solution.subs(RADIUS, 2 * mass)) == 0        # regular at horizon
    powers = sp.Poly(solution, RADIUS).monoms()
    assert all(power[0] >= 0 for power in powers)                   # no r^(-l-1)
    assert sp.degree(solution, RADIUS) == 2                         # exactly l


def check_tidal_parameter_is_bounded():
    """eps < 1/(8 q^2), because the companion must lie outside its own horizon."""
    ratio = sp.symbols("q", positive=True)
    mass, distance = sp.symbols("M R", positive=True)
    parameter = ratio * (mass / distance) ** 3
    closest = parameter.subs(distance, 2 * ratio * mass)
    assert sp.simplify(closest - 1 / (8 * ratio ** 2)) == 0, closest
    for value, expected in [(1, 0.125), (10, 1.25e-3), (100, 1.25e-5), (1e5, 1.25e-11)]:
        assert abs(float(closest.subs(ratio, value)) / expected - 1) < 1e-9, value
    # a hierarchical companion cannot produce a measurable tide
    assert float(closest.subs(ratio, 1e5)) < 1e-10


def check_modified_kepler_crossover():
    """The r-independent tidal term takes over at r = R (M/M_c)^(1/3).  CG (4.8.57)."""
    mass, companion, distance = sp.symbols("M M_c R", positive=True)
    parameter = mass ** 2 * companion / distance ** 3
    crossover = sp.solve(sp.Eq(mass / RADIUS ** 3, parameter / mass ** 2), RADIUS)
    real = [root for root in crossover if root.is_real is not False]
    assert sp.simplify(real[0] - distance * (mass / companion) ** sp.Rational(1, 3)) == 0
    # for a comparable-mass companion that is r = R, the edge of validity
    assert sp.simplify(real[0].subs(companion, mass) - distance) == 0


def check_light_ring_shift_biases_the_mass():
    """M Omega_LR = (1+5 eps)/(3 sqrt 3), so an unmodelled tide biases M low by 5 eps."""
    parameter = sp.symbols("epsilon", positive=True)
    frequency = (1 + 5 * parameter) / (3 * sp.sqrt(3))
    assert sp.simplify(frequency.subs(parameter, 0) - 1 / (3 * sp.sqrt(3))) == 0
    # f ~ 1/M, so a fractional frequency excess reads as a fractional mass deficit
    excess = sp.simplify(frequency / (1 / (3 * sp.sqrt(3))) - 1)
    assert sp.simplify(excess - 5 * parameter) == 0
    assert sp.simplify(sp.series(1 / (1 + 5 * parameter), parameter, 0, 2).removeO()
                       - (1 - 5 * parameter)) == 0


def _lapse_exponent():
    """CG Eqs. (4.8.65), (4.8.66) for the Hernquist-type solution."""
    combination = 2 * SCALE - HALO + 4 * HOLE
    return (-sp.pi * sp.sqrt(HALO / combination)
            + 2 * sp.sqrt(HALO / combination)
            * sp.atan((RADIUS + SCALE - HALO) / sp.sqrt(HALO * combination)))


def check_exponent_is_twice_the_newtonian_potential():
    """Upsilon -> 2U with U = -M/(r+a_0), confirming f = (1-2M_BH/r) e^(2U)."""
    at_centre = _lapse_exponent().subs(RADIUS, 0)
    leading = sp.limit(sp.series(at_centre, SCALE, sp.oo, 2).removeO() * SCALE,
                       SCALE, sp.oo)
    assert sp.simplify(leading + 2 * HALO) == 0, leading      # Upsilon -> -2M/a_0
    potential = -HALO / (RADIUS + SCALE)
    assert sp.simplify(2 * potential.subs(RADIUS, 0) - (-2 * HALO / SCALE)) == 0


def check_redshift_is_the_whole_leading_effect():
    """Omega and lambda carry the same -M/a_0, so a halo mimics a heavier hole."""
    frequency = 1 - HALO / SCALE + HALO * (HALO + 18 * HOLE) / (6 * SCALE ** 2)
    damping = 1 - HALO / SCALE + HALO ** 2 / (6 * SCALE ** 2)
    first_order = sp.limit((frequency - damping) * SCALE, SCALE, sp.oo)
    assert first_order == 0, first_order          # identical at O(1/a_0)
    # and both equal 1 + U_LR with U_LR = -M/a_0
    for expansion in (frequency, damping):
        assert sp.simplify(sp.limit((expansion - 1) * SCALE, SCALE, sp.oo)
                           + HALO) == 0


def check_quality_factor_breaks_the_degeneracy():
    """Omega/lambda = 1 + 3 M M_BH/a_0^2: the redshift cancels, matter does not."""
    frequency = 1 - HALO / SCALE + HALO * (HALO + 18 * HOLE) / (6 * SCALE ** 2)
    damping = 1 - HALO / SCALE + HALO ** 2 / (6 * SCALE ** 2)
    ratio = sp.expand(sp.series(sp.simplify(frequency / damping),
                                SCALE, sp.oo, 3).removeO())
    assert sp.simplify(ratio - (1 + 3 * HALO * HOLE / SCALE ** 2)) == 0, ratio
    # in vacuum the ratio is exactly one, for any mass: the Schwarzschild accident
    assert sp.simplify(ratio.subs(HALO, 0) - 1) == 0
    # the signal is second order while the redshift is first: three sensitivities
    assert sp.limit((ratio - 1) * SCALE, SCALE, sp.oo) == 0
    assert sp.limit((ratio - 1) * SCALE ** 2, SCALE, sp.oo) == 3 * HALO * HOLE


def check_light_ring_radius_has_no_first_order_shift():
    """r_LR = 3M_BH(1 + M M_BH/a_0^2): the radius moves only at second order."""
    radius = 3 * HOLE * (1 + HALO * HOLE / SCALE ** 2)
    assert sp.limit((radius / (3 * HOLE) - 1) * SCALE, SCALE, sp.oo) == 0
    assert sp.limit((radius / (3 * HOLE) - 1) * SCALE ** 2, SCALE, sp.oo) == HALO * HOLE
    # reproduced by 3 M_BH (1 + M_BH U'), not by 3 M_BH (1 + M U')
    potential = -HALO / (RADIUS + SCALE)
    slope = sp.limit(sp.diff(potential, RADIUS).subs(RADIUS, 3 * HOLE) * SCALE ** 2,
                     SCALE, sp.oo)
    assert sp.simplify(slope - HALO) == 0                     # U' -> M/a_0^2
    assert sp.simplify(HOLE * HALO / SCALE ** 2
                       - (radius / (3 * HOLE) - 1)) == 0      # M_BH U' matches
    assert sp.simplify(HALO * HALO / SCALE ** 2
                       - (radius / (3 * HOLE) - 1)) != 0      # M U' does not


def check_einstein_cluster_closes_the_system():
    """Zero radial pressure plus m' = 4 pi r^2 rho determines f from rho alone."""
    density = sp.Function("rho")(RADIUS)
    enclosed = sp.Function("m")(RADIUS)
    lapse = sp.Function("f")(RADIUS)
    # CG Eq. (4.8.60), rearranged as a first-order ODE for f given m
    equation = sp.Eq(RADIUS * sp.diff(lapse, RADIUS) / (2 * lapse),
                     enclosed / (RADIUS - 2 * enclosed))
    solved = sp.solve(equation, sp.diff(lapse, RADIUS))[0]
    assert solved.has(lapse) and solved.has(enclosed)     # f' determined by f and m
    # tangential pressure follows algebraically, CG Eq. (4.8.61)
    tangential = enclosed * density / (2 * (RADIUS - 2 * enclosed))
    assert not sp.diff(tangential, RADIUS).has(sp.Derivative(lapse, RADIUS))
    # and the vacuum limit m -> M_BH constant gives f' = 2 M_BH f/(r(r-2M_BH))
    vacuum = solved.subs(enclosed, HOLE)
    schwarzschild = 1 - 2 * HOLE / RADIUS
    residual = (sp.diff(schwarzschild, RADIUS)
                - vacuum.subs(lapse, schwarzschild))
    assert sp.simplify(residual) == 0, residual


CHECKS = [
    ("CG Eq. (4.8.54)  eps = M^2 M_c/R^3 = q (M/R)^3, dimensionless",
     check_tidal_parameter_is_dimensionless),
    ("CG Eq. (4.8.50)  H_2 = r^2 - 2Mr: polynomial, zero Love number",
     check_tidal_solution_is_a_polynomial),
    ("derived        eps < 1/(8 q^2): negligible for hierarchical masses",
     check_tidal_parameter_is_bounded),
    ("CG Eq. (4.8.57)  the tidal term takes over at r = R (M/M_c)^(1/3)",
     check_modified_kepler_crossover),
    ("CG Eq. (4.8.58)  a tide biases the inferred remnant mass low by 5 eps",
     check_light_ring_shift_biases_the_mass),
    ("CG Eq. (4.8.67)  Upsilon -> 2U, so f = (1-2M_BH/r) e^(2U)",
     check_exponent_is_twice_the_newtonian_potential),
    ("CG Eq. (4.8.71)  Omega and lambda share the redshift, so mass is degenerate",
     check_redshift_is_the_whole_leading_effect),
    ("derived        Omega/lambda = 1 + 3 M M_BH/a_0^2 breaks the degeneracy",
     check_quality_factor_breaks_the_degeneracy),
    ("CG Eq. (4.8.68)  the light-ring radius shifts only at second order",
     check_light_ring_radius_has_no_first_order_shift),
    ("CG Eqs. (4.8.60)-(4.8.62)  the Einstein cluster closes on rho alone",
     check_einstein_cluster_closes_the_system),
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
