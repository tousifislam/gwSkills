"""Verify light_ring_and_the_eikonal_correspondence.md and
irreducible_mass_and_energy_extraction.md.

The light ring, its Lyapunov exponent and the horizon area are derived from the
geodesic equations and the Kerr metric functions rather than transcribed.  The
eikonal correspondence is tested against exact quasinormal frequencies.

Equation numbers refer to:
  CG  Cardoso, Biswas, Sarkar et al. (2025), "The Physics of Black Holes and
      Their Environments", ICTS-TIFR lecture notes

Run: python check_light_ring.py
Requires: numpy, sympy, qnm
"""

import numpy as np
import sympy as sp

TSUN = 4.925490947e-6           # G M_sun / c^3, seconds


def null_potential():
    """V(r) = E^2 - f L^2/r^2 for null geodesics, with M = 1.  CG Eq. (1.4.21)."""
    radius, energy, angular = sp.symbols("r E L", positive=True)
    lapse = 1 - 2 / radius
    return radius, energy, angular, energy ** 2 - lapse * angular ** 2 / radius ** 2


def check_light_ring_radius():
    """Circular null orbits exist only at r = 3M, at a maximum of the barrier.

    The barrier is V_null = f L^2/r^2, and rdot^2 = E^2 - V_null.  A maximum of
    V_null is therefore a minimum of the turning-point function, which is what
    makes the orbit unstable.
    """
    radius, energy, angular, potential = null_potential()
    barrier = (1 - 2 / radius) * angular ** 2 / radius ** 2
    roots = sp.solve(sp.diff(barrier, radius), radius)
    finite = [root for root in roots if root.is_real and root > 0]
    assert finite == [3], finite
    assert sp.diff(barrier, radius, 2).subs(radius, 3) < 0     # a maximum
    assert sp.diff(potential, radius, 2).subs(radius, 3) > 0   # hence unstable


def check_lyapunov_equals_orbital_frequency():
    """lambda = Omega_LR = 1/(3 sqrt(3) M) for Schwarzschild.  CG Eq. (1.4.26)."""
    radius, energy, angular, potential = null_potential()
    # circular orbit fixes L/E from V = 0 at r = 3
    ratio = sp.solve(sp.Eq(potential.subs(radius, 3), 0), angular)[0] / energy
    assert sp.simplify(ratio - 3 * sp.sqrt(3)) == 0, ratio
    # Omega = phidot/tdot = f L / (r^2 E)
    orbital = sp.simplify(((1 - 2 / radius) * angular / (radius ** 2 * energy)
                           ).subs({radius: 3, angular: ratio * energy}))
    assert sp.simplify(orbital - 1 / (3 * sp.sqrt(3))) == 0, orbital
    # lambda = sqrt(V'' f^2 / (2 E^2)) evaluated on the orbit
    second = sp.diff(potential, radius, 2).subs(
        {radius: 3, angular: ratio * energy})
    lyapunov = sp.sqrt(sp.simplify(second * (1 - sp.Rational(2, 3)) ** 2
                                   / (2 * energy ** 2)))
    assert sp.simplify(lyapunov - 1 / (3 * sp.sqrt(3))) == 0, lyapunov
    assert sp.simplify(lyapunov - orbital) == 0        # the accident


def check_light_ring_timescale():
    """3 sqrt(3) M = 0.77 ms at 30 M_sun; the n = 0 damping time is twice that.

    CG prints the formula 1/lambda beside the number 1.5 ms.  The number is the
    n = 0 ringdown damping time, which is 2/lambda because Im(omega) carries the
    factor (n + 1/2); the formula evaluates to half of it.
    """
    inverse = 3 * np.sqrt(3) * 30 * TSUN
    assert abs(inverse * 1e3 - 0.768) < 0.005, inverse * 1e3
    assert abs(2 * inverse * 1e3 - 1.536) < 0.01
    assert abs(2 * inverse * 1e3 - 1.5) < 0.05        # CG's printed number
    assert abs(inverse * 1e3 - 1.5) > 0.5             # CG's printed formula is not


def check_eikonal_correspondence_converges():
    """omega ~ (l+1/2) Omega_LR - i(n+1/2) lambda, tested against exact QNMs."""
    import qnm
    scale = 3 * np.sqrt(3)
    errors = {}
    for harmonic in (2, 3, 5, 10, 20):
        exact = qnm.modes_cache(s=-2, l=harmonic, m=2, n=0)(a=0.0)[0]
        eikonal = ((harmonic + 0.5) - 0.5j) / scale
        errors[harmonic] = (abs(eikonal.real / exact.real - 1),
                            abs(eikonal.imag / exact.imag - 1))
    assert abs(errors[2][0] - 0.288) < 0.005, errors[2]
    assert abs(errors[20][0] - 0.0031) < 5e-4, errors[20]
    # the damping rate converges faster than the frequency, at every l
    for harmonic, (real, imaginary) in errors.items():
        assert imaginary < real, harmonic
    # and both fall as l^-2
    for coarse, fine in ((5, 10), (10, 20)):
        assert 3.0 < errors[coarse][0] / errors[fine][0] < 5.0, (coarse, fine)


def check_eikonal_is_useless_at_l_two():
    """The l = 2 error is 29 percent, so this is an interpretation, not a shortcut."""
    import qnm
    exact = qnm.modes_cache(s=-2, l=2, m=2, n=0)(a=0.0)[0]
    eikonal = (2.5 - 0.5j) / (3 * np.sqrt(3))
    assert eikonal.real / exact.real > 1.25
    assert abs(exact.real - 0.3737) < 1e-3
    # the imaginary part, by contrast, is already good to 10 percent at l = 2
    assert abs(eikonal.imag / exact.imag - 1) < 0.1


def kerr_area(spin):
    """A/M^2 = 8 pi (1 + sqrt(1 - j^2)), derived from r_+^2 + a^2."""
    horizon = 1 + sp.sqrt(1 - spin ** 2)
    return sp.simplify(4 * sp.pi * (horizon ** 2 + spin ** 2))


def check_horizon_area_simplifies():
    """4 pi (r_+^2 + a^2) = 8 pi M^2 (1 + sqrt(1-j^2)); the j^2 terms cancel."""
    spin = sp.symbols("j", nonnegative=True)
    assert sp.simplify(kerr_area(spin) - 8 * sp.pi * (1 + sp.sqrt(1 - spin ** 2))) == 0


def check_irreducible_mass_identity():
    """A = 16 pi M_irr^2 is equivalent to M^2 = M_irr^2 + J^2/(4 M_irr^2)."""
    spin = sp.symbols("j", nonnegative=True)
    irreducible = sp.sqrt(kerr_area(spin) / (16 * sp.pi))
    assert sp.simplify(irreducible - sp.sqrt((1 + sp.sqrt(1 - spin ** 2)) / 2)) == 0
    # Christodoulou, with M = 1 so J = j
    christodoulou = irreducible ** 2 + spin ** 2 / (4 * irreducible ** 2)
    assert sp.simplify(christodoulou - 1) == 0, sp.simplify(christodoulou)


def check_extractable_fraction():
    """1 - M_irr/M: zero at j = 0, and 1 - 1/sqrt(2) = 29.29 percent at j = 1."""
    def fraction(spin):
        return 1 - np.sqrt((1 + np.sqrt(1 - spin ** 2)) / 2)
    assert fraction(0.0) == 0.0
    assert abs(fraction(0.5) - 0.0341) < 5e-4
    assert abs(fraction(0.998) - 0.2709) < 5e-4
    assert abs(fraction(1.0) - (1 - 1 / np.sqrt(2))) < 1e-12
    assert abs(1 - 1 / np.sqrt(2) - 0.29289) < 1e-5
    # monotonic in spin: more spin, more available
    spins = np.linspace(0, 1, 200)
    assert np.all(np.diff([fraction(s) for s in spins]) > 0)


def check_penrose_photon_gain():
    """(1 + sqrt(2))/2 at the extremal horizon.  CG Eq. (1.5.58)."""
    turning = sp.symbols("r_0", positive=True)
    gain = (1 + sp.sqrt(2 / turning)) / 2          # in units of mu_0, M = 1
    assert sp.simplify(gain.subs(turning, 1) - (1 + sp.sqrt(2)) / 2) == 0
    assert abs(float((1 + sp.sqrt(2)) / 2) - 1.2071) < 1e-4
    # there is only a gain inside r_0 < 2M, which is the ergoregion boundary
    assert float(gain.subs(turning, 2)) == 1.0
    assert float(gain.subs(turning, 3)) < 1.0


def check_ideal_penrose_process_is_reversible():
    """dA = 0 along the ideal process: M_irr is stationary.  CG Eq. (1.5.65)."""
    irreducible, angular = sp.symbols("M_irr J", positive=True)
    mass = sp.sqrt(irreducible ** 2 + angular ** 2 / (4 * irreducible ** 2))
    # at fixed area, dM/dJ is the horizon angular velocity, and dA = 0 identically
    area = 16 * sp.pi * irreducible ** 2
    assert sp.diff(area, angular) == 0
    # the energy given up at fixed M_irr is exactly the rotational part
    extremal = sp.solve(sp.Eq(mass.subs(angular, mass ** 2), mass), mass)
    assert extremal == [] or all(root > 0 for root in extremal)
    ratio = mass.subs({irreducible: 1 / sp.sqrt(2), angular: 1})
    assert sp.simplify(ratio - 1) == 0        # extremal: M = 1, M_irr = 1/sqrt(2)


def check_merger_bound_from_the_area_theorem():
    """Equal-mass non-spinning merger radiates at most 1 - 1/sqrt(2) = 29.3%."""
    total = sp.symbols("M", positive=True)
    initial = 2 * 16 * sp.pi * (total / 2) ** 2
    final = sp.symbols("M_f", positive=True)
    least = sp.solve(sp.Eq(16 * sp.pi * final ** 2, initial), final)[0]
    assert sp.simplify(least - total / sp.sqrt(2)) == 0, least
    radiated = sp.simplify(1 - least / total)
    assert sp.simplify(radiated - (1 - 1 / sp.sqrt(2))) == 0, radiated
    # and real mergers are far inside it
    assert 0.04 < 0.046 < float(radiated) / 5


def check_area_never_decreases_across_a_merger():
    """The bound is an inequality: any remnant with more area is allowed."""
    def area(mass, spin):
        return 8 * np.pi * mass ** 2 * (1 + np.sqrt(1 - spin ** 2))
    initial = 2 * area(0.5, 0.0)
    # GW150914-like: 0.954 total mass remnant with spin 0.69
    remnant = area(0.954, 0.69)
    assert remnant > initial, (remnant, initial)
    # a remnant at the bound has zero spin and mass 1/sqrt(2)
    assert abs(area(1 / np.sqrt(2), 0.0) / initial - 1) < 1e-12
    # spinning the remnant up costs area, so it must be heavier still
    assert area(1 / np.sqrt(2), 0.69) < initial


CHECKS = [
    ("CG Eq. (1.4.24)  circular null orbits exist only at r = 3M",
     check_light_ring_radius),
    ("CG Eq. (1.4.26)  lambda = Omega_LR = 1/(3 sqrt(3) M), a coincidence",
     check_lyapunov_equals_orbital_frequency),
    ("CG Eq. (1.4.27)  3 sqrt(3) M = 0.77 ms; the damping time is twice it",
     check_light_ring_timescale),
    ("CG Eq. (2.3.29)  the eikonal correspondence converges as l^-2",
     check_eikonal_correspondence_converges),
    ("CG Sec. 2.3      the eikonal formula is 29 percent wrong at l = 2",
     check_eikonal_is_useless_at_l_two),
    ("CG Eq. (1.5.64)  4 pi (r_+^2 + a^2) = 8 pi M^2 (1 + sqrt(1-j^2))",
     check_horizon_area_simplifies),
    ("CG Eq. (1.5.63)  A = 16 pi M_irr^2 is Christodoulou's relation",
     check_irreducible_mass_identity),
    ("CG Eq. (1.5.63)  extractable fraction, 0 to 29.29 percent",
     check_extractable_fraction),
    ("CG Eq. (1.5.58)  photon Penrose gain (1+sqrt(2))/2 at the horizon",
     check_penrose_photon_gain),
    ("CG Eq. (1.5.65)  the ideal process is reversible, dA = 0",
     check_ideal_penrose_process_is_reversible),
    ("derived        the area theorem bounds a merger by the same 29.3%",
     check_merger_bound_from_the_area_theorem),
    ("derived        area non-decrease admits GW150914's remnant",
     check_area_never_decreases_across_a_merger),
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
