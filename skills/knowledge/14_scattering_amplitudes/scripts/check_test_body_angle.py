"""Verify test_body_scattering_angle_and_the_pm_coefficients.md.

The scattering angle of a test body in Schwarzschild is computed by quadrature of the
geodesic equation, expanded in G M / b by a polynomial fit at three energies, and the
coefficients are compared to the closed-form 1PM, 2PM and test-body 3PM values.  The
coefficients are derived here, not transcribed, so a misprint in the closed forms
would fail the fit rather than be reproduced.

References:
  D20   Damour (2020), arXiv:2010.01641, Eqs. (5.3), (5.4), (5.6)
  KP    Kalin & Porto (2020), JHEP 01, 072, arXiv:1910.03008, Eq. (5.19)
  SNOW  Buonanno et al. (2022), arXiv:2204.05194

Run: python check_test_body_angle.py
Requires: mpmath, sympy
"""

import mpmath as mp
import sympy as sp

mp.mp.dps = 30


def geodesic_angle(gamma, epsilon):
    """chi for a test body of energy gamma per unit mass, epsilon = G M / b.

    Units G = M = 1.  Angular momentum per unit mass L = b sqrt(gamma^2 - 1).  The
    orbit equation in u = 1/r is (du/dphi)^2 = (gamma^2 - (1 - 2u)(1 + L^2 u^2)) / L^2
    and the deflection is twice the integral to the turning point, minus pi.
    """
    gamma = mp.mpf(gamma)
    b = 1 / mp.mpf(epsilon)
    L = b * mp.sqrt(gamma ** 2 - 1)

    def radial(u):
        return (gamma ** 2 - (1 - 2 * u) * (1 + L ** 2 * u ** 2)) / L ** 2

    turning = mp.findroot(radial, 1 / b)
    slope = mp.diff(radial, turning)
    endpoint = 2 * turning / mp.sqrt(-slope * turning)

    def regular(s):
        # u = turning (1 - s^2) removes the inverse-square-root endpoint; the
        # integrand tends to a finite constant there, used when s is below precision
        if s < mp.mpf("1e-12"):
            return endpoint
        u = turning * (1 - s ** 2)
        return 2 * turning * s / mp.sqrt(abs(radial(u)))

    total = 2 * mp.quad(regular, [0, 1])
    return total - mp.pi


def pm_coefficients(gamma, count=7):
    """Fit chi(epsilon) = sum_n c_n epsilon^n at small epsilon, no constant term."""
    grid = [mp.mpf(k) / 2000 for k in range(1, count + 1)]
    values = [geodesic_angle(gamma, e) for e in grid]
    design = mp.matrix([[e ** p for p in range(1, count + 1)] for e in grid])
    return mp.lu_solve(design, mp.matrix(values))


def closed_forms(gamma):
    """The 1PM, 2PM and test-body 3PM coefficients in G M / b."""
    g2 = mp.mpf(gamma) ** 2
    first = 2 * (2 * g2 - 1) / (g2 - 1)
    second = 3 * mp.pi / 4 * (5 * g2 - 1) / (g2 - 1)
    third = 2 * (64 * g2 ** 3 - 120 * g2 ** 2 + 60 * g2 - 5) / (3 * (g2 - 1) ** 3)
    return first, second, third


def check_newtonian_limit():
    """At low velocity chi -> 2 G M / (b v^2), the Rutherford value."""
    gamma = mp.mpf("1.00005")
    v2 = 1 - 1 / gamma ** 2
    epsilon = mp.mpf("1e-7")
    chi = geodesic_angle(gamma, epsilon)
    # the 1PM correction to Rutherford is itself O(v^2) = 1e-4 here
    assert abs(chi / (2 * epsilon / v2) - 1) < 5e-4, chi


def check_one_pm():
    """c_1 = 2 (2 gamma^2 - 1) / (gamma^2 - 1) at three energies, to 1e-10."""
    for gamma in ("1.25", "2", "5"):
        fitted = pm_coefficients(gamma)
        assert abs(fitted[0] / closed_forms(gamma)[0] - 1) < 1e-10, gamma


def check_two_pm():
    """c_2 = (3 pi / 4) (5 gamma^2 - 1) / (gamma^2 - 1), to 1e-9."""
    for gamma in ("1.25", "2", "5"):
        fitted = pm_coefficients(gamma)
        assert abs(fitted[1] / closed_forms(gamma)[1] - 1) < 1e-9, gamma


def check_three_pm_test_body():
    """c_3 = 2 (64 g^6 - 120 g^4 + 60 g^2 - 5) / (3 (g^2 - 1)^3), to 1e-6."""
    for gamma in ("1.25", "2", "5"):
        fitted = pm_coefficients(gamma)
        assert abs(fitted[2] / closed_forms(gamma)[2] - 1) < 1e-6, gamma


def check_two_pm_is_a_1pn_effect():
    """At low velocity c_2 epsilon^2 / (c_1 epsilon) ~ (3 pi / 4) epsilon, and with the
    Newtonian deflection epsilon / v^2 held fixed that ratio is O(v^2): 1PN."""
    v = sp.Symbol("v", positive=True)
    gamma = 1 / sp.sqrt(1 - v ** 2)
    first = 2 * (2 * gamma ** 2 - 1) / (gamma ** 2 - 1)
    second = sp.Rational(3, 4) * sp.pi * (5 * gamma ** 2 - 1) / (gamma ** 2 - 1)
    deflection = sp.Symbol("theta", positive=True)      # epsilon / v^2
    epsilon = deflection * v ** 2
    ratio = sp.series(sp.simplify(second * epsilon ** 2 / (first * epsilon)),
                      v, 0, 3).removeO()
    assert sp.simplify(ratio - sp.Rational(3, 2) * sp.pi * deflection * v ** 2) == 0


def check_high_energy_growth():
    """The test-body 3PM coefficient grows as gamma^0 relative to gamma^2 at 1PM
    only through (gamma^2-1)^-3: at gamma -> oo, c_3 -> 128/3, finite."""
    g = sp.Symbol("gamma", positive=True)
    third = 2 * (64 * g ** 6 - 120 * g ** 4 + 60 * g ** 2 - 5) / (3 * (g ** 2 - 1) ** 3)
    assert sp.limit(third, g, sp.oo) == sp.Rational(128, 3)
    first = 2 * (2 * g ** 2 - 1) / (g ** 2 - 1)
    assert sp.limit(first, g, sp.oo) == 4


def check_b_to_j_conversion():
    """D20 Eq. (5.6): G E / b = p_infinity / j exactly, with E = M h."""
    G, m1, m2, gamma, b = sp.symbols("G m1 m2 gamma b", positive=True)
    M = m1 + m2
    nu = m1 * m2 / M ** 2
    h = sp.sqrt(1 + 2 * nu * (gamma - 1))
    E = M * h
    p_inf = sp.sqrt(gamma ** 2 - 1)
    # the centre-of-mass momentum P = m1 m2 p_inf / E and J = P b
    P = m1 * m2 * p_inf / E
    j = P * b / (G * m1 * m2)
    assert sp.simplify(G * E / b - p_inf / j) == 0


CHECKS = [
    ("derived        the geodesic angle reduces to Rutherford at low velocity",
     check_newtonian_limit),
    ("D20 Eq. (5.4)  1PM coefficient from the geodesic quadrature, 1e-10",
     check_one_pm),
    ("KP Eq. (5.19)  2PM coefficient from the geodesic quadrature, 1e-9",
     check_two_pm),
    ("derived        test-body 3PM coefficient from the geodesic quadrature, 1e-6",
     check_three_pm_test_body),
    ("derived        2PM over 1PM is O(v^2) at fixed Newtonian deflection: 1PN",
     check_two_pm_is_a_1pn_effect),
    ("derived        the test-body coefficients stay finite at high energy",
     check_high_energy_growth),
    ("D20 Eq. (5.6)  G E / b = p_infinity / j, so b and j expansions are the same",
     check_b_to_j_conversion),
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
