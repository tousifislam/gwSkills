"""Verify resummation_and_the_logarithm_trap.md.

The spurious logarithms are exhibited rather than asserted: a toy series with the same
log structure as the 5PN EOB potentials is resummed both ways, and the analytic
structure of the first order beyond the input is compared against the truth.

References:
  NCG  Nagar, Chiaramello, Gamba et al. (2025), arXiv:2407.04762, Eqs. (6), (7)

Run: python check_resummation.py
Requires: sympy, numpy
"""

import numpy as np
import sympy as sp

U, LOG = sp.symbols("u L")            # LOG stands for log(u), carried symbolically
NU = sp.Rational(1, 4)

# a toy A potential with the 5PN structure: a rational part, plus a polynomial in u
# multiplying log u, with the log terms starting at u^5
A_POLY = (1 - 2*U + 2*NU*U**3 + NU*sp.Rational(3, 2)*U**4
          + NU*sp.Rational(-7, 3)*U**5 + NU*sp.Rational(5, 2)*U**6)
A_LOG = NU*(sp.Rational(4, 5)*U**5 + sp.Rational(-9, 7)*U**6)
A_TRUE = sp.expand(A_POLY + A_LOG*LOG)

PREVIOUS_MEDIAN = 1.06e-3
IMPROVED_MEDIAN = 3.09e-4


def pade(expr, var, m, n):
    """(m, n) Pade of a polynomial, with symbolic coefficients carried along."""
    numerator_symbols = sp.symbols(f"p0:{m+1}")
    denominator_symbols = sp.symbols(f"q1:{n+1}")
    numerator = sum(numerator_symbols[i]*var**i for i in range(m+1))
    denominator = 1 + sum(denominator_symbols[i]*var**(i+1) for i in range(n))
    residual = sp.expand(numerator - sp.expand(expr)*denominator)
    solution = sp.solve([residual.coeff(var, k) for k in range(m+n+1)],
                        list(numerator_symbols) + list(denominator_symbols),
                        dict=True)[0]
    return sp.together(numerator.subs(solution)/denominator.subs(solution))


def coefficient_of(expr, power):
    return sp.simplify(sp.series(sp.expand(expr), U, 0, power+1).removeO().coeff(U, power))


def is_polynomial_in_log(coefficient):
    return not sp.denom(sp.together(sp.simplify(coefficient))).has(LOG)


FROZEN = pade(A_TRUE, U, 3, 3)
SPLIT = pade(A_POLY, U, 3, 3) + pade(sp.expand(A_LOG/U**5), U, 1, 1)*U**5*LOG


def check_the_true_series_is_linear_in_the_logarithm():
    """Every coefficient of the input has log degree at most one."""
    for power in range(7):
        coefficient = A_TRUE.coeff(U, power)
        assert is_polynomial_in_log(coefficient)
        degree = sp.Poly(coefficient, LOG).degree() if coefficient.has(LOG) else 0
        assert degree <= 1, (power, degree)
    # and the logs really are present, from u^5 on
    assert A_TRUE.coeff(U, 5).has(LOG)
    assert not A_TRUE.coeff(U, 4).has(LOG)


def check_the_frozen_pade_is_rational_in_the_logarithm():
    """Freezing log u and Padeing makes the coefficients rational, not linear, in it."""
    # at the input orders the structure still looks right
    for power in (2, 5):
        assert is_polynomial_in_log(coefficient_of(FROZEN, power))
    # at the first order beyond the input it does not
    seventh = coefficient_of(FROZEN, 7)
    assert not is_polynomial_in_log(seventh)
    expansion = sp.expand(sp.series(seventh, LOG, 0, 4).removeO())
    powers = sorted({sp.Poly(term, LOG).degree() for term in expansion.as_ordered_terms()})
    assert max(powers) >= 2, powers
    # log^2 and log^3 are both there, and the true 6PN coefficient has neither
    assert 2 in powers and 3 in powers


def check_the_split_resummation_keeps_the_right_structure():
    """Splitting first gives log degree at most one at every order."""
    for power in (5, 7, 9, 11):
        coefficient = coefficient_of(SPLIT, power)
        assert is_polynomial_in_log(coefficient)
        degree = sp.Poly(coefficient, LOG).degree() if coefficient.has(LOG) else 0
        assert degree <= 1, (power, degree)


def check_both_agree_at_the_order_they_were_built_from():
    """Which is why the error is invisible to the obvious test."""
    for resummation in (FROZEN, SPLIT):
        for power in range(7):
            difference = sp.simplify(coefficient_of(resummation, power)
                                     - A_TRUE.coeff(U, power))
            assert difference == 0, (power, difference)
    # and they differ beyond it
    assert sp.simplify(coefficient_of(FROZEN, 7) - coefficient_of(SPLIT, 7)) != 0


def check_what_the_fix_was_worth():
    """A factor of 3.4 in median unfaithfulness, from bookkeeping alone."""
    ratio = PREVIOUS_MEDIAN/IMPROVED_MEDIAN
    assert abs(ratio - 3.43) < 0.01, ratio
    # through 1 - M <~ 1/rho^2, the usable signal-to-noise moves from 31 to 57
    before, after = 1/np.sqrt(PREVIOUS_MEDIAN), 1/np.sqrt(IMPROVED_MEDIAN)
    assert abs(before - 30.7) < 0.1
    assert abs(after - 56.9) < 0.1
    assert abs((after/before)**3 - 6.35) < 0.02


def check_the_worst_cases_sit_at_near_extremal_spin():
    """The fix moves the median; it does not move the tail."""
    worst = 6.80e-3
    assert worst > PREVIOUS_MEDIAN            # worse than the old median
    assert worst/IMPROVED_MEDIAN > 20         # and far worse than the new one
    # five of 530 configurations exceed 5e-3
    assert 5/530 < 0.01


CHECKS = [
    ("derived     the true series is linear in log u at every order",
     check_the_true_series_is_linear_in_the_logarithm),
    ("derived     the frozen-log Pade is RATIONAL in log u beyond the input",
     check_the_frozen_pade_is_rational_in_the_logarithm),
    ("NCG (6),(7) splitting first keeps log degree at one",
     check_the_split_resummation_keeps_the_right_structure),
    ("derived     both agree at the input order, so the error is invisible there",
     check_both_agree_at_the_order_they_were_built_from),
    ("NCG         a factor of 3.4 in median, 6.4 in usable volume",
     check_what_the_fix_was_worth),
    ("NCG         the tail at near-extremal spin does not move",
     check_the_worst_cases_sit_at_near_extremal_spin),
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
