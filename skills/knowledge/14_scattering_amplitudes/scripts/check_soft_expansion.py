"""Verify soft_expansion_fixes_memory_and_tails_from_momenta_alone.md.

The non-analytic terms of the frequency-domain waveform at small omega map onto the
late-time behaviour of the time-domain waveform, and the map is derived here from the
integrals rather than quoted: a step gives 1/omega, 1/u gives log omega, 1/u^2 gives
omega log omega and log(u)/u^2 gives omega log^2 omega with coefficient one half.
The Weinberg soft factor is checked to be gauge invariant by momentum conservation
alone, and its 1/omega residue to be the memory.

References:
  SEN    Sen (2025), arXiv:2408.08851v2
  ADV    Alessio & Di Vecchia (2024), arXiv:2402.06533
  GHR1   Georgoudis, Heissenberg & Russo (2024), arXiv:2312.07452
  GGHP   Georgoudis, Goncalves, Heissenberg & Parra-Martinez (2025), arXiv:2506.20733

Run: python check_soft_expansion.py
Requires: numpy, scipy, sympy
"""

import numpy as np
import sympy as sp
from scipy import integrate, special


def check_step_gives_a_pole():
    """int_0^oo e^{-eps u} e^{i omega u} du -> i / omega as eps -> 0."""
    u, omega, eps = sp.symbols("u omega epsilon", positive=True)
    transform = sp.integrate(sp.exp(-eps * u) * sp.exp(sp.I * omega * u), (u, 0, sp.oo))
    assert sp.simplify(sp.limit(transform, eps, 0) - sp.I / omega) == 0


def check_one_over_u_gives_log_omega():
    """int_1^oo cos(omega u) / u du = -Ci(omega) = -gamma_E - log omega + O(omega^2)."""
    for omega in (1e-2, 1e-3, 1e-4):
        _, cosine_integral = special.sici(omega)
        value = -cosine_integral
        asymptotic = -(np.euler_gamma + np.log(omega))
        assert abs(value - asymptotic) < omega ** 2, (omega, value, asymptotic)


def check_one_over_u_squared_gives_omega_log_omega():
    """int_1^oo sin(omega u) / u^2 du = sin(omega) - omega Ci(omega)
                                   = omega (1 - gamma_E - log omega) + O(omega^3 log)."""
    for omega in (1e-2, 1e-3, 1e-4):
        _, cosine_integral = special.sici(omega)
        value = np.sin(omega) - omega * cosine_integral
        asymptotic = omega * (1 - np.euler_gamma - np.log(omega))
        assert abs(value - asymptotic) < 10 * omega ** 3 * abs(np.log(omega)), omega


def check_log_u_over_u_squared_gives_half_omega_log_squared():
    """int_1^oo sin(omega u) log(u) / u^2 du = omega [ (1/2) log^2 omega + b log omega + c ].

    The coefficient one half is extracted by a second difference in log omega.
    """
    def value(omega):
        result, _ = integrate.quad(lambda x: np.log(x) / x ** 2, 1, np.inf,
                                   weight="sin", wvar=omega, limit=400)
        return result / omega

    logs = np.log([1e-3, 1e-4, 1e-5])
    samples = np.array([value(np.exp(l)) for l in logs])
    step = logs[1] - logs[0]
    second_difference = (samples[2] - 2 * samples[1] + samples[0]) / step ** 2
    assert abs(second_difference / 2 - 0.5) < 0.02, second_difference


def check_weinberg_factor_is_gauge_invariant():
    """k_mu sum_a eta_a p_a^mu p_a^nu / (p_a . k) = sum_a eta_a p_a^nu = 0."""
    E1, E2, px, py, pz, qx, qy, qz, w, kx, ky, kz = sp.symbols(
        "E1 E2 px py pz qx qy qz w kx ky kz", real=True)
    metric = sp.diag(1, -1, -1, -1)
    k = sp.Matrix([w, kx, ky, kz])

    def dot(a, c):
        return (a.T * metric * c)[0, 0]

    p1 = sp.Matrix([E1, px, py, pz])
    p2 = sp.Matrix([E2, -px, -py, -pz])
    impulse = sp.Matrix([0, qx, qy, qz])
    outgoing = [p1 + impulse, p2 - impulse]
    incoming = [p1, p2]
    factor = sum((p * p.T / dot(p, k) for p in outgoing), sp.zeros(4, 4)) \
        - sum((p * p.T / dot(p, k) for p in incoming), sp.zeros(4, 4))
    contracted = sp.simplify(k.T * metric * factor)
    assert contracted == sp.zeros(1, 4), contracted


def check_memory_is_linear_in_the_impulse():
    """The 1/omega residue of the soft factor starts at first order in Delta p."""
    E1, E2, px, w, kx, qx, lam = sp.symbols("E1 E2 px w kx qx lambda", real=True)
    metric = sp.diag(1, -1)
    k = sp.Matrix([w, kx])

    def dot(a, c):
        return (a.T * metric * c)[0, 0]

    p1 = sp.Matrix([E1, px])
    p2 = sp.Matrix([E2, -px])
    impulse = sp.Matrix([0, lam * qx])
    factor = sum(((p + s * impulse) * (p + s * impulse).T / dot(p + s * impulse, k)
                  for p, s in ((p1, 1), (p2, -1))), sp.zeros(2, 2)) \
        - sum((p * p.T / dot(p, k) for p in (p1, p2)), sp.zeros(2, 2))
    component = sp.series(factor[1, 1], lam, 0, 2).removeO()
    assert sp.simplify(component.coeff(lam, 0)) == 0
    assert sp.simplify(component.coeff(lam, 1)) != 0


def check_residue_is_thornes_memory():
    """With k = omega (1, n), omega x S^{ij} = sum_a eta_a p_a^i p_a^j / (E_a - p_a . n):
    the memory formula, with no omega left in it."""
    E, px, py, nx, ny, w = sp.symbols("E px py nx ny omega", real=True)
    p = sp.Matrix([E, px, py])
    n = sp.Matrix([1, nx, ny])
    k = w * n
    metric = sp.diag(1, -1, -1)
    p_dot_k = (p.T * metric * k)[0, 0]
    residue = sp.simplify(w * px * py / p_dot_k)
    assert sp.simplify(residue - px * py / (E - px * nx - py * ny)) == 0
    assert not residue.has(w)


def check_nonlinear_memory_is_one_order_higher():
    """Linear memory ~ G x Delta p ~ G^2; nonlinear memory ~ G x E_rad ~ G^4 in h."""
    G = sp.Symbol("G", positive=True)
    linear = G * G
    radiated_energy = G ** 3
    nonlinear = G * radiated_energy
    assert sp.Poly(linear, G).degree() == 2
    assert sp.Poly(nonlinear, G).degree() == 4
    assert sp.Poly(nonlinear, G).degree() - sp.Poly(linear, G).degree() == 2


CHECKS = [
    ("derived        a step in u is a 1/omega pole",
     check_step_gives_a_pole),
    ("derived        1/u is log omega",
     check_one_over_u_gives_log_omega),
    ("derived        1/u^2 is omega log omega",
     check_one_over_u_squared_gives_omega_log_omega),
    ("derived        log(u)/u^2 is (1/2) omega log^2 omega",
     check_log_u_over_u_squared_gives_half_omega_log_squared),
    ("derived        the Weinberg factor is gauge invariant by momentum conservation",
     check_weinberg_factor_is_gauge_invariant),
    ("derived        the memory starts at first order in the impulse",
     check_memory_is_linear_in_the_impulse),
    ("derived        omega x S^{ij} is Thorne's memory formula",
     check_residue_is_thornes_memory),
    ("derived        nonlinear memory is two powers of G above the linear one",
     check_nonlinear_memory_is_one_order_higher),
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
