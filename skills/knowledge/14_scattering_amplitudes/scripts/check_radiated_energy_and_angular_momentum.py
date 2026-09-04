"""Verify radiation_reaction_enters_through_angular_momentum_first.md.

The leading radiated energy and angular momentum of a scattering encounter are derived
by integrating the quadrupole fluxes along the straight line deflected at first order
in G.  The third derivative of the quadrupole of a straight line vanishes, so the
energy flux starts at G^3, while the second derivative does not vanish, so the
angular momentum flux starts at G^2.  Both numbers come out exact rationals.

References:
  D20    Damour (2020), Phys. Rev. D 102, 124008, arXiv:2010.01641, Eqs. (4.6)-(4.9),
         (5.1), (5.2)
  DKLNP  Dlapa, Kalin, Liu, Neef & Porto (2023), PRL 130, 101401, arXiv:2210.05541
  B      Blanchet (2014), Living Rev. Rel. 17, 2, Eqs. (5), (6)

Run: python check_radiated_energy_and_angular_momentum.py
Requires: sympy
"""

import sympy as sp

t, b, v, G, M, mu = sp.symbols("t b v G M mu", positive=True)

POSITION = sp.Matrix([b, v * t, 0])
VELOCITY = sp.Matrix([0, v, 0])
RADIUS = sp.sqrt(b ** 2 + v ** 2 * t ** 2)
ACCELERATION = -G * M * POSITION / RADIUS ** 3
JERK = sp.diff(ACCELERATION, t)


def trace_free(matrix):
    return matrix - sp.eye(3) * matrix.trace() / 3


def third_derivative_at_first_order():
    """d^3 (mu x_i x_j) / dt^3 with x = x0 + delta x, delta x'' = a, delta x''' = a'.

    The unperturbed straight line contributes nothing because it is quadratic in t.
    """
    q3 = mu * (POSITION * JERK.T + 3 * VELOCITY * ACCELERATION.T
               + JERK * POSITION.T + 3 * ACCELERATION * VELOCITY.T)
    return trace_free(q3)


def second_derivative_at_zeroth_order():
    return trace_free(2 * mu * VELOCITY * VELOCITY.T)


def radiated_energy():
    """Delta E = int (G/5) Q'''_ij Q'''_ij dt.  B Eq. (5)."""
    q3 = third_derivative_at_first_order()
    flux = G / 5 * sum(q3[i, k] ** 2 for i in range(3) for k in range(3))
    return sp.simplify(sp.integrate(sp.simplify(flux), (t, -sp.oo, sp.oo)))


def radiated_angular_momentum():
    """Delta J_z = int (2G/5) eps_zjk Q''_jl Q'''_kl dt.  B Eq. (6)."""
    q2 = second_derivative_at_zeroth_order()
    q3 = third_derivative_at_first_order()
    flux = sp.Rational(2, 5) * G * sum(
        sp.LeviCivita(2, jj, kk) * q2[jj, ll] * q3[kk, ll]
        for jj in range(3) for kk in range(3) for ll in range(3))
    return sp.simplify(sp.integrate(sp.simplify(flux), (t, -sp.oo, sp.oo)))


def check_straight_line_has_no_third_derivative():
    """The unperturbed quadrupole is quadratic in t, so Q''' = 0 at O(G^0)."""
    q0 = mu * POSITION * POSITION.T
    assert sp.diff(q0, t, 3) == sp.zeros(3, 3)
    assert sp.diff(q0, t, 2) != sp.zeros(3, 3)


def check_radiated_energy_is_37_pi_over_15():
    """Delta E = (37 pi / 15) G^3 mu^2 M^2 v / b^3, the leading term of the 3PM result."""
    ratio = sp.simplify(radiated_energy() / (sp.pi * G ** 3 * mu ** 2 * M ** 2 * v / b ** 3))
    assert ratio == sp.Rational(37, 15), ratio


def check_radiated_angular_momentum_is_16_over_5():
    """Delta J = (16 / 5) G^2 mu^2 M v^2 / b, and it is O(G^2)."""
    ratio = sp.simplify(radiated_angular_momentum() / (G ** 2 * mu ** 2 * M * v ** 2 / b))
    assert ratio == sp.Rational(16, 5), ratio
    assert sp.Poly(radiated_angular_momentum(), G).degree() == 2
    assert sp.Poly(radiated_energy(), G).degree() == 3


def check_against_damour_exact_in_velocity():
    """D20 Eqs. (4.6)-(4.9): J_rad / J = 2 (2g^2-1)/sqrt(g^2-1) (G^2 m1 m2 / b^2) I(v),
    I(v) = -16/3 + 2/v^2 + 2 (3 v^2 - 1) / v^3 artanh(v).  Its small-v limit must be
    the quadrature above with J = mu b v and m1 m2 = mu M."""
    vv = sp.Symbol("v", positive=True)
    gam = 1 / sp.sqrt(1 - vv ** 2)
    I_v = -sp.Rational(16, 3) + 2 / vv ** 2 + 2 * (3 * vv ** 2 - 1) / vv ** 3 * sp.atanh(vv)
    leading = sp.series(I_v, vv, 0, 4).removeO()
    assert sp.simplify(leading - sp.Rational(8, 5) * vv ** 2) == 0
    prefactor = 2 * (2 * gam ** 2 - 1) / sp.sqrt(gam ** 2 - 1)
    ratio = sp.series(prefactor * I_v, vv, 0, 2).removeO()
    # J_rad = J x ratio x G^2 m1 m2 / b^2 with J = mu b v, m1 m2 = mu M
    j_rad = sp.simplify(mu * b * vv * ratio * G ** 2 * mu * M / b ** 2)
    assert sp.simplify(j_rad - sp.Rational(16, 5) * G ** 2 * mu ** 2 * M * vv ** 2 / b) == 0


def check_linear_response_picks_angular_momentum_first():
    """D20 Eqs. (5.1), (5.2): chi_rad = -(1/2) dchi/dE E_rad - (1/2) dchi/dJ J_rad.

    With chi_LO proportional to 1/J and E_rad one order higher in G than J_rad, the
    leading radiative angle is +(1/2) chi_LO J_rad / J and is O(G^3).
    """
    J, E, c1 = sp.symbols("J E c_1", positive=True)
    chi_lo = c1 * G / J
    j_rad = sp.Symbol("Jrad") * G ** 2
    e_rad = sp.Symbol("Erad") * G ** 3
    chi_rad = -sp.Rational(1, 2) * sp.diff(chi_lo, E) * e_rad \
        - sp.Rational(1, 2) * sp.diff(chi_lo, J) * j_rad
    assert sp.simplify(chi_rad - sp.Rational(1, 2) * chi_lo * j_rad / J) == 0
    assert sp.Poly(sp.expand(chi_rad), G).degree() == 3
    assert chi_rad.subs(sp.Symbol("Erad"), 0) == chi_rad


def check_energy_loss_would_enter_one_order_later():
    """Had E_rad been O(G^2), it would compete; it is O(G^3), so the first radiative
    correction to the angle is an angular-momentum effect alone."""
    assert sp.Poly(radiated_angular_momentum(), G).degree() + 1 \
        == sp.Poly(radiated_energy(), G).degree()


CHECKS = [
    ("derived        a straight line has Q'' but no Q''': energy starts at G^3, J at G^2",
     check_straight_line_has_no_third_derivative),
    ("derived        Delta E = (37 pi / 15) G^3 mu^2 M^2 v / b^3",
     check_radiated_energy_is_37_pi_over_15),
    ("derived        Delta J = (16/5) G^2 mu^2 M v^2 / b",
     check_radiated_angular_momentum_is_16_over_5),
    ("D20 Eq. (4.9)  the small-v limit of Damour's exact I(v) is the quadrature",
     check_against_damour_exact_in_velocity),
    ("D20 Eq. (5.2)  linear response: chi_rad = +chi_LO J_rad / 2J at O(G^3)",
     check_linear_response_picks_angular_momentum_first),
    ("derived        energy loss is one order later than angular-momentum loss",
     check_energy_loss_would_enter_one_order_later),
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
