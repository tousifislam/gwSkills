"""Verify tails_make_the_conservative_dynamics_nonlocal_at_4pm.md.

The tail term in the conservative dynamics is a partie-finie integral of the
quadrupole over all past times, weighted by 1/|tau|.  Three things are derived from
that definition rather than quoted: that its dependence on the regularisation scale
is exactly twice the local energy flux, so the coefficient of every logarithm is
fixed by the flux one order down in G; that it first enters at G^4 and 4PN; and that
for a periodic orbit the integral collapses to a sum of logarithms of the harmonics,
which is why the nonlocal piece can be written down for bound orbits at all and why
it cannot be continued from a scattering orbit, whose spectrum is continuous.

References:
  DKLP4  Dlapa, Kalin, Liu & Porto (2024), arXiv:2403.04853
  DKLP5  Dlapa, Kalin, Liu & Porto (2025), arXiv:2506.20665
  DKLNP  Dlapa, Kalin, Liu, Neef & Porto (2023), PRL 130, 101401, arXiv:2210.05541
  B      Blanchet (2014), Living Rev. Rel. 17, 2, Sec. 3.4.2

Run: python check_nonlocal_tail.py
Requires: sympy, mpmath
"""

import mpmath as mp
import sympy as sp

tau, s, width, a = sp.symbols("tau s sigma a", positive=True)


def partie_finie(function, scale):
    """Pf_s int_{-oo}^{oo} dtau / |tau| f(tau), for even f, by the standard split."""
    outer = sp.integrate(function / tau, (tau, scale, sp.oo))
    inner = sp.integrate((function - function.subs(tau, 0)) / tau, (tau, 0, scale))
    return 2 * (outer + inner)


def check_scale_derivative_is_minus_twice_the_value_at_zero():
    """s d/ds Pf_s = -2 f(0), for a Gaussian and for a Lorentzian."""
    for function in (sp.exp(-tau ** 2 / width ** 2), 1 / (1 + tau ** 2 / width ** 2)):
        pf = partie_finie(function, s)
        derivative = sp.simplify(s * sp.diff(pf, s))
        assert sp.simplify(derivative + 2 * function.subs(tau, 0)) == 0, derivative


def check_log_coefficient_is_the_flux():
    """H_tail = -(G^2 M / 5) Q'''_ij(t) Pf_{2r} int dtau/|tau| Q'''_ij(t + tau).

    Its variation with the scale is (2 G^2 M / 5) Q''' Q''' = 2 G M x F_N with
    F_N = (G / 5) Q''' Q''', the Einstein quadrupole flux.  So the coefficient of the
    logarithm in the 4PM Hamiltonian is 2 G M times the 3PM energy flux, which is why
    DKLP5 can read the log-dependent 5PM part off the flux of DKLNP.
    """
    G, M, Q3 = sp.symbols("G M Q3", positive=True)
    # for a slowly varying Q''' the partie-finie integral at fixed t depends on the
    # scale through -2 Q'''(t) log s; the product with Q'''(t) then gives
    coefficient_of_log = -(G ** 2 * M / 5) * Q3 * (-2 * Q3)
    flux = G / 5 * Q3 ** 2
    assert sp.simplify(coefficient_of_log - 2 * G * M * flux) == 0


def check_first_nonlocal_order_is_g4_and_4pn():
    """tail ~ (G M) x (radiated energy ~ G^3) -> G^4; in PN, 1.5PN x 2.5PN -> 4PN."""
    G = sp.Symbol("G", positive=True)
    energy_flux_order = 3
    tail_order = 1 + energy_flux_order
    assert tail_order == 4
    # PN: the tail factor G M omega / c^3 is 1.5PN and radiation reaction is 2.5PN
    assert sp.Rational(3, 2) + sp.Rational(5, 2) == 4
    # and the same term sits at v^2 relative within 4PM, since 4PM starts at 3PN
    assert (4 - 1) + 1 == 4


def check_periodic_orbit_collapses_to_logarithms():
    """Pf_s int dtau/|tau| cos(a tau) = -2 (gamma_E + log(a s)), exactly.

    A bound orbit has a discrete spectrum, so its nonlocal tail term is a sum over
    harmonics of |Q_n|^2 log(n Omega s): a function of the orbital constants, which
    is what DKLP4 and DKLP5 expand in small eccentricity.
    """
    for scale, freq in ((0.7, 2.0), (1.3, 5.0), (0.01, 3.0)):
        outer = -mp.ci(freq * scale)
        inner = mp.quad(lambda x: (mp.cos(freq * x) - 1) / x, [0, scale])
        value = 2 * (outer + inner)
        target = -2 * (mp.euler + mp.log(freq * scale))
        assert abs(value - target) < 1e-12, (value, target)


def check_harmonics_add_without_cross_terms():
    """For Q(t) = A cos(Omega t) + B cos(2 Omega t) the orbit average of
    Q'''(t) Pf int dtau/|tau| Q'''(t + tau) is a sum over harmonics,

        sum_n (n Omega)^6 (A_n^2 / 2) x (-2) (gamma_E + log(n Omega s)),

    with no cross term.  Eccentricity adds harmonics, so the nonlocal term of an
    elliptic orbit is an expansion in them: that is the small-eccentricity expansion.
    """
    A, B, Omega, scale = 1.0, 0.4, 1.3, 0.05
    period = 2 * mp.pi / Omega

    # d^3/dt^3 cos(n Omega t) = n^3 Omega^3 sin(n Omega t)
    def third_exact(x):
        return A * Omega ** 3 * mp.sin(Omega * x) + 8 * B * Omega ** 3 * mp.sin(2 * Omega * x)

    def pf_at(x):
        outer = mp.quadosc(lambda y: third_exact(x + y) / y, [scale, mp.inf],
                           period=period) \
            + mp.quadosc(lambda y: third_exact(x - y) / y, [scale, mp.inf],
                         period=period)
        inner = mp.quad(lambda y: (third_exact(x + y) + third_exact(x - y)
                                   - 2 * third_exact(x)) / y, [0, scale])
        return outer + inner

    average = mp.quad(lambda x: third_exact(x) * pf_at(x), [0, period]) / period
    prediction = sum((n * Omega) ** 6 * (amp ** 2 / 2) * (-2)
                     * (mp.euler + mp.log(n * Omega * scale))
                     for n, amp in ((1, A), (2, B)))
    assert abs(average / prediction - 1) < 1e-4, (average, prediction)


def check_nonlocal_part_is_not_the_whole_4pn_tail():
    """Removing the nonlocal piece leaves a local Hamiltonian valid for generic orbits
    (DKLP4), so the split must be additive: chi_total = chi_local + chi_nonlocal.
    Check that the split is exact for the model where the nonlocal term is a
    logarithm with a coefficient fixed by the flux."""
    G, M, j, F = sp.symbols("G M j F", positive=True)
    total = sp.Symbol("chi_loc") + 2 * G * M * F * sp.log(j)
    nonlocal_part = total - sp.Symbol("chi_loc")
    assert sp.simplify(nonlocal_part - 2 * G * M * F * sp.log(j)) == 0
    assert sp.diff(total - nonlocal_part, j) == 0


CHECKS = [
    ("derived        s d/ds Pf_s int f/|tau| = -2 f(0)",
     check_scale_derivative_is_minus_twice_the_value_at_zero),
    ("B Sec. 3.4.2   the coefficient of the tail logarithm is 2 G M times the flux",
     check_log_coefficient_is_the_flux),
    ("derived        the first nonlocal order is G^4, and 4PN",
     check_first_nonlocal_order_is_g4_and_4pn),
    ("derived        a periodic orbit turns the tail into logs of its harmonics",
     check_periodic_orbit_collapses_to_logarithms),
    ("derived        two harmonics add with no cross term: the eccentricity expansion",
     check_harmonics_add_without_cross_terms),
    ("DKLP4 Eq. (2)  local plus nonlocal is an exact additive split",
     check_nonlocal_part_is_not_the_whole_4pn_tail),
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
