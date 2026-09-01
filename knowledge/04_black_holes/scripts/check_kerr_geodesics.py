"""Verify kerr_geodesics_and_the_carter_constant.md and
photon_orbits_and_the_black_hole_shadow.md.

The photon orbits are found by solving Ptilde = Ptilde' = 0 rather than transcribed,
and the Carter constant's Schwarzschild interpretation is derived.

Equation numbers refer to:
  EvdM  Ezquiaga & van de Meent (2026), NBI lecture notes, version 3 March 2026

Run: python check_kerr_geodesics.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

RADIUS, SPIN, IMPACT = sp.symbols("r a b", real=True)
POLAR, CHARGE, ANGULAR, CARTER = sp.symbols("u E L Q", real=True)


def polar_potential(rest=0):
    """Theta(u) = Q - u^2[a^2(mu-E^2)(1-u^2) + L^2 + Q].  EvdM Eq. (2.4.6)."""
    return (CARTER - POLAR ** 2 * (SPIN ** 2 * (rest - CHARGE ** 2) * (1 - POLAR ** 2)
                                   + ANGULAR ** 2 + CARTER))


def check_carter_conventions_differ():
    """K and Q differ by (L - aE)^2, and both are called the Carter constant."""
    killing = sp.symbols("K", real=True)
    carter = killing - (ANGULAR - SPIN * CHARGE) ** 2
    assert sp.simplify(killing - carter - (ANGULAR - SPIN * CHARGE) ** 2) == 0
    # they agree only when L = a E, not merely when a = 0
    assert sp.simplify((carter - killing).subs(SPIN, 0)) == -ANGULAR ** 2
    assert sp.simplify((carter - killing).subs(ANGULAR, SPIN * CHARGE)) == 0


def check_carter_is_total_angular_momentum_in_the_schwarzschild_limit():
    """At a = 0 the polar turning point gives L_total^2 = Q + L^2 exactly."""
    potential = polar_potential().subs(SPIN, 0)
    turning = sp.solve(sp.Eq(potential, 0), POLAR ** 2)
    assert len(turning) == 1, turning
    maximum = sp.simplify(turning[0])
    assert sp.simplify(maximum - CARTER / (CARTER + ANGULAR ** 2)) == 0, maximum
    # max|cos theta| = sin(iota) and cos(iota) = L/L_total give L_total^2 = Q + L^2
    inclination = sp.symbols("iota", positive=True)
    relation = sp.Eq(sp.sin(inclination) ** 2, maximum)
    cosine = sp.simplify(1 - sp.solve(relation, sp.sin(inclination) ** 2)[0])
    assert sp.simplify(cosine - ANGULAR ** 2 / (CARTER + ANGULAR ** 2)) == 0
    # so L_total^2 = L^2 / cos^2(iota) = Q + L^2
    assert sp.simplify(ANGULAR ** 2 / cosine - (CARTER + ANGULAR ** 2)) == 0


def check_orbit_classification_by_carter_sign():
    """Q = 0 equatorial, Q > 0 inclined, Q < 0 vortical.  Polar motion only."""
    # a photon, mu = 0, with small angular momentum: vortical orbits need both
    numeric = {SPIN: 0.9, CHARGE: 1.0, ANGULAR: 0.3}
    potential = polar_potential().subs(numeric)
    # Q = 0: u = 0 is the only allowed point, since Theta <= 0 elsewhere
    equatorial = polar_potential().subs({SPIN: 0.9, CHARGE: 0.95, ANGULAR: 2.0,
                                         CARTER: 0})
    assert sp.simplify(equatorial.subs(POLAR, 0)) == 0
    for sample in (0.1, 0.5, 0.9):
        assert float(equatorial.subs(POLAR, sample)) < 0, sample
    # Q > 0: the equator is allowed and there is a turning point away from it
    inclined = polar_potential().subs({SPIN: 0.9, CHARGE: 0.95, ANGULAR: 2.0,
                                       CARTER: 1.0})
    assert float(inclined.subs(POLAR, 0)) > 0
    assert float(inclined.subs(POLAR, 0.99)) < 0
    # Q < 0: the equator itself is forbidden, so the orbit stays in one hemisphere
    vortical = potential.subs(CARTER, -0.2)
    assert float(vortical.subs(POLAR, 0)) < 0
    allowed = [u for u in np.linspace(0.01, 0.99, 400)
               if float(vortical.subs(POLAR, float(u))) > 0]
    assert allowed, "a vortical orbit must have some allowed band"
    assert min(allowed) > 0.3, min(allowed)     # the band excludes the equator


def check_vortical_orbits_need_rotation():
    """Q < 0 is impossible at a = 0: every Schwarzschild geodesic is planar."""
    potential = polar_potential().subs({SPIN: 0, ANGULAR: 2.0, CHARGE: 0.95})
    negative = potential.subs(CARTER, -0.2)
    for sample in np.linspace(0.0, 0.999, 200):
        assert float(negative.subs(POLAR, float(sample))) < 0, sample


def null_potential(radius, impact, spin):
    """Ptilde = (r^2+a^2-ab)^2 - Delta (b-a)^2, with M = 1.  EvdM Eq. (2.8.2)."""
    return ((radius ** 2 + spin ** 2 - spin * impact) ** 2
            - (radius ** 2 - 2 * radius + spin ** 2) * (impact - spin) ** 2)


def check_null_problem_has_one_parameter():
    """E and L enter only through b = L/E, so null geodesics form a 1-parameter family."""
    energy, angular = sp.symbols("E L", positive=True)
    full = ((RADIUS ** 2 + SPIN ** 2) * energy - SPIN * angular) ** 2 - (
        RADIUS ** 2 - 2 * RADIUS + SPIN ** 2) * (angular - SPIN * energy) ** 2
    scaled = sp.simplify(sp.expand(full / energy ** 2).subs(angular, IMPACT * energy))
    assert not scaled.has(energy), scaled
    assert sp.simplify(scaled - null_potential(RADIUS, IMPACT, SPIN)) == 0


def photon_orbit(spin, prograde=True):
    """Circular photon orbit radius and impact parameter, with M = 1.

    Solving Ptilde = 0 for b gives b = (r^2 + a^2 + eps a sqrt(Delta))
    / (a + eps sqrt(Delta)).  That form is numerically stable as a -> 0, unlike
    the equivalent polynomial expression whose numerator and denominator both
    vanish there.
    """
    sign = -1 if prograde else 1
    radius = 2 * (1 + np.cos(2 / 3 * np.arccos(sign * spin)))
    branch = 1 if prograde else -1
    root = np.sqrt(max(radius ** 2 - 2 * radius + spin ** 2, 0.0))
    impact = ((radius ** 2 + spin ** 2 + branch * spin * root)
              / (spin + branch * root))
    return radius, impact


def check_photon_orbits_solve_both_conditions():
    """Ptilde = Ptilde' = 0 at the tabulated radii and impact parameters."""
    for spin in (0.3, 0.7, 0.9, 0.998):
        for prograde in (True, False):
            radius, impact = photon_orbit(spin, prograde)
            step = 1e-7
            value = null_potential(radius, impact, spin)
            slope = (null_potential(radius + step, impact, spin)
                     - null_potential(radius - step, impact, spin)) / (2 * step)
            assert abs(value) < 1e-10, (spin, prograde, value)
            assert abs(slope) < 1e-6, (spin, prograde, slope)


def check_schwarzschild_limit_recovers_the_single_light_ring():
    """Both branches collapse to r = 3M, |b| = 3 sqrt(3) M, the layer 04 anchor."""
    for prograde in (True, False):
        for spin in (1e-8, 1e-6, 1e-4):
            radius, impact = photon_orbit(spin, prograde)
            assert abs(radius - 3) < 1e-3, (spin, radius)
            assert abs(abs(impact) - 3 * np.sqrt(3)) < 1e-3, (spin, impact)
    assert abs(3 * np.sqrt(3) - 5.19615) < 1e-4


def check_the_split_is_asymmetric():
    """Rotation drags the prograde orbit in far more than it pushes the retrograde out."""
    _, inner_flat = photon_orbit(1e-12, True)
    _, inner_spun = photon_orbit(1.0, True)
    _, outer_spun = photon_orbit(1.0, False)
    prograde_change = inner_flat - inner_spun
    retrograde_change = abs(outer_spun) - inner_flat
    assert abs(inner_spun - 2.0) < 5e-3, inner_spun
    assert abs(outer_spun + 7.0) < 5e-3, outer_spun
    assert prograde_change > retrograde_change, (prograde_change, retrograde_change)
    assert abs(prograde_change - 3.196) < 0.01
    assert abs(retrograde_change - 1.804) < 0.01


def check_shadow_moves_more_than_it_shrinks():
    """The width changes by 13 percent over all spins; the centroid moves by 2.5 M."""
    def geometry(spin):
        _, plus = photon_orbit(spin, True)
        _, minus = photon_orbit(spin, False)
        return plus - minus, (plus + minus) / 2

    flat_width, flat_offset = geometry(1e-12)
    assert abs(flat_width - 6 * np.sqrt(3)) < 1e-4
    assert abs(flat_offset) < 1e-5                      # centred when non-rotating
    extremal_width, extremal_offset = geometry(1.0)
    assert abs(extremal_width - 9.0) < 0.01
    assert abs(extremal_offset + 2.5) < 0.01
    assert abs(1 - extremal_width / flat_width) < 0.15  # width barely changes
    assert abs(extremal_offset) > 2.0                   # the centroid moves a lot
    # the offset is monotone in spin, so it is a usable spin diagnostic
    offsets = [geometry(s)[1] for s in (0.0, 0.3, 0.7, 0.9, 1.0)]
    assert all(later < earlier for earlier, later in zip(offsets, offsets[1:]))


def check_extremal_radius_is_a_coordinate_artefact():
    """r -> M at extremality while b -> 2M stays finite and well behaved."""
    radius, impact = photon_orbit(1.0, True)
    assert abs(radius - 1.0) < 1e-9                     # meets the horizon radius
    horizon = 1 + np.sqrt(max(0.0, 1 - 1.0 ** 2))
    assert abs(radius - horizon) < 1e-9                 # coincides in coordinates
    assert abs(impact - 2.0) < 5e-3                     # but the observable does not
    # approaching extremality, b varies smoothly while r piles onto the horizon
    impacts = [photon_orbit(s, True)[1] for s in (0.99, 0.999, 0.9999)]
    assert all(2.0 < value < 2.3 for value in impacts), impacts


CHECKS = [
    ("EvdM Eq. (2.3.8)  K and Q differ by (L - aE)^2, both called Carter",
     check_carter_conventions_differ),
    ("EvdM Eq. (2.4.6)  Q + L^2 is the total angular momentum squared at a = 0",
     check_carter_is_total_angular_momentum_in_the_schwarzschild_limit),
    ("EvdM Eq. (2.4.6)  Q sorts orbits: equatorial, inclined, vortical",
     check_orbit_classification_by_carter_sign),
    ("EvdM Sec. 2.8    vortical orbits require rotation",
     check_vortical_orbits_need_rotation),
    ("EvdM Eq. (2.8.2)  E and L enter only through b: one parameter, not two",
     check_null_problem_has_one_parameter),
    ("EvdM Eq. (2.8.2)  the photon orbits solve Ptilde = Ptilde' = 0",
     check_photon_orbits_solve_both_conditions),
    ("EvdM Sec. 2.8    a -> 0 recovers r = 3M and |b| = 3 sqrt(3) M",
     check_schwarzschild_limit_recovers_the_single_light_ring),
    ("derived        the prograde branch moves 1.8x further than the retrograde",
     check_the_split_is_asymmetric),
    ("derived        the shadow moves by 2.5M and shrinks by only 13 percent",
     check_shadow_moves_more_than_it_shrinks),
    ("derived        r -> M at extremality is a coordinate artefact, b -> 2M",
     check_extremal_radius_is_a_coordinate_artefact),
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
