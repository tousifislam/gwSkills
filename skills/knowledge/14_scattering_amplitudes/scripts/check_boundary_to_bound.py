"""Verify boundary_to_bound_map.md.

The periastron advance is built from the scattering angle by analytic continuation,
Delta Phi = chi(j) + chi(-j), and the 2PM angle then gives Einstein's 6 pi / j^2 with
no bound-orbit input at all.  Every step is derived: the odd orders cancel, the even
ones double, and the gamma -> 1 limit is taken symbolically.

References:
  KP    Kalin & Porto (2020), JHEP 01, 072, arXiv:1910.03008, Eqs. (5.5), (5.19)
  D20   Damour (2020), arXiv:2010.01641, Eqs. (5.3), (5.4)
  SNOW  Buonanno et al. (2022), arXiv:2204.05194

Run: python check_boundary_to_bound.py
Requires: sympy
"""

import sympy as sp

gamma, j, h = sp.symbols("gamma j h", positive=True)
p_inf = sp.sqrt(gamma ** 2 - 1)


def two_body_angle_through_2pm():
    """chi = chi_1 (G E / b) + chi_2 (G E / b)^2 / h with G E / b = p_infinity / j.

    chi_1 = 2 (2 gamma^2 - 1) / (gamma^2 - 1) is test-body exact; the 2PM coefficient
    carries the whole mass-ratio dependence in a single factor of 1 / h.
    """
    first = 2 * (2 * gamma ** 2 - 1) / (gamma ** 2 - 1)
    second = sp.Rational(3, 4) * sp.pi * (5 * gamma ** 2 - 1) / (gamma ** 2 - 1)
    return first * p_inf / j + second * (p_inf / j) ** 2 / h


def periastron_advance(angle):
    return sp.simplify(angle + angle.subs(j, -j))


def check_odd_orders_cancel():
    """chi(j) + chi(-j) has no 1/j term: Newtonian orbits close."""
    advance = periastron_advance(two_body_angle_through_2pm())
    assert sp.simplify(sp.limit(advance * j, j, sp.oo)) == 0
    # and the 1PM piece alone gives exactly zero
    first_only = 2 * (2 * gamma ** 2 - 1) / (gamma ** 2 - 1) * p_inf / j
    assert sp.simplify(periastron_advance(first_only)) == 0


def check_even_orders_double():
    """The 1/j^2 term of the sum is twice the 1/j^2 term of the angle."""
    angle = two_body_angle_through_2pm()
    advance = periastron_advance(angle)
    second_of_angle = sp.simplify(angle.coeff(j, -2))
    assert sp.simplify(advance - 2 * second_of_angle / j ** 2) == 0


def check_2pm_periastron_advance_all_velocities():
    """KP Eq. (5.19): Delta Phi / 2 pi = (3 / 4 j^2) (5 gamma^2 - 1) / h."""
    advance = periastron_advance(two_body_angle_through_2pm())
    target = 2 * sp.pi * sp.Rational(3, 4) * (5 * gamma ** 2 - 1) / (h * j ** 2)
    assert sp.simplify(advance - target) == 0


def check_einstein_limit():
    """gamma -> 1, h -> 1: Delta Phi = 6 pi / j^2, the 1PN periastron advance."""
    advance = periastron_advance(two_body_angle_through_2pm())
    newtonian = sp.limit((advance * j ** 2).subs(h, 1), gamma, 1)
    assert sp.simplify(newtonian - 6 * sp.pi) == 0


def check_the_continuation_is_in_p_infinity():
    """Bound orbits have gamma < 1; the even powers of p_infinity survive real, and
    j -> -j is the same operation as p_infinity -> -p_infinity because the angle is a
    series in p_infinity / j."""
    for power in (2, 4):
        continued = (p_inf ** power).subs(gamma, sp.Rational(9, 10))
        assert sp.im(sp.simplify(continued)) == 0
    odd = (p_inf ** 3).subs(gamma, sp.Rational(9, 10))
    assert sp.im(sp.simplify(odd)) != 0
    P = sp.Symbol("P", real=True)
    c1, c2 = sp.symbols("c_1 c_2", positive=True)
    angle = c1 * P / j + c2 * (P / j) ** 2
    assert sp.simplify(angle.subs(j, -j) - angle.subs(P, -P)) == 0
    # so chi(j) + chi(-j) keeps exactly the part even in p_infinity
    even = sp.simplify(angle + angle.subs(j, -j))
    assert sp.simplify(even.subs(P, -P) - even) == 0


def check_periastron_from_radial_action():
    """KP Eq. (5.5): Delta Phi / 2 pi = - d S_r / d J, checked on the Newtonian +
    1PN radial action  S_r = -J + (G M mu / sqrt(-2 E / mu)) (1 + 3 G^2 M^2 mu^2 / J^2 ...)

    Use the exact statement at the level that is derivable here: with
    S_r = -J + A(E) + 3 pi (G M mu)^2 / (2 pi J) ... the periastron advance reads
    6 pi (G M mu)^2 / J^2.  Build it from Delta Phi = -2 pi dS_r/dJ directly.
    """
    J, G, M, mu, A = sp.symbols("J G M mu A", positive=True)
    radial_action = -J + A + 3 * (G * M * mu) ** 2 / J
    advance = -2 * sp.pi * sp.diff(radial_action, J) - 2 * sp.pi
    assert sp.simplify(advance - 6 * sp.pi * (G * M * mu) ** 2 / J ** 2) == 0
    # and in units of j = J / (G m1 m2) with M mu = m1 m2 this is 6 pi / j^2
    jj = sp.Symbol("j", positive=True)
    assert sp.simplify(advance.subs(J, jj * G * M * mu) - 6 * sp.pi / jj ** 2) == 0


CHECKS = [
    ("derived        odd PM orders cancel in chi(j) + chi(-j): Newtonian orbits close",
     check_odd_orders_cancel),
    ("derived        even PM orders double",
     check_even_orders_double),
    ("KP Eq. (5.19)  2PM periastron advance, exact in velocity, one factor of 1/h",
     check_2pm_periastron_advance_all_velocities),
    ("derived        gamma -> 1 gives Einstein's 6 pi / j^2 with no bound-orbit input",
     check_einstein_limit),
    ("derived        the continuation acts on even powers of p_infinity",
     check_the_continuation_is_in_p_infinity),
    ("KP Eq. (5.5)   Delta Phi from the radial action reproduces 6 pi / j^2",
     check_periastron_from_radial_action),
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
