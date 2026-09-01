"""Verify the claims in quadrupole_luminosity.md and circular_binary_flux.md.

The 1/5 in the Einstein quadrupole formula is derived here by integrating the
Isaacson flux of layer 01 over a sphere, not taken from the source.

Equation numbers refer to:
  B   Blanchet, Living Reviews in Relativity, arXiv:1310.1528

Run: python check_quadrupole_luminosity.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

RNG = np.random.default_rng(1963)


def lambda_operator(n):
    """Lambda_ij,kl = P_ik P_jl - (1/2) P_ij P_kl.  Layer 01."""
    p = np.eye(3) - np.outer(n, n)
    return np.einsum("ik,jl->ijkl", p, p) - 0.5 * np.einsum("ij,kl->ijkl", p, p)


def sphere_integral_of_lambda(order=120):
    """INT Lambda_kl,mn(n) dOmega, by Gauss-Legendre in cos(theta)."""
    nodes, weights = np.polynomial.legendre.leggauss(order)
    azimuths = np.linspace(0.0, 2.0 * np.pi, 2 * order, endpoint=False)
    azimuth_weight = 2.0 * np.pi / (2 * order)
    total = np.zeros((3, 3, 3, 3))
    for cosine, weight in zip(nodes, weights):
        sine = np.sqrt(1.0 - cosine * cosine)
        for azimuth in azimuths:
            direction = np.array([sine * np.cos(azimuth), sine * np.sin(azimuth), cosine])
            total += weight * azimuth_weight * lambda_operator(direction)
    return total


INTEGRAL = sphere_integral_of_lambda()


def random_trace_free_symmetric():
    matrix = RNG.normal(size=(3, 3))
    matrix = matrix + matrix.T
    return matrix - np.eye(3) * np.trace(matrix) / 3.0


def check_luminosity_coefficient_is_one_fifth():
    """F = (1/8 pi) INT Lambda dOmega <Q''' Q'''> = (1/5) <Q''' Q'''>.

    This is the join between layer 01 and layer 02: the Isaacson flux of a
    quadrupole waveform, integrated over a sphere, gives B Eq. (5) with no new
    input.
    """
    worst = 0.0
    for _ in range(300):
        source = random_trace_free_symmetric()
        from_flux = np.einsum("klmn,kl,mn->", INTEGRAL, source, source) / (8.0 * np.pi)
        from_formula = np.einsum("ij,ij->", source, source) / 5.0
        worst = max(worst, abs(from_flux - from_formula))
    assert worst < 1e-11, worst


def check_trace_part_is_annihilated():
    """A pure-trace source radiates nothing, since Lambda kills it."""
    identity = np.eye(3)
    value = np.einsum("klmn,kl,mn->", INTEGRAL, identity, identity)
    assert abs(value) < 1e-10, value


def check_raw_second_moment_differs_from_trace_free():
    """Failure mode 1: I_ij and Q_ij give the same waveform but not the same F.

    In the waveform the projector removes the trace.  In <Q''' Q'''> there is no
    projector, so the trace term survives and the two disagree.
    """
    trace_free = random_trace_free_symmetric()
    with_trace = trace_free + np.eye(3) * 1.7
    assert abs(np.einsum("ij,ij->", trace_free, trace_free)
               - np.einsum("ij,ij->", with_trace, with_trace)) > 1.0


def check_circular_flux_forms_agree():
    """F(a), F(Omega) and F(M_c) are the same expression.  circular_binary_flux.md."""
    mu, mass, sep, omega = sp.symbols("mu M a Omega", positive=True)
    flux_a = sp.Rational(32, 5) * mu ** 2 * mass ** 3 / sep ** 5
    kepler = (mass / omega ** 2) ** sp.Rational(1, 3)
    flux_omega = sp.simplify(flux_a.subs(sep, kepler))
    chirp_form = (sp.Rational(32, 5)
                  * (mu * mass ** sp.Rational(2, 3)) ** 2 * omega ** sp.Rational(10, 3))
    assert sp.simplify(flux_omega - chirp_form) == 0, sp.simplify(flux_omega)


def check_symmetric_mass_ratio_form():
    """F = (32/5) nu^2 x^5 in geometric units, with x = (M Omega)^(2/3).  B Eq. (31b)."""
    mass, omega, nu = sp.symbols("M Omega nu", positive=True)
    x = (mass * omega) ** sp.Rational(2, 3)
    blanchet = sp.Rational(32, 5) * nu ** 2 * x ** 5
    direct = sp.Rational(32, 5) * (nu * mass) ** 2 * mass ** sp.Rational(4, 3) * omega ** sp.Rational(10, 3)
    assert sp.simplify(blanchet - direct) == 0


def check_natural_luminosity_unit():
    """c^5/G = 3.63e52 W, the scale that makes a 1e-21 strain a huge power."""
    c_si = 299792458.0
    g_si = 6.67430e-11
    unit = c_si ** 5 / g_si
    assert 3.6e52 < unit < 3.7e52, unit


def check_flux_is_positive_and_scales_correctly():
    """F ~ a^-5 at fixed masses, and ~ Omega^(10/3) at fixed masses."""
    def flux_of_separation(sep):
        return (32.0 / 5.0) * 0.25 ** 2 * 1.0 ** 3 / sep ** 5

    assert flux_of_separation(1.0) > 0
    assert abs(flux_of_separation(1.0) / flux_of_separation(2.0) - 32.0) < 1e-10

    def flux_of_omega(omega):
        return (32.0 / 5.0) * 0.25 ** 2 * 1.0 ** (4.0 / 3.0) * omega ** (10.0 / 3.0)

    assert abs(flux_of_omega(2.0) / flux_of_omega(1.0) - 2.0 ** (10.0 / 3.0)) < 1e-10


CHECKS = [
    ("B Eq. (5)  Isaacson sphere integral gives the 1/5",
     check_luminosity_coefficient_is_one_fifth),
    ("B Eq. (5)  a pure-trace source radiates nothing", check_trace_part_is_annihilated),
    ("failure mode  I_ij and Q_ij give different F",
     check_raw_second_moment_differs_from_trace_free),
    ("circular  F(a), F(Omega) and the chirp-mass form agree",
     check_circular_flux_forms_agree),
    ("B Eq. (31b)  F = (32/5) nu^2 x^5", check_symmetric_mass_ratio_form),
    ("scale  c^5/G = 3.63e52 W", check_natural_luminosity_unit),
    ("scaling  F ~ a^-5 and F ~ Omega^(10/3)", check_flux_is_positive_and_scales_correctly),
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
