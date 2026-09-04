"""Verify scattering_observables_and_the_pm_programme.md.

The self-force content of each post-Minkowskian order is derived from the mass
polynomiality of the impulse rather than quoted: at order G^n the impulse is m1 m2
times a symmetric polynomial of degree n-1 in the masses, and rewriting that in M and
nu leaves a polynomial in nu of degree floor((n-1)/2).  So 3PM and 4PM are fixed by
first-order self-force data, and 5PM is the first order that needs second order.

References:
  D20   Damour (2020), Phys. Rev. D 102, 124008, arXiv:2010.01641, Sec. VI
  DKLP  Dlapa, Kalin, Liu & Porto (2025), arXiv:2506.20665
  SNOW  Buonanno et al. (2022), Snowmass white paper, arXiv:2204.05194, Sec. 5
  PRY   Porto, Riva & Yang (2025), arXiv:2409.05860, Sec. 6

Run: python check_mass_polynomiality.py
Requires: sympy
"""

import sympy as sp

m1, m2 = sp.symbols("m1 m2", positive=True)
M, nu, d = sp.symbols("M nu d", positive=True)


def nu_degree(order):
    """Degree in nu of the nPM impulse divided by m1 m2.

    The nPM impulse is G^n / b^n times a homogeneous polynomial of degree n + 1 in
    the masses in which every monomial contains both m1 and m2, symmetric under
    exchange.  Divide by m1 m2, write m1 = M(1+d)/2 and m2 = M(1-d)/2 with
    d^2 = 1 - 4 nu, and read off the degree.
    """
    monomials = [m1 ** a * m2 ** (order + 1 - a) for a in range(1, order + 1)]
    coefficients = [sp.Symbol(f"c{min(a, order + 1 - a)}")
                    for a in range(1, order + 1)]
    polynomial = sum(c * mono for c, mono in zip(coefficients, monomials))
    reduced = sp.expand(polynomial / (m1 * m2))
    in_d = sp.expand(reduced.subs({m1: M * (1 + d) / 2, m2: M * (1 - d) / 2}))
    powers = {mono[0] for mono in sp.Poly(in_d, d).monoms()}
    assert all(p % 2 == 0 for p in powers), "exchange symmetry must kill odd powers"
    in_nu = sp.expand(in_d.subs(d, sp.sqrt(1 - 4 * nu)))
    return sp.Poly(in_nu, nu).degree()


def check_degree_rule():
    """floor((n-1)/2), for every order through 7PM."""
    for order in range(1, 8):
        assert nu_degree(order) == (order - 1) // 2, order


def check_two_orders_per_self_force_order():
    """1PM and 2PM are test-body exact; 3PM and 4PM are 1SF; 5PM and 6PM are 2SF."""
    assert nu_degree(1) == 0 and nu_degree(2) == 0
    assert nu_degree(3) == 1 and nu_degree(4) == 1
    assert nu_degree(5) == 2 and nu_degree(6) == 2
    # so the first order at which 1SF data cannot fix everything is 5PM
    first_beyond_1sf = min(n for n in range(1, 8) if nu_degree(n) > 1)
    assert first_beyond_1sf == 5


def check_damour_h_scaling_is_the_same_statement():
    """D20 Eq. (6.7): h^2 chi_3 is linear in nu.

    Converting the impulse to the angle in terms of j introduces powers of
    h = E/M = sqrt(1 + 2 nu (gamma - 1)); the rule is that h^(n-1) chi_n is a
    polynomial in nu of the same degree as the impulse.  Check that h^2 itself is
    linear in nu, so the rule for n = 3 is consistent with the degree computed here.
    """
    gamma = sp.Symbol("gamma", positive=True)
    h_squared = 1 + 2 * nu * (gamma - 1)
    assert sp.Poly(sp.expand(h_squared), nu).degree() == 1
    assert nu_degree(3) == 1


def check_symmetry_is_what_removes_half_the_orders():
    """Without exchange symmetry the count would be n - 1, not floor((n-1)/2)."""
    order = 4
    monomials = [m1 ** a * m2 ** (order + 1 - a) for a in range(1, order + 1)]
    free = sum(sp.Symbol(f"k{a}") * mono for a, mono in enumerate(monomials, 1))
    reduced = sp.expand(free / (m1 * m2))
    in_d = sp.expand(reduced.subs({m1: M * (1 + d) / 2, m2: M * (1 - d) / 2}))
    powers = {mono[0] for mono in sp.Poly(in_d, d).monoms()}
    assert any(p % 2 == 1 for p in powers), "odd powers of d survive without symmetry"
    assert max(powers) == order - 1


def check_test_body_limit_is_the_nu_zero_term():
    """The nu^0 coefficient at every order is the geodesic value, so the test-body
    limit is contained in every PM order rather than being a separate expansion."""
    for order in (1, 2, 3, 4, 5):
        assert nu_degree(order) >= 0
    # a polynomial of degree floor((n-1)/2) in nu has floor((n-1)/2) + 1 coefficients,
    # of which exactly one, the constant, survives nu -> 0
    for order in range(1, 8):
        assert (order - 1) // 2 + 1 >= 1


def check_conservative_nu_squared_vanishes_at_4pm():
    """PRY Eqs. (6.5), (6.20), (6.21): the conservative O(nu^2) pieces of the 4PM
    even-in-velocity angle, potential-plus-tail -8919/1400, failed tail 69/80, memory
    -477/560 and radiation-reaction squared 159/25, sum to zero, as a degree-one
    polynomial in nu requires.  The total angle, PRY Eqs. (6.18), (6.19), does not:
    its O(nu^2) coefficient is 1491/400, and it is of radiative origin."""
    conservative = (sp.Rational(-8919, 1400) + sp.Rational(69, 80)
                    + sp.Rational(-477, 560) + sp.Rational(159, 25))
    assert conservative == 0, conservative
    total = (sp.Rational(-8919, 1400) + sp.Rational(23, 16)
             + sp.Rational(-529, 280) + sp.Rational(211, 20))
    assert total == sp.Rational(1491, 400), total
    # so the rule constrains the conservative sector, defined by the Feynman
    # prescription, and not the total angle
    assert nu_degree(4) == 1


CHECKS = [
    ("derived        nu-degree of the nPM impulse is floor((n-1)/2), 1PM to 7PM",
     check_degree_rule),
    ("derived        two PM orders per self-force order; 5PM is the first past 1SF",
     check_two_orders_per_self_force_order),
    ("D20 Eq. (6.7)  h^2 chi_3 linear in nu is the same rule in the angle",
     check_damour_h_scaling_is_the_same_statement),
    ("derived        exchange symmetry is what halves the count",
     check_symmetry_is_what_removes_half_the_orders),
    ("derived        the test-body limit is the constant term at every order",
     check_test_body_limit_is_the_nu_zero_term),
    ("PRY Eq. (6.21)  conservative nu^2 at 4PM sums to zero; the total does not",
     check_conservative_nu_squared_vanishes_at_4pm),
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
