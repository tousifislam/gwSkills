"""Verify the claims in effective_stress_energy_tensor.md.

Equation numbers refer to:
  FH  Flanagan & Hughes, New J. Phys. 7, 204 (2005), arXiv:gr-qc/0501041v3

Run: python check_isaacson.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

T, X, Y, Z = sp.symbols("t x y z")
COORDS = (T, X, Y, Z)
ETA = sp.diag(-1, 1, 1, 1)
H0, OMEGA = sp.symbols("h0 omega", positive=True)

C_SI = 299792458.0
G_SI = 6.67430e-11


def plane_wave():
    """FH Eq. (5.39): h_xx = -h_yy = h0 cos(omega t - omega z)."""
    phase = OMEGA * T - OMEGA * Z
    h = sp.zeros(4, 4)
    h[1, 1] = H0 * sp.cos(phase)
    h[2, 2] = -H0 * sp.cos(phase)
    return h


def cycle_average(expression):
    """Average over one period in t, which is the <...> of FH Eq. (5.38)."""
    period = 2 * sp.pi / OMEGA
    return sp.simplify(sp.integrate(expression, (T, 0, period)) / period)


def isaacson_component(h, a, b):
    """T^GW,eff_ab = (1/32 pi) <grad_a h_cd grad_b h^cd>.  FH Eq. (5.38).

    In flat space the covariant derivatives are partial derivatives and indices
    are raised with eta.
    """
    inverse = ETA.inv()
    total = 0
    for c in range(4):
        for d in range(4):
            for e in range(4):
                for f in range(4):
                    total += (inverse[c, e] * inverse[d, f]
                              * sp.diff(h[c, d], COORDS[a])
                              * sp.diff(h[e, f], COORDS[b]))
    return sp.simplify(cycle_average(total) / (32 * sp.pi))


def check_cos_squared_average():
    """<cos^2> = 1/2, the factor between FH Eqs. (5.39) and (5.40)."""
    assert cycle_average(sp.cos(OMEGA * T) ** 2) == sp.Rational(1, 2)


def check_energy_density():
    """T_tt = h0^2 omega^2 / (32 pi).  FH Eq. (5.40)."""
    value = isaacson_component(plane_wave(), 0, 0)
    expected = H0 ** 2 * OMEGA ** 2 / (32 * sp.pi)
    assert sp.simplify(value - expected) == 0, f"got {value}"


def check_energy_flux_equals_energy_density():
    """T^tt = T^tz for a null wave.  FH Eq. (5.40)."""
    h = plane_wave()
    density = isaacson_component(h, 0, 0)
    # T_tz differs from T^tz by one factor of eta_tt = -1.
    flux = -isaacson_component(h, 0, 3)
    assert sp.simplify(density - flux) == 0, f"{density} vs {flux}"


def check_transverse_directions_carry_no_flux():
    h = plane_wave()
    assert sp.simplify(isaacson_component(h, 0, 1)) == 0
    assert sp.simplify(isaacson_component(h, 0, 2)) == 0


def check_flux_in_si_units():
    """T^tz = 1.5 mW m^-2 (h0/1e-22)^2 (f/1 kHz)^2.  FH Eq. (5.41)."""
    strain = 1.0e-22
    frequency = 1.0e3
    angular = 2.0 * np.pi * frequency
    flux = C_SI ** 3 * strain ** 2 * angular ** 2 / (32.0 * np.pi * G_SI)
    assert 1.0e-3 < flux < 2.0e-3, f"flux = {flux} W/m^2"
    assert abs(flux - 1.5e-3) / 1.5e-3 < 0.15, f"flux = {flux * 1e3} mW/m^2"


def check_flux_scalings():
    """Quadratic in h0 and in f, as FH Eq. (5.41) states."""
    def flux(strain, frequency):
        angular = 2.0 * np.pi * frequency
        return C_SI ** 3 * strain ** 2 * angular ** 2 / (32.0 * np.pi * G_SI)

    base = flux(1.0e-22, 1.0e3)
    assert abs(flux(2.0e-22, 1.0e3) / base - 4.0) < 1e-10
    assert abs(flux(1.0e-22, 2.0e3) / base - 4.0) < 1e-10


def check_flux_is_astronomically_large():
    """Comparable to reflected sunlight from a full moon.  FH Sec. 5.3.

    Full-moon illuminance is about 0.25 lux, which is of order 1e-3 W/m^2.
    """
    strain = 1.0e-22
    angular = 2.0 * np.pi * 1.0e3
    flux = C_SI ** 3 * strain ** 2 * angular ** 2 / (32.0 * np.pi * G_SI)
    full_moon = 1.0e-3
    assert 0.1 < flux / full_moon < 10.0, flux / full_moon


def check_first_order_average_vanishes():
    """The reason the calculation must go to second order.  FH Sec. 5.3."""
    h = plane_wave()
    for a in range(4):
        for b in range(4):
            assert cycle_average(h[a, b]) == 0


CHECKS = [
    ("Eq. (5.40)  <cos^2> = 1/2", check_cos_squared_average),
    ("Eq. (5.40)  T_tt = h0^2 omega^2 / 32 pi", check_energy_density),
    ("Eq. (5.40)  T^tt = T^tz for a null wave", check_energy_flux_equals_energy_density),
    ("Eq. (5.38)  no flux in the transverse directions",
     check_transverse_directions_carry_no_flux),
    ("Eq. (5.41)  1.5 mW m^-2 at h0 = 1e-22, f = 1 kHz", check_flux_in_si_units),
    ("Eq. (5.41)  flux is quadratic in h0 and in f", check_flux_scalings),
    ("Sec. 5.3  flux is comparable to full moonlight", check_flux_is_astronomically_large),
    ("Sec. 5.3  the first-order average vanishes", check_first_order_average_vanishes),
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
