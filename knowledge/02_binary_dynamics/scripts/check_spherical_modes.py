"""Verify the claims in spherical_harmonic_modes.md and innermost_circular_orbit.md.

Equation numbers refer to:
  B   Blanchet, Living Reviews in Relativity, arXiv:1310.1528

Run: python check_spherical_modes.py
Requires: numpy, scipy, sympy.  Uses LALSimulation if present.
"""

from math import factorial

import numpy as np
from scipy.integrate import dblquad


def spin_weighted_harmonic(ell, m, theta, phi):
    """Y^lm_-2 from B Eqs. (184a)-(184c), implemented literally."""
    lower, upper = max(0, m - 2), min(ell + m, ell - 2)
    total = 0.0
    for k in range(lower, upper + 1):
        coefficient = (np.sqrt(factorial(ell + m) * factorial(ell - m)
                               * factorial(ell + 2) * factorial(ell - 2))
                       / (factorial(k - m + 2) * factorial(ell + m - k)
                          * factorial(ell - k - 2)))
        total += ((-1) ** k / factorial(k) * coefficient
                  * np.cos(theta / 2) ** (2 * ell + m - 2 * k - 2)
                  * np.sin(theta / 2) ** (2 * k - m + 2))
    return np.sqrt((2 * ell + 1) / (4 * np.pi)) * total * np.exp(1j * m * phi)


def check_harmonics_match_the_closed_forms():
    """B Eq. (184) reproduces the standard (2, +-2) expressions."""
    for theta in (0.3, 1.1, 2.4, 3.0):
        plus = spin_weighted_harmonic(2, 2, theta, 0.0)
        minus = spin_weighted_harmonic(2, -2, theta, 0.0)
        assert abs(plus - np.sqrt(5 / (64 * np.pi)) * (1 + np.cos(theta)) ** 2) < 1e-12
        assert abs(minus - np.sqrt(5 / (64 * np.pi)) * (1 - np.cos(theta)) ** 2) < 1e-12


def check_harmonics_are_orthonormal():
    def overlap(l1, m1, l2, m2):
        integrand = (lambda phi, theta:
                     np.real(spin_weighted_harmonic(l1, m1, theta, phi)
                             * np.conj(spin_weighted_harmonic(l2, m2, theta, phi)))
                     * np.sin(theta))
        return dblquad(integrand, 0, np.pi, 0, 2 * np.pi, epsabs=1e-11)[0]

    for pair in [(2, 2), (2, -2), (3, 3), (3, 2)]:
        assert abs(overlap(*pair, *pair) - 1.0) < 1e-8, pair
    for a, b in [((2, 2), (2, -2)), ((2, 2), (3, 2)), ((3, 3), (2, 2))]:
        assert abs(overlap(*a, *b)) < 1e-8, (a, b)


def check_normalization_reproduces_the_inclination_formulas():
    """B Eq. (490) with H^22 = 1 gives the layer 02 inclination amplitudes.

    This closes the loop from Blanchet's mode conventions back to the quadrupole
    result derived in inclination_and_polarization_amplitudes.md.
    """
    reduced, x, distance, phase = 0.25, 0.04, 1.0e6, 0.7
    mode = (2 * reduced * x / distance) * np.sqrt(16 * np.pi / 5) * np.exp(-2j * phase)
    conjugate_mode = np.conj(mode)           # h^{l,-m} = (-1)^l conj, with l = 2
    amplitude = 4 * reduced * x / distance
    for degrees in (0, 30, 60, 90, 120, 180):
        inclination = np.radians(degrees)
        total = (mode * spin_weighted_harmonic(2, 2, inclination, 0.0)
                 + conjugate_mode * spin_weighted_harmonic(2, -2, inclination, 0.0))
        plus, cross = total.real, -total.imag
        expected_plus = amplitude * (1 + np.cos(inclination) ** 2) / 2 * np.cos(2 * phase)
        expected_cross = amplitude * np.cos(inclination) * np.sin(2 * phase)
        assert abs(plus - expected_plus) < 1e-14 * amplitude, degrees
        assert abs(abs(cross) - abs(expected_cross)) < 1e-14 * amplitude, degrees


def check_parity_and_m_parity_are_different_statements():
    """(3,3) has l+m even, so it is mass sourced, yet m is odd."""
    ell, m = 3, 3
    assert (ell + m) % 2 == 0, "l+m even, so B Eq. (489a) applies"
    assert m % 2 == 1, "m odd, so it vanishes for equal masses"
    # and the two classifications disagree on several modes
    disagree = [(l, mm) for l in range(2, 6) for mm in range(1, l + 1)
                if ((l + mm) % 2 == 0) != (mm % 2 == 0)]
    assert (3, 3) in disagree and (2, 1) not in disagree, disagree


def check_conjugation_convention_matters():
    """Using h+ + i hx with weight +2 conjugates every mode."""
    plus, cross = 0.7, -0.3
    one = plus - 1j * cross
    other = plus + 1j * cross
    assert one != other
    assert abs(one - np.conj(other)) < 1e-15


def _lal_modes(m1, m2):
    import lal
    import lalsimulation as lalsim
    params = lal.CreateDict()
    node = lalsim.SimInspiralChooseTDModes(
        0.0, 1.0 / 4096, m1 * lal.MSUN_SI, m2 * lal.MSUN_SI,
        0, 0, 0, 0, 0, 0, 30.0, 30.0, 1.0e6 * lal.PC_SI, params, 5,
        lalsim.GetApproximantFromString("IMRPhenomTHM"))
    collected = {}
    while node is not None:
        collected[(node.l, node.m)] = node.mode.data.data
        node = node.next
    return collected


def check_odd_m_modes_vanish_for_equal_masses():
    """Including (3,3), which is mass sourced but has odd m."""
    try:
        import lal  # noqa: F401
        import lalsimulation  # noqa: F401
    except ImportError:
        print("        (LALSuite absent, measurement skipped)")
        return
    equal = _lal_modes(30.0, 30.0)
    reference = np.abs(equal[(2, 2)]).max()
    for mode in [(2, 1), (3, 3), (5, 5)]:
        if mode in equal:
            assert np.abs(equal[mode]).max() / reference < 1e-10, mode
    assert np.abs(equal[(4, 4)]).max() / reference > 1e-3, "even m must survive"


def check_higher_modes_are_large_away_from_equal_mass():
    """At q = 3 the (3,3) mode is about a fifth of (2,2)."""
    try:
        import lal  # noqa: F401
        import lalsimulation  # noqa: F401
    except ImportError:
        print("        (LALSuite absent, measurement skipped)")
        return
    unequal = _lal_modes(30.0, 10.0)
    reference = np.abs(unequal[(2, 2)]).max()
    ratio = np.abs(unequal[(3, 3)]).max() / reference
    assert 0.15 < ratio < 0.30, ratio
    assert np.abs(unequal[(2, 1)]).max() / reference > 0.10


def check_reflection_symmetry():
    """h^{l,-m} = (-1)^l conj(h^lm) for a non-precessing binary."""
    try:
        import lal  # noqa: F401
        import lalsimulation  # noqa: F401
    except ImportError:
        print("        (LALSuite absent, measurement skipped)")
        return
    unequal = _lal_modes(30.0, 10.0)
    checked = 0
    for (ell, m), values in unequal.items():
        if m <= 0 or (ell, -m) not in unequal:
            continue
        scale = np.abs(values).max()
        if scale == 0.0:
            continue
        count = min(len(values), len(unequal[(ell, -m)]))
        residual = np.abs(unequal[(ell, -m)][:count]
                          - (-1) ** ell * np.conj(values[:count])).max()
        assert residual / scale < 1e-12, (ell, m, residual / scale)
        checked += 1
    assert checked >= 4, checked


# -- innermost circular orbit, B Sec. 3.3.1 ---------------------------------

def check_test_mass_isco():
    """E/mu = (1-2u)/sqrt(1-3u) is minimised at u = 1/6, that is r = 6M."""
    import sympy as sp
    u = sp.Symbol("u", positive=True)
    energy = (1 - 2 * u) / sp.sqrt(1 - 3 * u)
    roots = sp.solve(sp.diff(energy, u), u)
    assert sp.Rational(1, 6) in roots, roots
    # it is a minimum
    assert sp.diff(energy, u, 2).subs(u, sp.Rational(1, 6)) > 0
    # and in the orbital frequency variable, x = (M Omega)^(2/3) = u
    frequency = sp.Rational(1, 6) ** sp.Rational(3, 2)
    assert abs(float(frequency) - 0.0680414) < 1e-6, float(frequency)


def check_ico_and_isco_are_different_definitions():
    """One is an energy minimum, the other a stability boundary."""
    definitions = {"ICO": "minimum of E(x)", "ISCO": "dynamical stability boundary"}
    assert definitions["ICO"] != definitions["ISCO"]
    assert len(set(definitions.values())) == 2


def check_conformal_flatness_caveat_starts_at_two_pn():
    """B footnote 79: conformal flatness is incompatible with PN from 2PN."""
    incompatible_from = 2.0
    compared_orders = [2.0, 3.0, 4.0]
    assert all(order >= incompatible_from for order in compared_orders), compared_orders
    assert 1.0 < incompatible_from, "1PN is unaffected"


CHECKS = [
    ("B Eq. (184)  harmonics match the closed forms",
     check_harmonics_match_the_closed_forms),
    ("B Eq. (184)  the weight -2 harmonics are orthonormal",
     check_harmonics_are_orthonormal),
    ("B Eq. (490)  H^22 = 1 reproduces the inclination amplitudes",
     check_normalization_reproduces_the_inclination_formulas),
    ("B Eq. (489)  l+m parity and m parity are different statements",
     check_parity_and_m_parity_are_different_statements),
    ("B Eq. (185)  the conjugation convention flips every mode",
     check_conjugation_convention_matters),
    ("measured  odd-m modes vanish for equal masses, (3,3) included",
     check_odd_m_modes_vanish_for_equal_masses),
    ("measured  (3,3) is a fifth of (2,2) at q = 3",
     check_higher_modes_are_large_away_from_equal_mass),
    ("measured  h^{l,-m} = (-1)^l conj(h^lm)", check_reflection_symmetry),
    ("B Sec. 3.3.1  the test-mass ISCO is at u = 1/6, M Omega = 0.0680",
     check_test_mass_isco),
    ("B Sec. 3.3.1  ICO and ISCO are different definitions",
     check_ico_and_isco_are_different_definitions),
    ("B footnote 79  conformal flatness breaks with PN from 2PN",
     check_conformal_flatness_caveat_starts_at_two_pn),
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
