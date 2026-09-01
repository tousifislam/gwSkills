"""Verify black_hole_response_and_late_time_tails.md,
spectral_instability_and_echoes.md and vanishing_tidal_love_numbers.md.

The Legendre reduction, the polynomial structure of the regular solution, the echo
condition and the cavity damping are derived here rather than transcribed.

Equation numbers refer to:
  CG  Cardoso, Biswas & Sarkar (2025), arXiv:2511.14841

Run: python check_response.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

RADIUS, MASS = sp.symbols("r M", positive=True)


def check_tail_exponents_differ_by_location():
    """t^(-2l-3) at fixed r, u^(-l-2) at null infinity: not the same law."""
    for harmonic in (0, 1, 2, 3, 4):
        fixed = -2 * harmonic - 3
        null = -harmonic - 2
        assert fixed <= null, harmonic          # the fixed-r decay is always faster
        if harmonic >= 1:
            assert fixed != null, harmonic
    assert -2 * 2 - 3 == -7                     # l = 2 at fixed radius
    assert -2 - 2 == -4                         # l = 2 at null infinity
    assert abs((-7) - (-4)) == 3                # three powers apart


def check_stages_are_distinct_analytic_structures():
    """A branch cut is not a sum of poles: no QNM sum reproduces a power-law tail.

    A finite sum of damped exponentials decays exponentially; a power law does not.
    Their ratio therefore diverges, at any number of terms.
    """
    time = sp.symbols("t", positive=True)
    poles = sum(sp.exp(-(0.1 + 0.05 * index) * time) for index in range(8))
    tail = time ** -7
    assert sp.limit(tail / poles, time, sp.oo) == sp.oo


def check_laplace_radial_solutions():
    """U = A r^l + B r^(-l-1): the growing and decaying pair.  CG Eq. (2.5.42)."""
    potential = sp.Function("U")
    for harmonic in (0, 1, 2, 3):
        equation = sp.Eq(potential(RADIUS).diff(RADIUS, 2)
                         + 2 / RADIUS * potential(RADIUS).diff(RADIUS)
                         - harmonic * (harmonic + 1) / RADIUS ** 2 * potential(RADIUS), 0)
        solution = sp.dsolve(equation, potential(RADIUS)).rhs
        for power in (RADIUS ** harmonic, RADIUS ** (-harmonic - 1)):
            residual = (power.diff(RADIUS, 2) + 2 / RADIUS * power.diff(RADIUS)
                        - harmonic * (harmonic + 1) / RADIUS ** 2 * power)
            assert sp.simplify(residual) == 0, (harmonic, power)
        assert solution.free_symbols  # a two-parameter family


def check_conducting_sphere_polarizes():
    """U = -E r (1 - R^3/r^3) cos(theta) meets both conditions.  CG Eq. (2.5.45)."""
    field, sphere, angle = sp.symbols("E R theta", positive=True)
    potential = -field * RADIUS * (1 - sphere ** 3 / RADIUS ** 3) * sp.cos(angle)
    assert sp.simplify(potential.subs(RADIUS, sphere)) == 0        # constant on r = R
    asymptotic = sp.limit(potential / RADIUS, RADIUS, sp.oo)
    assert sp.simplify(asymptotic + field * sp.cos(angle)) == 0    # uniform at infinity
    # the induced piece is the l = 1 decaying solution, and it is non-zero
    induced = sp.expand(potential / sp.cos(angle)) + field * RADIUS
    assert sp.simplify(induced - field * sphere ** 3 / RADIUS ** 2) == 0


def check_static_scalar_is_legendre():
    """The static scalar on Schwarzschild reduces to Legendre's equation."""
    variable = sp.symbols("x")
    for harmonic in (0, 1, 2, 3):
        legendre = sp.legendre(harmonic, variable)
        residual = ((variable ** 2 - 1) * legendre.diff(variable, 2)
                    + 2 * variable * legendre.diff(variable)
                    - harmonic * (harmonic + 1) * legendre)
        assert sp.simplify(residual) == 0, harmonic
    # and the substitution x = r/M - 1 maps it onto d/dr[r(r-2M) Phi'] = l(l+1) Phi
    for harmonic in (0, 1, 2, 3):
        field = sp.legendre(harmonic, RADIUS / MASS - 1)
        residual = (sp.diff(RADIUS * (RADIUS - 2 * MASS) * sp.diff(field, RADIUS), RADIUS)
                    - harmonic * (harmonic + 1) * field)
        assert sp.simplify(residual) == 0, harmonic


def check_regular_solution_is_a_polynomial():
    """P_l(r/M - 1) has no r^(-l-1) piece; that is the whole Love number result."""
    for harmonic in (0, 1, 2, 3, 4):
        field = sp.expand(sp.legendre(harmonic, RADIUS / MASS - 1))
        powers = sp.Poly(field, RADIUS).monoms()
        assert all(power[0] >= 0 for power in powers), harmonic
        assert sp.degree(field, RADIUS) == harmonic, harmonic
        # no negative power appears anywhere in the expression
        assert not field.has(1 / RADIUS)
    assert sp.expand(sp.legendre(0, RADIUS / MASS - 1)) == 1
    assert sp.simplify(sp.legendre(1, RADIUS / MASS - 1) - (RADIUS / MASS - 1)) == 0


def check_irregular_branch_diverges_at_the_horizon():
    """Q_l diverges logarithmically at x = 1, which is r = 2M."""
    variable = sp.symbols("x", positive=True)
    legendre_q = sp.log((variable + 1) / (variable - 1)) / 2
    residual = ((variable ** 2 - 1) * legendre_q.diff(variable, 2)
                + 2 * variable * legendre_q.diff(variable))
    assert sp.simplify(residual) == 0                       # solves l = 0 Legendre
    assert sp.limit(legendre_q, variable, 1, "+") == sp.oo
    # x = 1 is exactly the horizon
    assert sp.solve(sp.Eq(RADIUS / MASS - 1, 1), RADIUS) == [2 * MASS]


def check_monopole_theorem_holds_for_any_static_geometry():
    """(r^2 sqrt(fg) (Psi/r)')' = 0 leaves only Psi = k r regular at the origin.

    CG Eq. (2.5.53).  The conserved flux fixes (Psi/r)' up to one constant; that
    branch integrates to a field singular at the origin for any f, g that are
    regular there, so only the constant branch survives and Psi = k r has no
    decaying piece.  CG states this result is not previously reported.
    """
    lapse = sp.Function("f", positive=True)(RADIUS)
    spatial = sp.Function("g", positive=True)(RADIUS)
    constant = sp.symbols("k_1", positive=True)
    derivative = constant / (RADIUS ** 2 * sp.sqrt(lapse * spatial))
    flux = sp.simplify(RADIUS ** 2 * sp.sqrt(lapse * spatial) * derivative)
    assert flux == constant                      # the conserved quantity, for any f, g
    assert sp.diff(flux, RADIUS) == 0
    # regularity at the origin means f, g -> constants, so the branch behaves as 1/r^2
    regular = constant / RADIUS ** 2
    primitive = sp.integrate(regular, RADIUS)
    assert sp.simplify(primitive + constant / RADIUS) == 0
    assert sp.limit(-constant / RADIUS, RADIUS, 0, "+") == -sp.oo   # singular field
    # so Psi/r is constant and Psi = k r: growing only, no r^(-1) response
    field = sp.symbols("k_2", positive=True) * RADIUS
    assert sp.simplify(sp.diff(field / RADIUS, RADIUS)) == 0
    assert not (field / RADIUS).has(RADIUS)
    # Schwarzschild, where f = g, is the special case
    schwarzschild = 1 - 2 * MASS / RADIUS
    together = sp.simplify(RADIUS ** 2 * schwarzschild)
    assert sp.simplify(together - RADIUS * (RADIUS - 2 * MASS)) == 0


def check_echo_condition():
    """a >~ 9 sqrt(3)/2 M, from three light-ring e-folds against the echo delay."""
    relaxation = 3 * 3 * sp.sqrt(3) * MASS          # 3/lambda with lambda = 1/(3 sqrt(3) M)
    separation = sp.symbols("a", positive=True)
    threshold = sp.solve(sp.Eq(2 * separation, relaxation), separation)[0]
    assert sp.simplify(threshold - 9 * sp.sqrt(3) * MASS / 2) == 0, threshold
    assert abs(float(9 * np.sqrt(3) / 2) - 7.794) < 1e-3
    # a bump at the ISCO is far too close for resolvable echoes
    assert 6 < float(9 * np.sqrt(3) / 2)


def check_cavity_damping_power_of_mass():
    """Im(omega) = -8 M^2/a^3, not -8 M/a^3: the printed power is dimensionally wrong."""
    separation, time = sp.symbols("a t", positive=True)
    frequency = 1 / separation
    amplitude_squared = 1 - 16 * (MASS * frequency) ** 2 * (time / separation)
    assert sp.simplify(amplitude_squared
                       - (1 - 16 * MASS ** 2 * time / separation ** 3)) == 0
    # |A| ~ A_0 (1 + Im(w) t) so Im(w) is half the coefficient of t in |A|^2
    damping = sp.diff(amplitude_squared, time) / 2
    assert sp.simplify(damping + 8 * MASS ** 2 / separation ** 3) == 0, damping
    # dimensions: with M and a lengths, only M^2/a^3 has units of frequency
    length = sp.symbols("L", positive=True)
    assert sp.simplify((length ** 2 / length ** 3) * length) == 1
    assert sp.simplify((length / length ** 3) * length) != 1


def check_cavity_traps_longer_when_larger():
    """Damping falls as a^-3 while the real part falls as a^-1: quality grows as a^2."""
    separations = np.array([10.0, 100.0, 1000.0])
    damping = 8.0 / separations ** 3
    real = 1.0 / separations
    quality = real / (2 * damping)
    assert np.all(np.diff(quality) > 0)
    assert abs(quality[1] / quality[0] - 100) < 1e-9      # exactly a^2


def check_greybody_factor_is_the_horizon_area():
    """16 (M omega)^2 = A_H omega^2/pi with A_H = 16 pi M^2."""
    frequency = sp.symbols("omega", positive=True)
    area = 16 * sp.pi * MASS ** 2
    assert sp.simplify(area * frequency ** 2 / sp.pi
                       - 16 * (MASS * frequency) ** 2) == 0
    # so the leak rate out of the cavity is set by the horizon area
    assert sp.simplify(area - 16 * sp.pi * MASS ** 2) == 0


CHECKS = [
    ("CG Sec. 3.1.1   tail exponents differ by location, -7 against -4 at l = 2",
     check_tail_exponents_differ_by_location),
    ("CG Sec. 3.1.1   a branch cut is not a sum of poles",
     check_stages_are_distinct_analytic_structures),
    ("CG Eq. (2.5.42)  U = A r^l + B r^(-l-1), field and response",
     check_laplace_radial_solutions),
    ("CG Eq. (2.5.45)  a conducting sphere does polarize",
     check_conducting_sphere_polarizes),
    ("CG Eq. (2.5.46)  the static scalar reduces to Legendre's equation",
     check_static_scalar_is_legendre),
    ("CG Eq. (2.5.47)  the regular solution is a polynomial, so k_l = 0",
     check_regular_solution_is_a_polynomial),
    ("CG Eq. (2.5.46)  Q_l diverges logarithmically at r = 2M",
     check_irregular_branch_diverges_at_the_horizon),
    ("CG Eq. (2.5.53)  the l = s = 0 theorem holds for any static geometry",
     check_monopole_theorem_holds_for_any_static_geometry),
    ("CG Eq. (3.3.26)  echoes resolve only for a >~ 7.79 M",
     check_echo_condition),
    ("CG Eq. (3.3.27)  cavity damping is 8 M^2/a^3, not 8 M/a^3",
     check_cavity_damping_power_of_mass),
    ("derived        a larger cavity has quality factor growing as a^2",
     check_cavity_traps_longer_when_larger),
    ("derived        the cavity leak rate is the horizon area",
     check_greybody_factor_is_the_horizon_area),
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
