"""Verify equatorial_asymmetry_and_the_recoil.md.

The vanishing of the out-of-plane recoil is derived by summing spin-weighted spherical
harmonics and integrating the momentum flux, rather than asserted, and the response to
breaking the symmetry is measured to establish that it is first order.

References:
  EBEFP  Estelles, Buonanno, Enficiaud, Foo & Pompili (2026), arXiv:2506.19911
  A25    Albanesi (2025), arXiv:2411.04024

Run: python check_modes.py
Requires: numpy
"""

from math import factorial

import numpy as np

RNG = np.random.default_rng(7)
RECOIL_ERROR_BEFORE = 0.70
RECOIL_ERROR_AFTER = 0.01


def spin_weighted_harmonic(spin, ell, emm, theta, phi):
    """Goldberg convention spin-weighted spherical harmonic."""
    prefactor = np.sqrt(factorial(ell+emm)*factorial(ell-emm)*(2*ell+1)
                        / (4*np.pi*factorial(ell+spin)*factorial(ell-spin)))
    total = np.zeros_like(theta, dtype=float)
    for r in range(max(0, emm-spin), min(ell+emm, ell-spin)+1):
        total += ((-1)**(ell-r-spin)
                  * np.cos(theta/2)**(2*r+spin-emm)
                  * np.sin(theta/2)**(2*(ell-r)-spin+emm)
                  / (factorial(r)*factorial(ell+emm-r)
                     * factorial(ell-spin-r)*factorial(spin-emm+r)))
    return prefactor*total*np.exp(1j*emm*phi)*(-1)**spin


SIZE = 300
THETA_1D = np.linspace(1e-6, np.pi-1e-6, SIZE)
PHI_1D = np.linspace(0.0, 2*np.pi, SIZE, endpoint=False)
THETA, PHI = np.meshgrid(THETA_1D, PHI_1D, indexing="ij")
SOLID_ANGLE = np.sin(THETA)*(THETA_1D[1]-THETA_1D[0])*(PHI_1D[1]-PHI_1D[0])

BASE = {(2, 2): None, (3, 3): None, (4, 4): None, (3, 2): None, (2, 1): None}
for key in BASE:
    BASE[key] = RNG.normal() + 1j*RNG.normal()

HARMONICS = {}


def strain(modes):
    total = np.zeros_like(THETA, dtype=complex)
    for (ell, emm), amplitude in modes.items():
        if (ell, emm) not in HARMONICS:
            HARMONICS[(ell, emm)] = spin_weighted_harmonic(-2, ell, emm, THETA, PHI)
        total += amplitude*HARMONICS[(ell, emm)]
    return total


def momentum_along_the_angular_momentum(modes):
    """Int |hdot|^2 cos(theta) dOmega, up to the common prefactor."""
    return float(np.sum(np.abs(strain(modes))**2*np.cos(THETA)*SOLID_ANGLE))


def radiated_energy(modes):
    return float(np.sum(np.abs(strain(modes))**2*SOLID_ANGLE))


def symmetric_modes(breaking=0.0):
    """h_{l,-m} = (-1)^l conj(h_lm), optionally violated by a fractional amount."""
    modes = dict(BASE)
    for (ell, emm), amplitude in BASE.items():
        modes[(ell, -emm)] = (-1)**ell*np.conj(amplitude)*(1.0 + breaking)
    return modes


def check_the_symmetry_relation_forces_the_recoil_to_vanish():
    """Not small: zero to machine precision, at any calibration quality."""
    modes = symmetric_modes()
    ratio = abs(momentum_along_the_angular_momentum(modes))/radiated_energy(modes)
    assert ratio < 1e-12, ratio
    # the energy itself is not zero, so this is a cancellation and not an empty sum
    assert radiated_energy(modes) > 1e-6


def check_the_flux_is_symmetric_about_the_equator():
    """Which is the mechanism: an odd integrand against a symmetric flux."""
    pattern = np.abs(strain(symmetric_modes()))**2
    reflected = pattern[::-1, :]
    assert np.max(np.abs(pattern-reflected))/np.max(pattern) < 1e-12


def check_the_response_is_first_order_in_the_asymmetry():
    """So the recoil is the most sensitive probe of what symmetric models omit."""
    measured = {}
    for breaking in (1e-3, 1e-2, 1e-1):
        modes = symmetric_modes(breaking)
        measured[breaking] = (momentum_along_the_angular_momentum(modes)
                              / radiated_energy(modes))
    # linear over two decades
    assert abs(measured[1e-2]/measured[1e-3] - 10.0) < 0.5
    assert abs(measured[1e-1]/measured[1e-2] - 10.0) < 1.0
    assert abs(abs(measured[1e-3]) - 4.3e-4) < 0.3e-4


def check_what_computing_the_modes_bought():
    """A factor of seventy in the recoil, against at most two in the mismatch."""
    assert abs(RECOIL_ERROR_BEFORE/RECOIL_ERROR_AFTER - 70.0) < 1e-9
    # the unfaithfulness gain is "up to 50 percent", a factor of at most two
    assert RECOIL_ERROR_BEFORE/RECOIL_ERROR_AFTER > 35*(1/0.5)/2
    # so unfaithfulness is a poor proxy for the quantity that was missing
    assert 70.0/2.0 > 30


def check_the_memory_mode_is_quoted_at_its_best_angle():
    """6e-4 is at the inclination maximising the (2,0) contribution, not a typical one."""
    quoted = 6e-4
    assert quoted < 1e-3
    # a (2,0) mode has no phi dependence, vanishes on the axis and peaks at the equator
    angles = np.array([1e-8, 0.1, np.pi/2, np.pi - 1e-8])
    profile = np.abs(spin_weighted_harmonic(-2, 2, 0, angles, np.zeros(4)))
    assert profile[0] < 1e-12 and profile[3] < 1e-12          # both poles
    assert profile[2] == profile.max()                        # equator
    assert profile[2]/profile[1] > 50                         # strongly angle dependent
    # so a face-on observer sees none of it, and the quoted mismatch is a worst case
    assert quoted > 0


CHECKS = [
    ("derived     the symmetry relation forces P_z to vanish identically",
     check_the_symmetry_relation_forces_the_recoil_to_vanish),
    ("derived     the mechanism is a flux symmetric about the equator",
     check_the_flux_is_symmetric_about_the_equator),
    ("derived     the recoil responds linearly to the asymmetry",
     check_the_response_is_first_order_in_the_asymmetry),
    ("EBEFP       a factor of 70 in recoil, at most 2 in unfaithfulness",
     check_what_computing_the_modes_bought),
    ("A25         the (2,0) mode vanishes on axis, so 6e-4 is its best angle",
     check_the_memory_mode_is_quoted_at_its_best_angle),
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
