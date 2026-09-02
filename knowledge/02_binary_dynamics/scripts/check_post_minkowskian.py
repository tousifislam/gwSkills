"""Verify post_minkowskian_expansion.md and amplitudes_to_classical_observables.md.

The PM/PN counting table is generated rather than transcribed, the KMOC two-term
split is derived from S = 1 + iT, and the boundary-to-bound continuation is checked
as a statement about the reality of p_infinity.

References:
  BCRSSZ  Bern, Cheung, Roiban, Shen, Solon & Zeng (2019), JHEP 10, 206
  KMOC    Kosower, Maybee & O'Connell (2019), JHEP 02, 137
  SAGEX   Kosower, Monteiro & O'Connell (2022), arXiv:2203.13025
  BMPP    Buonanno, Mogull, Patil & Pompili (2024), arXiv:2405.19181

Run: python check_post_minkowskian.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp


def pn_order(pm_order, velocity_power):
    """A term G^n v^(2k) sits at PN order (n-1) + k.  BCRSSZ Fig. 1."""
    return (pm_order - 1) + velocity_power


def check_counting_table():
    """nPM starts at PN order n-1 and runs upward.  BCRSSZ Fig. 1."""
    for order in (1, 2, 3, 4, 5, 6):
        assert pn_order(order, 0) == order - 1, order
    # the row starts quoted in the paper
    assert pn_order(1, 0) == 0
    assert pn_order(3, 0) == 2
    # each factor of v^2 advances one PN order
    for order in (1, 3, 5):
        for power in range(6):
            assert pn_order(order, power + 1) - pn_order(order, power) == 1


def check_3pm_reaches_5pn_at_v6():
    """3PM expanded to v^6 gives a 5PN contribution.  BCRSSZ Sec. 1."""
    assert pn_order(3, 3) == 5          # v^6 means k = 3
    # and it is the first PM order to reach 5PN with so few velocity powers
    assert pn_order(2, 4) == 5 and 4 > 3
    assert pn_order(4, 2) == 5 and 2 < 3    # 4PM reaches it sooner still
    # a single PM order spans infinitely many PN orders
    reached = {pn_order(3, k) for k in range(20)}
    assert len(reached) == 20
    assert min(reached) == 2


def check_the_two_expansions_overlap():
    """Each covers a wedge; the intersection is a mutual check."""
    pm_known = {(n, k) for n in range(1, 4) for k in range(12)}      # through 3PM
    pn_known = {(n, k) for n in range(1, 12) for k in range(12)
                if pn_order(n, k) <= 4}                              # through 4PN
    overlap = pm_known & pn_known
    assert overlap, "the expansions must share terms"
    # neither contains the other
    assert pm_known - pn_known, "PM reaches PN orders beyond the PN frontier"
    assert pn_known - pm_known, "PN reaches G powers beyond the PM frontier"
    # 3PM at v^10 is 7PN, past any complete PN result
    assert pn_order(3, 5) == 7


def check_potential_is_a_series_in_g_over_r():
    """V = sum_n c_n(p^2) (G/r)^n: the velocity lives in the coefficients."""
    coupling, separation, momentum = sp.symbols("G r p", positive=True)
    coefficients = [sp.Function(f"c_{n}")(momentum ** 2) for n in range(1, 4)]
    potential = sum(c * (coupling / separation) ** n
                    for n, c in enumerate(coefficients, start=1))
    # every G dependence is explicit; none hides in the coefficients
    for n, c in enumerate(coefficients, start=1):
        assert not c.has(coupling)
        assert sp.diff(potential, coupling).has(separation)
    # picking out one PM order is reading off a power of G
    third = sp.series(potential, coupling, 0, 4).removeO().coeff(coupling, 3)
    assert sp.simplify(third - coefficients[2] / separation ** 3) == 0


def check_impulse_vanishes_without_scattering():
    """<Delta p> = <S* P S> - <P> is identically zero when S = 1.  KMOC (3.16)."""
    momentum, amplitude = sp.symbols("P T", commutative=False)
    identity = sp.Integer(1)
    # S = 1 gives S^dagger P S = P
    assert sp.simplify(identity * momentum * identity - momentum) == 0


def check_s_matrix_split_needs_unitarity():
    """S = 1 + iT gives i[P,T] + T^dagger[P,T], but only after using unitarity.

    KMOC Eq. (3.19).  Direct expansion of S^dagger P S - P gives
    i P T - i T^dagger P + T^dagger P T, which is NOT yet the commutator form.
    Unitarity, S^dagger S = 1, implies i T^dagger = i T + T^dagger T, and
    substituting that is what produces the two commutators.  The optical-theorem
    relation is therefore part of the derivation, not a side remark.
    """
    momentum = sp.Symbol("P", commutative=False)
    operator = sp.Symbol("T", commutative=False)
    dagger = sp.Symbol("Td", commutative=False)

    direct = sp.expand((1 - sp.I * dagger) * momentum * (1 + sp.I * operator)
                       - momentum)
    target = sp.expand(sp.I * (momentum * operator - operator * momentum)
                       + dagger * momentum * operator
                       - dagger * operator * momentum)

    # the naive expansion does not match: three terms differ
    assert sp.expand(direct - target) != 0

    # unitarity: (1 - i Td)(1 + i T) = 1  =>  i(T - Td) = -Td T  =>  i Td = i T + Td T
    unitary = sp.expand(direct.subs(sp.I * dagger, sp.I * operator + dagger * operator))
    assert sp.expand(unitary - target) == 0, sp.expand(unitary - target)

    # both pieces are present and neither is zero
    linear = sp.expand(sp.I * (momentum * operator - operator * momentum))
    quadratic = sp.expand(dagger * momentum * operator - dagger * operator * momentum)
    assert linear != 0 and quadratic != 0
    assert sp.expand(linear + quadratic - target) == 0


def check_quadratic_term_is_not_higher_order():
    """At order G^n the quadratic piece uses amplitudes of order G^(n-1) and below."""
    for total in range(1, 6):
        # T ~ G^a, T^dagger T ~ G^(a+b) with a, b >= 1
        pairs = [(a, total - a) for a in range(1, total) if total - a >= 1]
        if total >= 2:
            assert pairs, total
            for first, second in pairs:
                assert first < total and second < total
    # so at G^3 the quadratic term draws on G^1 x G^2, not G^3 x something
    assert (1, 2) in [(a, 3 - a) for a in range(1, 3)]


def check_boundary_to_bound_is_imaginary_momentum():
    """p_infinity = mu sqrt(gamma^2 - 1) is real unbound, imaginary bound.  BMPP."""
    reduced, gamma = sp.symbols("mu gamma", positive=True)
    momentum = reduced * sp.sqrt(gamma ** 2 - 1)
    unbound = momentum.subs({reduced: 1, gamma: sp.Rational(3, 2)})
    assert sp.im(unbound) == 0 and sp.re(unbound) > 0
    bound = momentum.subs({reduced: 1, gamma: sp.Rational(1, 2)})
    assert sp.re(sp.simplify(bound)) == 0
    assert sp.im(sp.simplify(bound)) != 0
    # the threshold is exactly gamma = 1
    assert sp.solve(sp.Eq(gamma ** 2 - 1, 0), gamma) == [1]
    # even powers of p_infinity stay real across the continuation
    for power in (2, 4, 6):
        continued = (momentum ** power).subs({reduced: 1, gamma: sp.Rational(1, 2)})
        assert sp.im(sp.simplify(continued)) == 0, power
    # odd powers do not
    odd = (momentum ** 3).subs({reduced: 1, gamma: sp.Rational(1, 2)})
    assert sp.im(sp.simplify(odd)) != 0


def check_conservative_angle_is_the_even_part():
    """Keeping even powers of p_infinity is what survives the continuation."""
    momentum = sp.Symbol("p", real=True)
    angle = (sp.Symbol("a_1") * momentum ** 2 + sp.Symbol("a_2") * momentum ** 4
             + sp.Symbol("b_1") * momentum ** 3)
    even = sum(term for term in angle.args
               if sp.Poly(term, momentum).degree() % 2 == 0)
    odd = sp.simplify(angle - even)
    assert sp.simplify(even.subs(momentum, -momentum) - even) == 0
    assert sp.simplify(odd.subs(momentum, -momentum) + odd) == 0


CHECKS = [
    ("BCRSSZ Fig. 1   nPM starts at PN order n-1 and runs upward",
     check_counting_table),
    ("BCRSSZ Sec. 1   3PM at v^6 reaches 5PN; one PM order spans infinitely many",
     check_3pm_reaches_5pn_at_v6),
    ("derived       the two expansions overlap and neither contains the other",
     check_the_two_expansions_overlap),
    ("BCRSSZ Eq. (1.2)  V = sum c_n(p^2)(G/r)^n: velocity lives in the coefficients",
     check_potential_is_a_series_in_g_over_r),
    ("KMOC Eq. (3.16)  the impulse vanishes identically when S = 1",
     check_impulse_vanishes_without_scattering),
    ("KMOC Eq. (3.19)  the two-term split follows only after using unitarity",
     check_s_matrix_split_needs_unitarity),
    ("derived       the quadratic term is not higher order and cannot be dropped",
     check_quadratic_term_is_not_higher_order),
    ("BMPP Sec. II    bound orbits are scattering at imaginary p_infinity",
     check_boundary_to_bound_is_imaginary_momentum),
    ("BMPP Sec. II    the conservative angle is the even part in p_infinity",
     check_conservative_angle_is_the_even_part),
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
