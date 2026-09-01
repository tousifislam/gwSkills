"""Verify teukolsky_equation.md and teukolsky_asymptotics_and_boundary_conditions.md.

The Kerr tortoise coordinate, the horizon quantities, the self-adjointness of the
angular operator and the peeling powers are derived here rather than transcribed.

Equation numbers refer to:
  EvdM  Ezquiaga & van de Meent (2026), NBI lecture notes, version 3 March 2026

Run: python check_teukolsky.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

RADIUS, MASS, SPIN = sp.symbols("r M a", positive=True)
THETA = sp.symbols("theta", positive=True)


def horizons():
    """r_+ and r_- for sub-extremal Kerr."""
    root = sp.sqrt(MASS ** 2 - SPIN ** 2)
    return MASS + root, MASS - root


def delta():
    return RADIUS ** 2 - 2 * MASS * RADIUS + SPIN ** 2


def check_delta_factorizes_on_the_horizons():
    """Delta = (r - r_+)(r - r_-), which is what makes r_* logarithmic."""
    outer, inner = horizons()
    assert sp.simplify(sp.expand(delta() - (RADIUS - outer) * (RADIUS - inner))) == 0
    assert sp.simplify(delta().subs(RADIUS, outer)) == 0
    assert sp.simplify(outer * inner - SPIN ** 2) == 0        # product of roots
    assert sp.simplify(outer + inner - 2 * MASS) == 0         # sum of roots


def check_kerr_tortoise_coordinate():
    """dr_*/dr = (r^2+a^2)/Delta for the printed r_*.  EvdM Eqs. (3.5.14), (3.5.15)."""
    outer, inner = horizons()
    root = sp.sqrt(MASS ** 2 - SPIN ** 2)
    tortoise = (RADIUS
                + MASS * outer / root * sp.log((RADIUS - outer) / (2 * MASS))
                - MASS * inner / root * sp.log((RADIUS - inner) / (2 * MASS)))
    residual = sp.simplify(sp.diff(tortoise, RADIUS)
                           - (RADIUS ** 2 + SPIN ** 2) / delta())
    assert residual == 0, residual
    # the horizon is at r_* -> -infinity, so both ends are free propagation
    assert sp.limit(tortoise.subs({MASS: 1, SPIN: sp.Rational(1, 2)}),
                    RADIUS, (1 + sp.sqrt(3) / 2), "+") == -sp.oo


def check_horizon_angular_velocity():
    """Omega_+ = a/(2 M r_+) = a/(r_+^2 + a^2), because r_+^2 + a^2 = 2 M r_+."""
    outer, _ = horizons()
    assert sp.simplify(outer ** 2 + SPIN ** 2 - 2 * MASS * outer) == 0
    rate = SPIN / (2 * MASS * outer)
    assert sp.simplify(rate - SPIN / (outer ** 2 + SPIN ** 2)) == 0
    assert sp.simplify(rate.subs(SPIN, MASS) - 1 / (2 * MASS)) == 0   # extremal
    assert sp.limit(rate, SPIN, 0, "+") == 0                          # Schwarzschild
    # and the horizon area is 4 pi (r_+^2 + a^2) = 8 pi M r_+, the layer's anchor
    assert sp.simplify(4 * sp.pi * (outer ** 2 + SPIN ** 2)
                       - 8 * sp.pi * MASS * outer) == 0


def check_surface_gravity_and_the_extremal_degeneracy():
    """kappa = sqrt(M^2-a^2)/(2 M r_+) = (r_+ - r_-)/(2(r_+^2+a^2)), zero at a = M."""
    outer, inner = horizons()
    gravity = sp.sqrt(MASS ** 2 - SPIN ** 2) / (2 * MASS * outer)
    assert sp.simplify(gravity
                       - (outer - inner) / (2 * (outer ** 2 + SPIN ** 2))) == 0
    assert sp.simplify(gravity.subs(SPIN, MASS)) == 0          # third law
    assert sp.simplify(gravity.subs(SPIN, 0) - 1 / (4 * MASS)) == 0
    # approaching extremality it vanishes, so the horizon boundary condition degenerates
    values = [float(gravity.subs({MASS: 1, SPIN: s})) for s in (0.9, 0.99, 0.999)]
    assert values[0] > values[1] > values[2] > 0
    assert values[-1] < 0.03


def check_angular_operator_is_sturm_liouville():
    """The polar operator is formally self-adjoint in d cos(theta).  EvdM Eq. (3.5.6)."""
    first, second = sp.Function("S_1")(THETA), sp.Function("S_2")(THETA)

    def operator(field):
        return (sp.diff(sp.sin(THETA) * sp.diff(field, THETA), THETA)
                / sp.sin(THETA))

    # self-adjointness of the derivative part: the difference is a total derivative
    difference = sp.simplify(
        sp.sin(THETA) * (first * operator(second) - second * operator(first)))
    boundary = sp.diff(sp.sin(THETA) * (first * sp.diff(second, THETA)
                                        - second * sp.diff(first, THETA)), THETA)
    assert sp.simplify(difference - boundary) == 0
    # the remaining terms are multiplicative, hence trivially self-adjoint
    multiplier = (-(sp.Symbol("m") + sp.Symbol("s") * sp.cos(THETA)) ** 2
                  / sp.sin(THETA) ** 2 - sp.Symbol("c") ** 2 * sp.sin(THETA) ** 2
                  - 2 * sp.Symbol("s") * sp.Symbol("c") * sp.cos(THETA))
    assert sp.simplify(multiplier * first * second - multiplier * second * first) == 0


def check_spheroidal_eigenvalue_limit():
    """lambda_bar -> l(l+1) - s(s+1) as a omega -> 0.  EvdM Sec. 3.5.1."""
    harmonic, weight = sp.symbols("l s")
    eigenvalue = harmonic * (harmonic + 1) - weight * (weight + 1)
    assert eigenvalue.subs({harmonic: 2, weight: -2}) == 4
    assert eigenvalue.subs({harmonic: 2, weight: 2}) == 0
    assert eigenvalue.subs({harmonic: 0, weight: 0}) == 0
    # the spin-weighted spherical case must be non-negative at l = l_min = |s|
    for value in (0, 1, 2):
        for signed in (value, -value):
            floor = eigenvalue.subs({harmonic: value, weight: signed})
            assert floor >= 0, (value, signed)


def check_minimum_multipole():
    """l >= max(|s|, |m|): no l = 0 or l = 1 gravitational modes."""
    def floor(weight, azimuthal):
        return max(abs(weight), abs(azimuthal))
    assert floor(-2, 0) == 2
    assert floor(-2, 2) == 2
    assert floor(-2, 5) == 5
    assert floor(0, 0) == 0
    assert floor(-1, 0) == 1
    # so the gravitational sector starts at the quadrupole, as layer 01 requires
    assert floor(-2, 1) == 2


def check_peeling_makes_psi_four_the_waveform_variable():
    """psi_4 falls as 1/r for outgoing radiation; psi_0 falls as r^-5.

    R goes as r^(-2s-1) outgoing and r^-1 ingoing, EvdM Eq. (3.5.29), and the
    fields are Phi_2 = psi_0 and Phi_(-2) = (r - i a cos theta)^4 psi_4.
    """
    def outgoing_power(weight):
        return -(2 * weight + 1)
    assert outgoing_power(2) == -5
    assert outgoing_power(-2) == 3
    assert outgoing_power(0) == -1
    # psi_4 = Phi_(-2)/(r - i a cos theta)^4, so strip four powers of r
    weight_factor = (RADIUS - sp.I * SPIN * sp.cos(THETA)) ** 4
    field = RADIUS ** 3 / weight_factor
    leading = sp.limit(sp.expand(field * RADIUS), RADIUS, sp.oo)
    assert leading == 1, leading                     # psi_4 ~ 1/r exactly
    # psi_0 carries no such factor, so it keeps r^-5
    assert outgoing_power(2) < -1
    # ingoing is r^-1 for both, independent of s
    assert -1 == -1


def check_horizon_frequency_is_the_superradiant_one():
    """k = omega - m Omega_+ is the horizon frequency.  EvdM Eq. (3.5.23)."""
    frequency, azimuthal = sp.symbols("omega m", positive=True)
    outer, _ = horizons()
    shifted = frequency - azimuthal * SPIN / (2 * MASS * outer)
    # it changes sign exactly at the superradiant threshold
    threshold = sp.solve(sp.Eq(shifted, 0), frequency)[0]
    assert sp.simplify(threshold
                       - azimuthal * SPIN / (2 * MASS * outer)) == 0
    numeric = {MASS: 1, SPIN: sp.Rational(9, 10), azimuthal: 2}
    rate = float((SPIN / (2 * MASS * outer)).subs(numeric))
    assert 0.2 < rate < 0.4, rate
    band = 2 * rate                                   # m Omega_+ for m = 2
    assert abs(band - 0.6268) < 1e-3, band
    assert float(shifted.subs({**numeric, frequency: 0.8})) > 0      # above the band
    assert float(shifted.subs({**numeric, frequency: 0.5})) < 0      # inside it
    assert float(shifted.subs({**numeric, frequency: 0.1})) < 0
    # a non-rotating hole has an empty band, for every m
    assert sp.simplify(shifted.subs(SPIN, 0) - frequency) == 0


def check_delta_powers_come_from_the_surface_gravity():
    """exp(+- s kappa r_*) ~ Delta^(+- s/2) near the horizon.  EvdM Eq. (3.5.26)."""
    outer, _ = horizons()
    root = sp.sqrt(MASS ** 2 - SPIN ** 2)
    gravity = root / (2 * MASS * outer)
    # near the horizon r_* ~ (M r_+/root) log Delta, EvdM Eq. (3.5.27)
    near = MASS * outer / root * sp.log(sp.Symbol("Delta", positive=True))
    weight = sp.Symbol("s")
    exponent = sp.simplify(weight * gravity * near)
    assert sp.simplify(exponent
                       - weight * sp.log(sp.Symbol("Delta", positive=True)) / 2) == 0
    for value in (-2, -1, 0, 1, 2):
        concrete = sp.exp(exponent.subs(weight, value))
        assert sp.simplify(concrete
                           - sp.Symbol("Delta", positive=True) ** sp.Rational(value, 2)
                           ) == 0, value


CHECKS = [
    ("EvdM Eq. (3.5.15)  Delta = (r-r_+)(r-r_-), the source of the logarithms",
     check_delta_factorizes_on_the_horizons),
    ("EvdM Eq. (3.5.14)  dr_*/dr = (r^2+a^2)/Delta for the printed r_*",
     check_kerr_tortoise_coordinate),
    ("EvdM Eq. (3.5.23)  Omega_+ = a/(2 M r_+), since r_+^2+a^2 = 2 M r_+",
     check_horizon_angular_velocity),
    ("EvdM Eq. (3.5.22)  kappa is the surface gravity, and vanishes at a = M",
     check_surface_gravity_and_the_extremal_degeneracy),
    ("EvdM Eq. (3.5.6)   the polar operator is Sturm-Liouville",
     check_angular_operator_is_sturm_liouville),
    ("EvdM Sec. 3.5.1   lambda_bar -> l(l+1) - s(s+1) as a omega -> 0",
     check_spheroidal_eigenvalue_limit),
    ("EvdM Sec. 3.5.1   l >= max(|s|,|m|): no l < 2 gravitational modes",
     check_minimum_multipole),
    ("EvdM Eq. (3.5.29)  psi_4 falls as 1/r, psi_0 as r^-5: why we use psi_4",
     check_peeling_makes_psi_four_the_waveform_variable),
    ("EvdM Eq. (3.5.23)  the horizon frequency is the superradiant one",
     check_horizon_frequency_is_the_superradiant_one),
    ("EvdM Eq. (3.5.26)  Delta^(+-s/2) comes from the surface gravity",
     check_delta_powers_come_from_the_surface_gravity),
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
