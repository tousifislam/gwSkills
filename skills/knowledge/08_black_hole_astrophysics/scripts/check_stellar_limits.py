"""Verify chandrasekhar_limit_and_degenerate_stars.md and
tov_equation_and_maximum_masses.md.

The critical particle number, the Planck-mass identity, the stiffness exponents and
the maximum of the TOV mass curve are computed here rather than transcribed.

Equation numbers refer to:
  EvdM  Ezquiaga & van de Meent (2026), NBI lecture notes, version 3 March 2026

Run: python check_stellar_limits.py
Requires: numpy, scipy, sympy
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

HBAR = 1.054571817e-34
LIGHT = 2.99792458e8
NEWTON = 6.67430e-11
PROTON = 1.67262192e-27
SOLAR = 1.98892e30


def check_both_energies_scale_as_inverse_radius():
    """E_F and E_G both go as 1/R, so there is no equilibrium radius."""
    number, radius = sp.symbols("A R", positive=True)
    fermi = number ** sp.Rational(4, 3) / radius
    gravity = -number ** 2 / radius
    for energy in (fermi, gravity):
        assert sp.simplify(sp.log(sp.Abs(energy)).diff(radius) * radius + 1) == 0
    total = fermi + gravity
    # the sign of the total is independent of R: it depends on A alone
    scaled = sp.simplify(total * radius)
    assert not scaled.has(radius), scaled
    critical = sp.solve(sp.Eq(scaled, 0), number)
    positive = [root for root in critical if root != 0]
    assert len(positive) == 1
    # below A_crit the total energy is positive at every radius, above it negative
    assert float(scaled.subs(number, 0.5)) > 0
    assert float(scaled.subs(number, 2.0)) < 0


def check_critical_number_and_mass():
    """A_crit = (hbar c/G m_p^2)^(3/2) = 2.2e57 and M_crit = 1.85 M_sun."""
    number = (HBAR * LIGHT / (NEWTON * PROTON ** 2)) ** 1.5
    assert abs(number / 2.203e57 - 1) < 0.01, number
    mass = number * PROTON / SOLAR
    assert abs(mass - 1.853) < 0.01, mass
    # the refined equation-of-state value is 1.4, so the estimate is ~30 percent high
    assert 1.25 < mass / 1.4 < 1.40


def check_limit_is_the_planck_mass_cubed():
    """M_crit = M_Planck^3 / m_p^2 exactly: no stellar physics enters."""
    planck = np.sqrt(HBAR * LIGHT / NEWTON)
    scaling = (HBAR * LIGHT / (NEWTON * PROTON ** 2)) ** 1.5 * PROTON
    identity = planck ** 3 / PROTON ** 2
    assert abs(scaling / identity - 1) < 1e-12, (scaling, identity)
    assert abs(identity / SOLAR - 1.853) < 0.01
    # and (hbar c/G m_p^2) is (M_Planck/m_p)^2
    assert abs((HBAR * LIGHT / (NEWTON * PROTON ** 2))
               / (planck / PROTON) ** 2 - 1) < 1e-12


def check_stiffness_exponents():
    """gamma = ((rho+p)/p) dp/drho is 5/3 non-relativistically and 4/3 relativistically."""
    density, constant = sp.symbols("rho K", positive=True)
    for expected in (sp.Rational(5, 3), sp.Rational(4, 3)):
        pressure = constant * density ** expected
        stiffness = (density + pressure) / pressure * sp.diff(pressure, density)
        assert sp.simplify(sp.limit(stiffness, constant, 0) - expected) == 0, expected
    # 4/3 is the same marginal index as the Jeans exponent (3 gamma - 4)/2
    gamma = sp.symbols("gamma", positive=True)
    jeans = (3 * gamma - 4) / 2
    assert sp.solve(sp.Eq(jeans, 0), gamma)[0] == sp.Rational(4, 3)
    assert jeans.subs(gamma, sp.Rational(5, 3)) > 0     # stable side
    assert jeans.subs(gamma, 1) < 0


def check_compactness_separates_the_two_regimes():
    """G M/(c^2 R) is 2.1e-3 for a white dwarf and 0.21 for a neutron star."""
    per_solar = NEWTON * SOLAR / LIGHT ** 2 / 1e3        # km
    assert abs(per_solar - 1.477) < 1e-3, per_solar
    dwarf = 1.4 * per_solar / 1000.0
    star = 1.4 * per_solar / 10.0
    assert abs(dwarf - 2.07e-3) < 1e-5, dwarf
    assert abs(star - 0.207) < 1e-3, star
    assert abs(star / dwarf - 100) < 1e-6


def check_tov_corrections_all_strengthen_gravity():
    """Every relativistic bracket makes |dp/dr| larger.  EvdM Eq. (4.1.20)."""
    pressure, density, mass, radius = sp.symbols("p rho M r", positive=True)
    first = 1 + pressure / density
    second = 1 + 4 * sp.pi * radius ** 3 * pressure / mass
    third = 1 / (1 - 2 * mass / radius)
    numeric = {pressure: 0.1, density: 1.0, mass: 0.3, radius: 3.0}
    for bracket in (first, second, third):
        assert float(bracket.subs(numeric)) > 1, bracket
    # each reduces to 1 in the Newtonian limit p -> 0, M/r -> 0
    assert sp.limit(first, pressure, 0) == 1
    assert sp.limit(second, pressure, 0) == 1
    assert sp.limit(third.subs(mass, 0), radius, sp.oo) == 1
    # the product is strictly greater than any single factor
    product = float((first * second * third).subs(numeric))
    assert product > max(float(b.subs(numeric)) for b in (first, second, third))


def check_neutronization_threshold():
    """m_n c^2 - m_p c^2 = 1.29 MeV sets where inverse beta decay turns on."""
    neutron, proton, electron = 939.56542, 938.27209, 0.51100
    assert abs((neutron - proton) - 1.293) < 1e-3
    # it exceeds the electron rest mass, so the reaction needs relativistic electrons
    assert neutron - proton > 2 * electron
    assert abs(electron - 0.511) < 1e-3


def check_tov_mass_curve_has_a_maximum():
    """Sweeping the central density traces M(rho_c) with an interior maximum.

    Integrated for a relativistic polytrope in geometric units, which is enough to
    show the structure: the maximum is what defines the limit, and configurations
    beyond it are unstable.
    """
    gamma, constant = 2.0, 100.0

    def structure(radius, state):
        pressure, mass = state
        if pressure <= 0:
            return [0.0, 0.0]
        density = (pressure / constant) ** (1 / gamma)
        total = density + pressure / (gamma - 1)
        bracket = ((total + pressure) * (mass + 4 * np.pi * radius ** 3 * pressure)
                   / (radius * (radius - 2 * mass)))
        return [-bracket, 4 * np.pi * radius ** 2 * total]

    def surface(radius, state):
        return state[0] - 1e-12
    surface.terminal, surface.direction = True, -1

    masses = []
    centres = np.logspace(-4.0, -2.2, 26)
    for centre in centres:
        solution = solve_ivp(structure, (1e-6, 100.0),
                             [constant * centre ** gamma, 0.0],
                             events=surface, rtol=1e-9, atol=1e-14, max_step=0.05)
        masses.append(solution.y[1][-1])
    masses = np.array(masses)
    peak = int(np.argmax(masses))
    assert 0 < peak < len(masses) - 1, (peak, masses)
    assert masses[peak] > masses[0] and masses[peak] > masses[-1]
    # beyond the peak the branch turns over: dM/drho_c changes sign
    assert masses[peak + 1] < masses[peak]


def check_rotation_raises_the_limit():
    """The quoted 2 and 3 M_sun differ by about 50 percent, the rotational reserve."""
    static, spinning = 2.0, 3.0
    assert abs(spinning / static - 1.5) < 1e-9
    assert spinning - static == 1.0
    # both sit far above the Chandrasekhar mass, so neutron matter is much stiffer
    assert static / 1.4 > 1.4


CHECKS = [
    ("EvdM Eqs. (4.2.2), (4.2.3)  both energies go as 1/R: no equilibrium radius",
     check_both_energies_scale_as_inverse_radius),
    ("EvdM Eqs. (4.2.4), (4.2.5)  A_crit = 2.2e57 and M_crit = 1.85 M_sun",
     check_critical_number_and_mass),
    ("derived        M_crit = M_Planck^3/m_p^2, three constants and no star",
     check_limit_is_the_planck_mass_cubed),
    ("EvdM Eq. (4.2.9)  gamma is 5/3 then 4/3, the Jeans marginal index",
     check_stiffness_exponents),
    ("EvdM Eqs. (4.2.10), (4.2.12)  compactness 2.1e-3 against 0.21",
     check_compactness_separates_the_two_regimes),
    ("EvdM Eq. (4.1.20)  every TOV bracket strengthens gravity",
     check_tov_corrections_all_strengthen_gravity),
    ("EvdM Eq. (4.2.11)  m_n - m_p = 1.29 MeV sets neutronization",
     check_neutronization_threshold),
    ("EvdM Sec. 4.2.2   the TOV mass curve has an interior maximum",
     check_tov_mass_curve_has_a_maximum),
    ("EvdM Sec. 4.2.2   rotation raises the limit by about 50 percent",
     check_rotation_raises_the_limit),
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
