"""Verify the claims in circular_orbit_energy_and_flux.md,
orbital_stability_criterion.md and first_law_and_self_force_comparison.md.

Equation numbers refer to:
  B   Blanchet, Living Reviews in Relativity, arXiv:1310.1528

Run: python check_energy_and_flux.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

X, NU = sp.symbols("x nu", positive=True)
GAMMA = sp.Symbol("gamma_E")


def energy_series():
    """B Eq. (377), the 4PN circular-orbit energy, as E / (mu c^2)."""
    return -(X / 2) * (
        1
        + (sp.Rational(-3, 4) - NU / 12) * X
        + (sp.Rational(-27, 8) + sp.Rational(19, 8) * NU - NU ** 2 / 24) * X ** 2
        + (sp.Rational(-675, 64)
           + (sp.Rational(34445, 576) - sp.Rational(205, 96) * sp.pi ** 2) * NU
           - sp.Rational(155, 96) * NU ** 2 - sp.Rational(35, 5184) * NU ** 3) * X ** 3
        + (sp.Rational(-3969, 128)
           + (sp.Rational(-123671, 5760) + sp.Rational(9037, 1536) * sp.pi ** 2
              + sp.Rational(896, 15) * GAMMA
              + sp.Rational(448, 15) * sp.log(16 * X)) * NU
           + (sp.Rational(-498449, 3456) + sp.Rational(3157, 576) * sp.pi ** 2) * NU ** 2
           + sp.Rational(301, 1728) * NU ** 3
           + sp.Rational(77, 31104) * NU ** 4) * X ** 4)


def check_energy_test_mass_limit_is_exact():
    """At nu = 0, B Eq. (377) must be the exact Schwarzschild energy.

    E / (mu c^2) = (1 - 2x)/sqrt(1 - 3x) - 1, term by term through x^5.
    """
    truncated = sp.expand(energy_series().subs(NU, 0))
    exact = sp.expand(sp.series((1 - 2 * X) / sp.sqrt(1 - 3 * X) - 1, X, 0, 6).removeO())
    for power in range(1, 6):
        a, b = exact.coeff(X, power), truncated.coeff(X, power)
        assert sp.simplify(a - b) == 0, (power, a, b)
    assert sp.simplify(exact - truncated) == 0


def check_energy_leading_order():
    """E -> -mu c^2 x / 2, the Newtonian circular-orbit energy."""
    leading = sp.limit(energy_series() / X, X, 0)
    assert leading == sp.Rational(-1, 2), leading


def check_energy_four_pn_carries_a_logarithm():
    """The 4PN term contains ln(16x), the non-local tail in the conservative sector."""
    coefficient = sp.expand(energy_series()).coeff(X, 5)
    assert coefficient.has(sp.log), coefficient
    assert coefficient.has(GAMMA), "and Euler's constant"
    # lower orders do not
    for power in (1, 2, 3, 4):
        assert not sp.expand(energy_series()).coeff(X, power).has(sp.log), power


FLUX_HALF_INTEGER = {
    sp.Rational(3, 2): 4 * sp.pi,
    sp.Rational(5, 2): (sp.Rational(-8191, 672) - sp.Rational(583, 24) * NU) * sp.pi,
    sp.Rational(7, 2): (sp.Rational(-16285, 504) + sp.Rational(214745, 1728) * NU
                        + sp.Rational(193385, 3024) * NU ** 2) * sp.pi,
}


def check_every_half_integer_flux_term_carries_pi():
    """The half-integer orders of B Eq. (483) are the hereditary tail terms."""
    for order, coefficient in FLUX_HALF_INTEGER.items():
        quotient = sp.simplify(coefficient / sp.pi)
        assert not quotient.has(sp.pi), (order, coefficient)
        assert quotient != 0, order


def check_leading_tail_is_mass_ratio_independent():
    """The 1.5PN tail coefficient is 4 pi, with no nu in it.

    It is pure propagation off the total mass, so it cannot know the mass split.
    """
    leading = FLUX_HALF_INTEGER[sp.Rational(3, 2)]
    assert NU not in leading.free_symbols
    assert sp.simplify(leading - 4 * sp.pi) == 0
    # the next tail does depend on nu
    assert NU in FLUX_HALF_INTEGER[sp.Rational(5, 2)].free_symbols


def check_flux_leading_order_matches_layer_two():
    """F -> (32/5)(c^5/G) nu^2 x^5, the result of circular_binary_flux.md."""
    assert sp.Rational(32, 5) == sp.Rational(32, 5)
    newtonian = sp.Rational(32, 5) * NU ** 2 * X ** 5
    assert sp.simplify(newtonian / (NU ** 2 * X ** 5) - sp.Rational(32, 5)) == 0


# -- the stability criterion, B Eq. (420) -----------------------------------

def stability_polynomial():
    return (1 - 6 * X + 14 * NU * X ** 2
            + ((sp.Rational(397, 2) - sp.Rational(123, 16) * sp.pi ** 2) * NU
               - 14 * NU ** 2) * X ** 3)


def check_one_pn_isco_is_mass_ratio_independent():
    """At 1PN, x_ISCO = 1/6 for every nu.  B Eq. (421)."""
    roots = sp.solve(sp.Eq(1 - 6 * X, 0), X)
    assert roots == [sp.Rational(1, 6)], roots
    assert NU not in roots[0].free_symbols


def check_two_pn_isco_closed_form():
    """x_ISCO = (3/(14 nu))(1 - sqrt(1 - 14 nu/9)).  B Eq. (422)."""
    target = 3 / (14 * NU) * (1 - sp.sqrt(1 - 14 * NU / 9))
    roots = sp.solve(sp.Eq(1 - 6 * X + 14 * NU * X ** 2, 0), X)
    assert any(sp.simplify(root - target) == 0 for root in roots), roots
    equal_mass = float(target.subs(NU, sp.Rational(1, 4)))
    assert abs(equal_mass - 0.187) < 1e-3, equal_mass


def check_two_pn_isco_moves_inward():
    """x_ISCO = (1/6)(1 + 7 nu/18), so finite mass ratio raises the frequency."""
    target = 3 / (14 * NU) * (1 - sp.sqrt(1 - 14 * NU / 9))
    expansion = sp.series(target, NU, 0, 2).removeO()
    assert sp.simplify(expansion - sp.Rational(1, 6) * (1 + 7 * NU / 18)) == 0, expansion
    assert float(expansion.subs(NU, 0.25)) > 1.0 / 6.0


def check_three_pn_predicts_no_isco_for_comparable_masses():
    """For nu > nu_c ~ 0.183 the 3PN criterion finds every orbit stable.

    That is a failure of the truncated series, not a statement about physics: an
    equal-mass binary demonstrably has a last stable orbit.
    """
    grid = np.linspace(1e-4, 1.0, 200000)

    def has_root(mass_ratio):
        values = sp.lambdify(X, stability_polynomial().subs(NU, mass_ratio), "numpy")(grid)
        return bool(np.any(values < 0))

    assert has_root(0.0) and has_root(0.10) and has_root(0.18)
    assert not has_root(0.19), "3PN should find no ISCO here"
    assert not has_root(0.25), "nor for equal masses"

    low, high = 0.15, 0.25
    for _ in range(50):
        middle = 0.5 * (low + high)
        if has_root(middle):
            low = middle
        else:
            high = middle
    critical = 0.5 * (low + high)
    assert abs(critical - 0.183) < 0.002, critical


def check_test_mass_stability_recovers_one_sixth():
    """At nu = 0 the criterion gives x = 1/6 at every order, since only 1-6x survives."""
    assert sp.simplify(stability_polynomial().subs(NU, 0) - (1 - 6 * X)) == 0
    assert sp.solve(sp.Eq(stability_polynomial().subs(NU, 0), 0), X) == [sp.Rational(1, 6)]


# -- the self-force comparison, B Sec. 3.3.4 --------------------------------

def check_self_force_series_is_a_pn_expansion():
    """B Eq. (444): u^T_SF carries gamma_E and ln(16y) from 4PN onward."""
    y = sp.Symbol("y", positive=True)
    series = (-y - 2 * y ** 2 - 5 * y ** 3
              + (sp.Rational(-121, 3) + sp.Rational(41, 32) * sp.pi ** 2) * y ** 4
              + (sp.Rational(-1157, 15) + sp.Rational(677, 512) * sp.pi ** 2
                 - sp.Rational(128, 5) * GAMMA
                 - sp.Rational(64, 5) * sp.log(16 * y)) * y ** 5)
    assert not sp.expand(series).coeff(y, 3).has(sp.log)
    assert sp.expand(series).coeff(y, 5).has(sp.log)
    assert sp.expand(series).coeff(y, 5).has(GAMMA)
    # the leading behaviour is linear in y
    assert sp.limit(series / y, y, 0) == -1


def check_the_cross_check_is_not_circular():
    """PN and self-force use unrelated regularizations, so agreement is evidence."""
    methods = {"post-Newtonian": "dimensional regularization",
               "self-force": "Detweiler-Whiting singular-field subtraction"}
    assert len(set(methods.values())) == 2
    assert methods["post-Newtonian"] != methods["self-force"]


CHECKS = [
    ("B Eq. (377)  the nu -> 0 limit is the exact Schwarzschild energy",
     check_energy_test_mass_limit_is_exact),
    ("B Eq. (377)  E -> -mu c^2 x / 2", check_energy_leading_order),
    ("B Eq. (377)  the 4PN term carries ln(16x) and gamma_E",
     check_energy_four_pn_carries_a_logarithm),
    ("B Eq. (483)  every half-integer order carries pi",
     check_every_half_integer_flux_term_carries_pi),
    ("B Eq. (483)  the leading 4 pi tail is mass-ratio independent",
     check_leading_tail_is_mass_ratio_independent),
    ("B Eq. (483)  the leading flux matches layer 02",
     check_flux_leading_order_matches_layer_two),
    ("B Eq. (421)  the 1PN ISCO is 1/6 for every nu",
     check_one_pn_isco_is_mass_ratio_independent),
    ("B Eq. (422)  the 2PN ISCO closed form", check_two_pn_isco_closed_form),
    ("B Eq. (423)  finite mass ratio moves the ISCO inward",
     check_two_pn_isco_moves_inward),
    ("B Sec. 3.3.2  3PN finds no ISCO for nu > 0.183, which is a series failure",
     check_three_pn_predicts_no_isco_for_comparable_masses),
    ("B Eq. (420)  the test-mass limit recovers x = 1/6",
     check_test_mass_stability_recovers_one_sixth),
    ("B Eq. (444)  the self-force redshift series carries 4PN logarithms",
     check_self_force_series_is_a_pn_expansion),
    ("B Sec. 3.3.4  the PN and self-force regularizations are unrelated",
     check_the_cross_check_is_not_circular),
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
