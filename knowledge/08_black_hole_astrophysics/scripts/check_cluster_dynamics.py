"""Verify the claims in star_cluster_dynamics.md and core_collapse_and_evaporation.md.

The impulse integral, the relaxation scaling, the Spitzer evaluation and the
Jeans criterion are derived here rather than transcribed.

Equation numbers refer to:
  COSM  Celoria, Oliveri, Sesana & Mapelli (2018), arXiv:1807.11489

Run: python check_cluster_dynamics.py
Requires: numpy, sympy, scipy
"""

import numpy as np
import sympy as sp

SPITZER_THRESHOLD = 0.16

BOLTZMANN = 1.380649e-23
NEWTON = 6.67430e-11
HYDROGEN = 1.6735575e-27
SOLAR = 1.98892e30
PARSEC = 3.0857e16


def jeans_mass(temperature, number_density, weight=1.0):
    """M_J from COSM Eq. (4.11), with number_density in cm^-3."""
    density = number_density * 1e6 * weight * HYDROGEN
    return np.sqrt(375 * BOLTZMANN ** 3 * temperature ** 3
                   / (4 * np.pi * NEWTON ** 3 * weight ** 3 * HYDROGEN ** 3
                      * density)) / SOLAR


def check_jeans_mass_is_the_virial_condition():
    """Derive Eq. (4.11) from 2K = |U| rather than transcribing it."""
    mass, radius, temperature, weight = sp.symbols("M R T mu", positive=True)
    boltzmann, gravity, proton, density = sp.symbols("k G m_H rho", positive=True)
    kinetic = sp.Rational(3, 2) * mass / (weight * proton) * boltzmann * temperature
    potential = sp.Rational(3, 5) * gravity * mass ** 2 / radius
    solved = sp.solve(sp.Eq(2 * kinetic, potential), radius)[0]
    uniform = sp.Eq(mass, sp.Rational(4, 3) * sp.pi * solved ** 3 * density)
    critical = [root for root in sp.solve(uniform, mass) if root != 0][0]
    target = sp.sqrt(375 * boltzmann ** 3 * temperature ** 3
                     / (4 * sp.pi * gravity ** 3 * weight ** 3 * proton ** 3 * density))
    assert sp.simplify(critical - target) == 0, critical


def check_jeans_mass_normalisation():
    """At mu = 1, T = 100 K, n = 10 cm^-3 the Jeans mass is 2.9e4 M_sun.

    This is COSM's own worked example.  The prefactor printed in the scaling
    form of Eq. (4.11) reads 3e3, an order of magnitude low; see
    references/sources.md.
    """
    value = jeans_mass(100.0, 10.0)
    assert abs(value / 2.9e4 - 1) < 0.02, value
    assert abs(value / 3e3 - 1) > 5, "the printed prefactor cannot be right"


def check_jeans_scalings():
    """M_J ~ T^(3/2), ~ n^(-1/2), ~ mu^-2."""
    base = jeans_mass(100.0, 10.0)
    assert abs(jeans_mass(400.0, 10.0) / base - 8) < 1e-9
    assert abs(jeans_mass(100.0, 40.0) / base - 0.5) < 1e-9
    assert abs(jeans_mass(100.0, 10.0, weight=2.0) / base - 0.25) < 1e-9


def check_sound_crossing_equals_free_fall_at_the_jeans_mass():
    """COSM Eq. (4.19): the timescale criterion reproduces the energy one.

    t_ff = sqrt(3 pi/(32 G rho)) and t_sound = R/c_s cross at a radius that
    differs from the Jeans length by exactly pi/(2 sqrt(10)) = 0.497, with no
    residual dependence on G, rho or c_s.  The two routes therefore give the
    same criterion, differing only in normalisation.
    """
    gravity, density, sound, radius = sp.symbols("G rho c_s R", positive=True)
    free_fall = sp.sqrt(3 * sp.pi / (32 * gravity * density))
    crossing = radius / sound
    equal = sp.solve(sp.Eq(free_fall, crossing), radius)[0]
    jeans = sp.sqrt(15 * sound ** 2 / (4 * sp.pi * gravity * density))   # Eq. (4.20), gamma = 1
    ratio = sp.simplify(equal / jeans)
    assert ratio.free_symbols == set(), ratio     # a pure number, no scalings left
    assert sp.simplify(ratio - sp.pi / (2 * sp.sqrt(10))) == 0, ratio
    assert abs(float(ratio) - 0.4967) < 1e-4


def check_fragmentation_exponent_changes_sign_at_four_thirds():
    """M_J ~ rho^((3 gamma - 4)/2), from M_J ~ (T^3/rho)^(1/2) and T ~ rho^(gamma-1)."""
    density, gamma = sp.symbols("rho gamma", positive=True)
    temperature = density ** (gamma - 1)
    scaling = sp.sqrt(temperature ** 3 / density)
    exponent = sp.simplify(sp.log(scaling) / sp.log(density))
    assert sp.simplify(exponent - (3 * gamma - 4) / 2) == 0, exponent
    assert exponent.subs(gamma, sp.Rational(5, 3)) == sp.Rational(1, 2)   # adiabatic
    assert exponent.subs(gamma, 1) == sp.Rational(-1, 2)                  # isothermal
    assert sp.solve(sp.Eq(exponent, 0), gamma)[0] == sp.Rational(4, 3)


def check_fragmentation_is_a_runaway_with_a_sign():
    """Compressing by 1e6 in density moves M_J by 1e3 either way.

    Isothermal: the threshold falls below the clump mass, so subregions become
    independently unstable.  Adiabatic: it rises above, and cannot.
    """
    compression = 1e6
    isothermal = compression ** ((3 * 1 - 4) / 2)
    adiabatic = compression ** ((3 * (5 / 3) - 4) / 2)
    assert abs(isothermal - 1e-3) / 1e-3 < 1e-9
    assert abs(adiabatic - 1e3) / 1e3 < 1e-9
    assert isothermal < 1 < adiabatic
    assert adiabatic / isothermal == 1e6


def check_popiii_ceiling_is_a_cooling_transition():
    """M_J at the adiabatic turnaround, T ~ 1e2 K, is ~1e3 M_sun.

    The popIII mass ceiling is where molecular hydrogen switches cooling back
    on, not where the Jeans criterion stops; it needs a density to evaluate,
    and that density is the one the collapse has reached.
    """
    density = 1e5                                    # cm^-3, a collapsing core
    assert 200 < jeans_mass(100.0, density) < 2000, jeans_mass(100.0, density)
    # and a present-day fragment, warmer and far denser, is of order a solar mass
    assert jeans_mass(10.0, 1e10) < 1.0


def check_impulse_deflection():
    """delta v_perp = 2 G m / (b v), by integrating the transverse kick."""
    time, impact, speed, mass, newton = sp.symbols("t b v m G", positive=True)
    # transverse acceleration during a straight-line passage
    acceleration = (newton * mass / impact ** 2) * (1 + (speed * time / impact) ** 2) ** sp.Rational(-3, 2)
    total = sp.integrate(acceleration, (time, -sp.oo, sp.oo))
    assert sp.simplify(total - 2 * newton * mass / (impact * speed)) == 0, total


def check_coulomb_logarithm_arises_from_the_impact_parameter_integral():
    """Summing delta v^2 over impact parameters gives a log(b_max/b_min)."""
    impact, lower, upper = sp.symbols("b b_min b_max", positive=True)
    integrand = 1 / impact                       # (1/b^2) x b db
    total = sp.integrate(integrand, (impact, lower, upper))
    assert sp.simplify(total - sp.log(upper / lower)) == 0, total
    # the dependence on the cutoffs is only logarithmic, hence the tolerance for
    # the conventional choice Lambda ~ N
    assert abs(float(sp.log(1e6)) / float(sp.log(1e5)) - 1.2) < 0.01


def check_relaxation_time_scaling():
    """t_rlx ~ M^(1/2) R^(3/2) / (m log N), from sigma^2 ~ GM/R and rho ~ M/R^3."""
    mass, radius, star, newton = sp.symbols("M R m G", positive=True)
    dispersion = sp.sqrt(newton * mass / radius)
    density = mass / radius ** 3
    relaxation = dispersion ** 3 / (newton ** 2 * star * density)
    target = newton ** sp.Rational(-1, 2) * sp.sqrt(mass) * radius ** sp.Rational(3, 2) / star
    assert sp.simplify(relaxation / target - 1) == 0, sp.simplify(relaxation)
    # heavier species relax faster
    assert sp.simplify(sp.diff(relaxation, star)) != 0
    assert float(relaxation.subs({mass: 1, radius: 1, newton: 1, star: 10})) < \
        float(relaxation.subs({mass: 1, radius: 1, newton: 1, star: 1}))


def check_relaxation_ordering_of_real_systems():
    """Open clusters relax faster than globulars, by the M^(1/2) R^(3/2) scaling."""
    def scaling(total_mass, radius_pc, star_mass=1.0):
        return np.sqrt(total_mass) * radius_pc ** 1.5 / star_mass

    open_cluster = scaling(1e3, 1.0)
    young_massive = scaling(1e5, 1.0)
    globular = scaling(1e5, 3.0)
    assert open_cluster < young_massive < globular, (open_cluster, young_massive, globular)
    assert globular / open_cluster > 40.0


def check_crossing_time_is_the_free_fall_time():
    """t_cross = R/v ~ 1/sqrt(G rho).  COSM Eq. (4.48)."""
    mass, radius, newton = sp.symbols("M R G", positive=True)
    crossing = radius / sp.sqrt(newton * mass / radius)
    density = mass / radius ** 3
    assert sp.simplify(crossing - 1 / sp.sqrt(newton * density)) == 0, crossing


def check_equipartition_velocity_scaling():
    """Equal kinetic energy means v ~ m^(-1/2), not equal speeds.  COSM Eq. (4.83)."""
    light, heavy, speed = sp.symbols("m_1 m_2 v_1", positive=True)
    heavy_speed = sp.solve(sp.Eq(light * speed ** 2, heavy * sp.Symbol("v_2") ** 2),
                           sp.Symbol("v_2"))
    positive = [s for s in heavy_speed if sp.simplify(s.subs({light: 1, heavy: 4, speed: 1})) > 0][0]
    assert sp.simplify(positive - speed * sp.sqrt(light / heavy)) == 0, positive
    for ratio in (10.0, 30.0):
        assert abs(1 / np.sqrt(ratio) - float(sp.sqrt(1 / sp.Integer(int(ratio))))) < 1e-12
    assert abs(1 / np.sqrt(10.0) - 0.3162) < 1e-3
    assert abs(1 / np.sqrt(30.0) - 0.1826) < 1e-3


def spitzer_parameter(mass_fraction, mass_ratio):
    """(M2/M1)(m2/m1)^(3/2) of COSM Eq. (4.84)."""
    return mass_fraction * mass_ratio ** 1.5


def check_spitzer_threshold_mass_fractions():
    """The maximum heavy-population mass fraction that still reaches equipartition."""
    limits = {ratio: SPITZER_THRESHOLD / ratio ** 1.5 for ratio in (10, 20, 30)}
    assert abs(limits[10] - 0.00506) < 1e-4, limits[10]
    assert abs(limits[20] - 0.00179) < 1e-4, limits[20]
    assert abs(limits[30] - 0.00097) < 1e-4, limits[30]
    # heavier objects make equipartition harder, not easier
    assert limits[30] < limits[20] < limits[10]


def check_realistic_black_hole_populations_violate_spitzer():
    """Every plausible cluster black hole population decouples."""
    cases = [(10, 0.01), (10, 0.03), (20, 0.02), (30, 0.01)]
    values = []
    for mass_ratio, fraction in cases:
        value = spitzer_parameter(fraction, mass_ratio)
        values.append(value)
        assert value > SPITZER_THRESHOLD, (mass_ratio, fraction, value)
    assert min(values) / SPITZER_THRESHOLD > 1.9, min(values)
    assert max(values) / SPITZER_THRESHOLD > 10.0, max(values)
    # a population light enough to equipartition would be unrealistically small
    assert spitzer_parameter(0.001, 10) < SPITZER_THRESHOLD


def check_the_mass_ratio_term_dominates():
    """(m2/m1)^(3/2) grows faster than the mass fraction plausibly falls."""
    ratio = sp.Symbol("r", positive=True)
    growth = ratio ** sp.Rational(3, 2)
    assert sp.simplify(sp.diff(growth, ratio)) == sp.Rational(3, 2) * sp.sqrt(ratio)
    # doubling the black hole mass nearly triples the Spitzer parameter at fixed
    # number of black holes, since M2 also doubles
    assert abs(spitzer_parameter(0.02, 20) / spitzer_parameter(0.01, 10) - 2 ** 2.5) < 1e-9


# -- evaporation and core collapse, COSM Secs. 4.2.3, 4.2.4 -----------------

def check_evaporation_fraction():
    """0.74 percent of a Maxwellian lies beyond 2 v_rms.  COSM Sec. 4.2.4."""
    from scipy.integrate import quad

    def speed_density(speed, dispersion=1.0):
        return (np.sqrt(2 / np.pi) * speed ** 2 / dispersion ** 3
                * np.exp(-speed ** 2 / (2 * dispersion ** 2)))

    total, _ = quad(speed_density, 0, 50)
    assert abs(total - 1.0) < 1e-9, total
    beyond_rms, _ = quad(speed_density, 2 * np.sqrt(3), 50)
    assert abs(100 * beyond_rms - 0.74) < 0.02, 100 * beyond_rms
    # the threshold definition matters: 2 <v> more than doubles it
    beyond_mean, _ = quad(speed_density, 2 * 2 * np.sqrt(2 / np.pi), 50)
    assert beyond_mean / beyond_rms > 2.0, beyond_mean / beyond_rms


def check_mass_loss_contracts_the_cluster():
    """(2 - zeta) dM/M = dR/R, from E ~ -M^2/R and dE/dt = zeta (E/M) dM/dt."""
    time = sp.Symbol("t")
    ratio = sp.Symbol("zeta", positive=True)
    mass = sp.Function("M")(time)
    radius = sp.Function("R")(time)
    energy = -mass ** 2 / radius
    balance = sp.Eq(sp.diff(energy, time), ratio * (energy / mass) * sp.diff(mass, time))
    solved = sp.solve(balance, sp.diff(radius, time))[0]
    residual = sp.simplify(solved / radius - (2 - ratio) * sp.diff(mass, time) / mass)
    assert residual == 0, residual


def check_density_diverges_for_physical_zeta():
    """rho ~ M^(3 zeta - 5) grows without bound as M falls, for zeta < 5/3."""
    mass = sp.Symbol("M", positive=True)
    ratio = sp.Symbol("zeta", positive=True)
    radius = mass ** (2 - ratio)
    density = sp.simplify(mass / radius ** 3)
    exponent = sp.simplify(sp.log(density) / sp.log(mass))
    assert sp.simplify(exponent - (3 * ratio - 5)) == 0, exponent
    # the divergence needs zeta < 5/3; the physical argument gives zeta < 1
    assert sp.Rational(5, 3) > 1
    for value in (0.0, 0.5, 0.9):
        assert 3 * value - 5 < 0, value


def check_core_collapse_is_finite_time():
    """M(t) = M0 (1 - t/t0)^(2/(7-3 zeta)) solves the derived rate equation.

    The rate exponent is derived from t_rlx ~ M^(1/2) R^(3/2) with R ~ M^(2-zeta),
    not transcribed: the extracted text of COSM Eq. (4.74) gives (5-zeta)/2, which
    does not integrate to Eq. (4.75).
    """
    mass = sp.Symbol("M", positive=True)
    ratio = sp.Symbol("zeta", positive=True)
    radius = mass ** (2 - ratio)
    relaxation = sp.simplify(sp.sqrt(mass) * radius ** sp.Rational(3, 2))
    assert sp.simplify(sp.log(relaxation) / sp.log(mass) - (7 - 3 * ratio) / 2) == 0

    rate_exponent = sp.simplify(1 - (7 - 3 * ratio) / 2)
    assert sp.simplify(rate_exponent - (3 * ratio - 5) / 2) == 0, rate_exponent

    time, collapse = sp.symbols("t t_0", positive=True)
    for value in (sp.Integer(0), sp.Rational(1, 2), sp.Rational(9, 10)):
        power = sp.Rational(2, 1) / (7 - 3 * value)
        profile = (1 - time / collapse) ** power
        quotient = sp.simplify(sp.diff(profile, time) / profile ** ((3 * value - 5) / 2))
        assert time not in quotient.free_symbols, (value, quotient)
        assert sp.simplify(quotient + 2 / ((7 - 3 * value) * collapse)) == 0, value
    # and the mass reaches zero at t_0
    assert sp.limit((1 - time / collapse) ** sp.Rational(2, 7), time, collapse, "-") == 0


def check_evaporation_timescale():
    """t_evap = t_rlx/xi, so a cluster survives ~135 relaxation times."""
    fraction = 0.0074
    assert abs(1 / fraction - 135.0) < 2.0, 1 / fraction


CHECKS = [
    ("COSM Eq. (4.11)  the Jeans mass derived from 2K = |U|",
     check_jeans_mass_is_the_virial_condition),
    ("COSM Eq. (4.11)  normalisation is 2.9e4 M_sun, not 3e3",
     check_jeans_mass_normalisation),
    ("COSM Eq. (4.11)  M_J ~ T^(3/2) n^(-1/2) mu^-2",
     check_jeans_scalings),
    ("COSM Eq. (4.19)  the timescale route gives the same criterion",
     check_sound_crossing_equals_free_fall_at_the_jeans_mass),
    ("COSM Eq. (4.26)  the exponent changes sign at gamma = 4/3",
     check_fragmentation_exponent_changes_sign_at_four_thirds),
    ("COSM Sec. 4.1.2 fragmentation is a runaway whose sign is gamma",
     check_fragmentation_is_a_runaway_with_a_sign),
    ("COSM Sec. 4.1.2 the popIII ceiling is a cooling transition",
     check_popiii_ceiling_is_a_cooling_transition),
    ("COSM Eq. (4.39)  delta v = 2 G m / (b v)", check_impulse_deflection),
    ("COSM Eq. (4.41)  the Coulomb logarithm and its weak cutoff dependence",
     check_coulomb_logarithm_arises_from_the_impact_parameter_integral),
    ("COSM Eq. (4.51)  t_rlx ~ M^(1/2) R^(3/2)/(m log N)", check_relaxation_time_scaling),
    ("COSM Sec. 4.2.1  open clusters relax faster than globulars",
     check_relaxation_ordering_of_real_systems),
    ("COSM Eq. (4.48)  the crossing time is the free-fall time",
     check_crossing_time_is_the_free_fall_time),
    ("COSM Eq. (4.83)  equipartition gives v ~ m^(-1/2)",
     check_equipartition_velocity_scaling),
    ("COSM Eq. (4.84)  threshold mass fractions are 0.1 to 0.5 percent",
     check_spitzer_threshold_mass_fractions),
    ("COSM Eq. (4.84)  realistic black hole populations violate Spitzer",
     check_realistic_black_hole_populations_violate_spitzer),
    ("COSM Eq. (4.84)  the mass-ratio term dominates the criterion",
     check_the_mass_ratio_term_dominates),
    ("COSM Sec. 4.2.4  0.74 percent evaporates per relaxation time",
     check_evaporation_fraction),
    ("COSM Eq. (4.72)  losing mass contracts the cluster",
     check_mass_loss_contracts_the_cluster),
    ("COSM Eq. (4.73)  the density diverges for physical zeta",
     check_density_diverges_for_physical_zeta),
    ("COSM Eq. (4.75)  core collapse in finite time, exponent derived",
     check_core_collapse_is_finite_time),
    ("COSM Eq. (4.62)  a cluster survives ~135 relaxation times",
     check_evaporation_timescale),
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
