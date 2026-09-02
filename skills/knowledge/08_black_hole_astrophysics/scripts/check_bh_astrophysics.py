"""Verify the claims in the layer 08 knowledge files.

Equation numbers refer to:
  COSM  Celoria, Oliveri, Sesana & Mapelli (2018), arXiv:1807.11489

Run: python check_bh_astrophysics.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

G = 6.67430e-11
C = 2.99792458e8
MSUN = 1.98892e30
PARSEC = 3.0857e16
AU = 1.495979e11
YEAR = 3.1557e7
THOMSON = 6.6524587e-29
PROTON = 1.67262192e-27


# -- the characteristic frequency, COSM Eq. (5.1) ---------------------------

def check_characteristic_frequency_matches_layer_one():
    """COSM Eq. (5.1) is algebraically FH Eq. (6.1) of layer 01."""
    mass, newton, light = sp.symbols("M G c", positive=True)
    schwarzschild = 2 * newton * mass / light ** 2
    cosm = sp.sqrt(newton * mass / schwarzschild ** 3) / (2 * sp.pi)
    flanagan_hughes = light ** 3 / (4 * sp.sqrt(2) * sp.pi * newton * mass)
    assert sp.simplify(cosm - flanagan_hughes) == 0, sp.simplify(cosm)


def check_characteristic_frequency_normalisations_agree():
    """1 kHz at 10 Msun is the same statement as 1e4 Hz at 1 Msun."""
    def frequency(solar_masses):
        mass = solar_masses * MSUN
        return C ** 3 / (4 * np.sqrt(2) * np.pi * G * mass)

    assert abs(frequency(10.0) / 1e3 - 1.14) < 0.05, frequency(10.0)
    assert abs(frequency(1.0) / 1e4 - 1.14) < 0.05, frequency(1.0)
    assert abs(frequency(10.0) * 10 - frequency(1.0)) < 1.0
    # a 1e6 Msun hole lands in the LISA band, not the ground-based one.
    # Band edges are from knowledge/01_fundamentals/gw_frequency_bands.md.
    massive = frequency(1e6)
    assert 1e-5 < massive < 1.0, massive          # inside the low-frequency band
    assert massive < 1.0, "below the ground-based band, which starts at 1 Hz"
    assert abs(massive - 1.14e-2) < 1e-3, massive


# -- three-body hardening and the crossover, COSM Sec. 4.3 ------------------

def check_hardening_coefficient_is_peters():
    """B of COSM Eq. (4.117) is the (64/5) mu M^2 of layer 02."""
    m1, m2 = sp.symbols("m1 m2", positive=True)
    total = m1 + m2
    reduced = m1 * m2 / total
    assert sp.simplify(m1 * m2 * total - reduced * total ** 2) == 0


def _crossover(mass_one, mass_two, dispersion=10e3,
               density=1e5 * MSUN / PARSEC ** 3, hardening=15.0, enhancement=1.0):
    """Solve A a^2 = B / a^3 for a*, and return (a*, bottleneck time)."""
    total = mass_one + mass_two
    coefficient_a = G * hardening * density / dispersion
    coefficient_b = (64.0 / 5.0) * (G ** 3 / C ** 5) * mass_one * mass_two * total * enhancement
    separation = (coefficient_b / coefficient_a) ** 0.2
    lifetime = dispersion / (G * hardening * density * separation)
    return separation, lifetime


def check_crossover_separation_and_lifetime():
    """COSM Eqs. (4.118), (4.119) for a 30+30 binary in a typical cluster."""
    separation, lifetime = _crossover(30 * MSUN, 30 * MSUN)
    assert 0.08 < separation / AU < 0.16, separation / AU
    assert 2.5 < lifetime / YEAR / 1e9 < 3.5, lifetime / YEAR / 1e9


def check_the_crossover_is_a_bottleneck():
    """The rates scale as a^2 and a^-3, so the binary lingers at a*."""
    mass_one = mass_two = 30 * MSUN
    separation, _ = _crossover(mass_one, mass_two)
    coefficient_a = G * 15.0 * (1e5 * MSUN / PARSEC ** 3) / 10e3
    coefficient_b = (64.0 / 5.0) * (G ** 3 / C ** 5) * mass_one * mass_two * (mass_one + mass_two)

    ratios = {}
    for factor in (0.3, 1.0, 3.0):
        radius = factor * separation
        ratios[factor] = (coefficient_a * radius ** 2) / (coefficient_b / radius ** 3)
    assert abs(ratios[1.0] - 1.0) < 1e-9, ratios[1.0]
    assert ratios[0.3] < 0.01, ratios[0.3]
    assert ratios[3.0] > 100.0, ratios[3.0]
    # the ratio scales as a^5, so the crossing is sharp
    assert abs(ratios[3.0] / ratios[1.0] - 3.0 ** 5) < 1e-6


def check_heavier_binaries_merge_more_easily():
    """The bottleneck time falls with mass.  COSM Sec. 4.3.3."""
    times = {}
    for solar in (10, 30, 100, 300):
        _, lifetime = _crossover(solar * MSUN, solar * MSUN)
        times[solar] = lifetime / YEAR / 1e9
    assert all(a > b for a, b in zip(times.values(), list(times.values())[1:])), times
    assert times[10] > 5.0, times[10]
    assert times[300] < 1.0, times[300]
    # a 10+10 is marginal against a Hubble time, a 30+30 is not
    hubble = 13.8
    assert times[10] / hubble > 0.35 and times[30] / hubble < 0.25


def check_eccentricity_shortens_the_bottleneck():
    """F(e) is the Peters-Mathews factor, so eccentricity speeds the merger."""
    def enhancement(eccentricity):
        return ((1 + 73 * eccentricity ** 2 / 24 + 37 * eccentricity ** 4 / 96)
                / (1 - eccentricity ** 2) ** 3.5)

    assert abs(enhancement(0.6171) - 11.857) < 0.01
    _, circular = _crossover(30 * MSUN, 30 * MSUN, enhancement=1.0)
    _, eccentric = _crossover(30 * MSUN, 30 * MSUN, enhancement=enhancement(0.6171))
    assert eccentric < circular, (circular, eccentric)


# -- massive black hole growth, COSM Sec. 5 ---------------------------------

def check_newtonian_radiative_efficiency():
    """epsilon = 1/(4 beta) gives 0.083 and 0.25.  COSM Eq. (5.22)."""
    assert abs(1 / (4 * 3) - 0.0833) < 1e-3
    assert 1 / (4 * 1) == 0.25
    # beta = 3 is the Schwarzschild ISCO, 6GM/c^2 = 3 x (2GM/c^2)
    assert 6 / 2 == 3


def check_relativistic_efficiency_is_the_isco_binding_energy():
    """epsilon = 1 - sqrt(8/9) = 0.0572, identical to the layer 04 anchor."""
    inverse_radius = sp.Rational(1, 6)
    energy = (1 - 2 * inverse_radius) / sp.sqrt(1 - 3 * inverse_radius)
    efficiency = sp.simplify(1 - energy)
    assert sp.simplify(efficiency - (1 - sp.sqrt(sp.Rational(8, 9)))) == 0, efficiency
    assert abs(float(efficiency) - 0.057191) < 1e-6
    # COSM quotes 0.057, and the Newtonian estimate overshoots by ~45 percent
    assert abs(float(efficiency) - 0.057) < 5e-4
    assert (1 / 12) / float(efficiency) > 1.4


def check_eddington_timescale():
    """t_Edd = sigma_T c / (4 pi G m_p) = 0.45 Gyr, independent of mass."""
    timescale = THOMSON * C / (4 * np.pi * G * PROTON)
    assert abs(timescale / YEAR / 1e9 - 0.45) < 0.01, timescale / YEAR / 1e9
    # the mass genuinely cancels: no M appears in the expression
    mass, thomson, light, newton, proton = sp.symbols("M s c G m_p", positive=True)
    luminosity = 4 * sp.pi * newton * mass * proton * light / thomson
    assert sp.simplify(mass * light ** 2 / luminosity).has(mass) is False


def check_efficiency_slows_growth():
    """A more efficient accretor grows more slowly.  COSM Eq. (5.51)."""
    timescale = THOMSON * C / (4 * np.pi * G * PROTON)

    def efolding(efficiency, eddington_ratio=1.0):
        return efficiency / ((1 - efficiency) * eddington_ratio) * timescale

    salpeter = efolding(0.1)
    assert abs(salpeter / YEAR / 1e6 - 50.0) < 1.0, salpeter / YEAR / 1e6
    assert efolding(0.42) > efolding(0.057191)
    assert efolding(0.42) / efolding(0.057191) > 10.0
    # and a lower Eddington ratio slows it further
    assert efolding(0.1, 0.1) > efolding(0.1, 1.0)


# --- Seeds and the high-redshift growth problem, COSM Secs. 5.4.3-5.4.5 ---

GYR = 1e9 * YEAR
T_EDDINGTON = THOMSON * C / (4 * np.pi * G * PROTON)


def kerr_isco_radius(spin):
    """Bardeen, Press & Teukolsky ISCO in units of GM/c^2, prograde."""
    first = 1 + (1 - spin ** 2) ** (1 / 3) * ((1 + spin) ** (1 / 3) + (1 - spin) ** (1 / 3))
    second = np.sqrt(3 * spin ** 2 + first ** 2)
    return 3 + second - np.sqrt((3 - first) * (3 + first + 2 * second))


def radiative_efficiency(spin):
    """epsilon = 1 - E_ISCO/mu for a thin disk truncated at the Kerr ISCO."""
    radius = kerr_isco_radius(spin)
    root = np.sqrt(radius)
    binding = (radius ** 2 - 2 * radius + spin * root) / (
        radius * np.sqrt(radius ** 2 - 3 * radius + 2 * spin * root))
    return 1 - binding


def efolding_time(spin):
    """tau = (epsilon/(1-epsilon)) t_Edd at f_Edd = 1.  COSM Eq. (5.52)."""
    efficiency = radiative_efficiency(spin)
    return efficiency / (1 - efficiency) * T_EDDINGTON


def cosmic_age(redshift, hubble=67.7, matter=0.31):
    """Age of a flat LCDM universe, analytic in the matter + Lambda era."""
    lam = 1 - matter
    rate = hubble * 1e3 / 3.0856775814913673e22
    return (2 / (3 * rate * np.sqrt(lam))
            * np.arcsinh(np.sqrt(lam / matter) * (1 + redshift) ** -1.5))


def check_eddington_time():
    """t_Edd = sigma_T c / (4 pi G m_p) = 0.450 Gyr, mass independent."""
    assert abs(T_EDDINGTON / GYR - 0.450) < 0.002, T_EDDINGTON / GYR


def check_efficiency_table():
    """The spin-efficiency table is built from the Kerr ISCO, not transcribed."""
    for spin, radius, efficiency in [(0.0, 6.0, 0.0572),
                                     (0.93, 2.104, 0.1735),
                                     (0.998, 1.237, 0.3210)]:
        assert abs(kerr_isco_radius(spin) - radius) < 1e-3, spin
        assert abs(radiative_efficiency(spin) - efficiency) < 5e-4, spin
    schwarzschild = radiative_efficiency(0.0)
    assert abs(schwarzschild - (1 - np.sqrt(8 / 9))) < 1e-9, schwarzschild


def check_extremal_efficiency_is_the_quoted_value():
    """COSM's epsilon = 0.42 at a = 0.998 is really the extremal a -> 1 limit.

    At a = 1 the Boyer-Lindquist ISCO radius degenerates onto the horizon at
    r = GM/c^2, exactly the radius COSM's text quotes, and the binding energy
    there is 0/0 with limit 1/sqrt(3).  So 0.42 = 1 - 1/sqrt(3) is the extremal
    number, and the correct value at a = 0.998 is 0.321.
    """
    assert abs(kerr_isco_radius(1.0) - 1.0) < 1e-6
    extremal = 1 - 1 / np.sqrt(3)
    assert abs(extremal - 0.4226) < 1e-4, extremal
    assert abs(radiative_efficiency(1 - 1e-11) - extremal) < 1e-3
    assert abs(radiative_efficiency(0.998) - 0.321) < 1e-3
    # the printed 3e8 yr e-folding time follows from the extremal value, not 0.998
    assert abs(extremal / (1 - extremal) * T_EDDINGTON / GYR - 0.329) < 0.002
    assert abs(efolding_time(0.998) / GYR - 0.213) < 0.002


def check_the_extremal_limit_is_a_cube_root_cusp():
    """epsilon -> 1 - 1/sqrt(3) - (2^(2/3)/sqrt(3)) (1-a)^(1/3).

    Derived here, not in COSM.  The cusp is why depsilon/da diverges at
    extremality, which is COSM's own remark that "epsilon has a steep
    dependence on a for a -> 1", and it is why a = 0.998 and a = 1 give
    visibly different efficiencies despite differing in spin by 0.2 percent.
    """
    extremal = 1 - 1 / np.sqrt(3)
    coefficient = 2 ** (2 / 3) / np.sqrt(3)
    for exponent in (7, 9, 11):
        gap = 10.0 ** -exponent
        measured = (extremal - radiative_efficiency(1 - gap)) / gap ** (1 / 3)
        assert abs(measured / coefficient - 1) < 0.01, (exponent, measured)
    # the cusp has infinite slope, so spin near unity is not a small correction
    near = (radiative_efficiency(1 - 1e-6) - radiative_efficiency(1 - 2e-6)) / 1e-6
    assert near > 1e3, near


def check_spin_dominates_the_efolding_time():
    """Spinning up from a = 0 to a = 0.998 slows growth by nearly a decade."""
    ratio = efolding_time(0.998) / efolding_time(0.0)
    assert 7 < ratio < 8, ratio
    assert abs(efolding_time(0.0) / GYR - 0.0273) < 5e-4
    assert abs(efolding_time(0.93) / GYR - 0.0946) < 5e-4


def check_age_at_the_record_quasar():
    """z = 7.54 is 0.69 Gyr, and the quasar peak at z = 2 is nearly five times that."""
    early = cosmic_age(7.54) / GYR
    assert abs(early - 0.693) < 0.01, early
    assert abs(cosmic_age(0.0) / GYR - 13.8) < 0.1
    peak = cosmic_age(2.0) / GYR
    assert 4.5 < peak / early < 5.0, peak / early


def check_required_seed_mass():
    """The seed needed to reach 1e9 M_sun by z = 7.54, as a function of spin.

    This is the argument: at the magnetohydrodynamic equilibrium spin the
    requirement lands above the direct-collapse range, so the two do not meet.
    """
    budget = cosmic_age(7.54)
    seeds = {spin: 1e9 * np.exp(-budget / efolding_time(spin))
             for spin in (0.0, 0.93, 0.998)}
    assert seeds[0.0] < 1.0, seeds[0.0]
    assert 6e5 < seeds[0.93] < 7e5, seeds[0.93]
    assert 3e7 < seeds[0.998] < 5e7, seeds[0.998]
    direct_collapse_max = 1e5
    assert seeds[0.93] > direct_collapse_max, "the gap is the whole problem"
    shortfall = seeds[0.93] / direct_collapse_max
    assert 5 < shortfall < 10, shortfall     # "marginally insufficient"
    assert seeds[0.998] / direct_collapse_max > 100   # not marginal at all


def check_efolds_available():
    """23 e-folds at a = 0, 2.3 at the extremal efficiency COSM quotes."""
    budget = cosmic_age(7.54)
    assert abs(budget / (0.03 * GYR) - 23) < 0.5
    assert abs(budget / (0.3 * GYR) - 2.3) < 0.05
    assert np.exp(budget / (0.3 * GYR)) < 15      # a factor of ten, not 1e10
    assert np.exp(budget / efolding_time(0.998)) < 40


def check_feedback_energy_exceeds_galaxy_binding_energy():
    """E/E_G = (eps/(1-eps))(M_bh/M)(sigma/c)^-2 = 250.  COSM Eq. (5.31)."""
    efficiency = 0.1
    dispersion = 200e3
    ratio = (efficiency / (1 - efficiency) * 1e-3 * (dispersion / C) ** -2)
    assert abs(ratio - 250) < 2, ratio
    assert ratio > 1, "growth releases more energy than binds the host"


# --- Bondi accretion and nuclear length scales, COSM Sec. 5.2.1, 5.3 ---

BONDI_FIDUCIAL_DENSITY = 7.116e-18      # kg/m^3, implied by COSM Eq. (5.13)


def bondi_rate(mass, sound_speed, density):
    """Mdot_B = 4 pi G^2 M^2 rho / c_s^3.  COSM Eq. (5.13) at lambda = 1."""
    return 4 * np.pi * G ** 2 * mass ** 2 * density / sound_speed ** 3


def check_bondi_rate_is_the_bondi_sphere_flux():
    """Eq. (5.13) is lambda = 1 in Eq. (5.12), i.e. 4 pi r_B^2 c_s rho."""
    mass, sound, density = 1e8 * MSUN, 100e3, BONDI_FIDUCIAL_DENSITY
    radius = G * mass / sound ** 2
    flux = 4 * np.pi * radius ** 2 * sound * density
    assert abs(flux / bondi_rate(mass, sound, density) - 1) < 1e-12
    quoted = 2.5e2 * MSUN / YEAR
    assert abs(bondi_rate(mass, sound, density) / quoted - 1) < 0.01


def check_bondi_scalings():
    """Mdot ~ M^2 and ~ c_s^-3, the two exponents that carry the argument."""
    base = bondi_rate(1e8 * MSUN, 100e3, 1e-18)
    assert abs(bondi_rate(2e8 * MSUN, 100e3, 1e-18) / base - 4) < 1e-9
    assert abs(bondi_rate(1e8 * MSUN, 200e3, 1e-18) / base - 1 / 8) < 1e-9
    assert abs(bondi_rate(1e8 * MSUN, 100e3, 2e-18) / base - 2) < 1e-9


def check_bondi_diverges_in_finite_time():
    """dM/dt = k M^2 blows up at t = 1/(k M_0); dM/dt = M/tau never does."""
    rate = sp.Function("M")
    time, k, tau, initial = sp.symbols("t k tau M_0", positive=True)
    func = sp.Function("M")(time)
    bondi = sp.dsolve(sp.Eq(func.diff(time), k * func ** 2), func,
                      ics={sp.Function("M")(0): initial}).rhs
    assert sp.simplify(bondi - initial / (1 - k * initial * time)) == 0
    blowup = sp.solve(sp.denom(sp.together(bondi)), time)[0]
    assert sp.simplify(blowup - 1 / (k * initial)) == 0
    eddington = sp.dsolve(sp.Eq(func.diff(time), func / tau), func,
                          ics={sp.Function("M")(0): initial}).rhs
    assert sp.simplify(eddington - initial * sp.exp(time / tau)) == 0
    assert sp.limit(eddington, time, sp.oo) == sp.oo      # but only at infinity


def check_bondi_eddington_crossover():
    """M_crit = c_s^3 m_p/(eps sigma_T c G rho): below it gas limits, above it light.

    Derived here, not in COSM.
    """
    efficiency, sound, density = 0.1, 100e3, BONDI_FIDUCIAL_DENSITY
    critical = (sound ** 3 * PROTON
                / (efficiency * THOMSON * C * G * density))
    # verify it really is where the two rates cross
    eddington = (4 * np.pi * G * critical * PROTON / (efficiency * THOMSON * C))
    assert abs(bondi_rate(critical, sound, density) / eddington - 1) < 1e-9
    assert 8e5 < critical / MSUN < 1e6, critical / MSUN
    # a 1e9 MBH is far above it, a 1e3 seed far below
    assert bondi_rate(1e9 * MSUN, sound, density) > 10 * eddington
    assert bondi_rate(1e3 * MSUN, sound, density) < 1e-5 * eddington


def check_influence_radius_ratio_is_a_speed_ratio():
    """r_i/r_s = (c/sigma)^2 identically, for any mass.  COSM Eq. (5.25)."""
    for solar in (1e6, 1e9):
        mass = solar * MSUN
        for dispersion in (150e3, 200e3, 300e3):
            schwarzschild = 2 * G * mass / C ** 2
            influence = 2 * G * mass / dispersion ** 2
            assert abs(influence / schwarzschild - (C / dispersion) ** 2) < 1e-9
    assert abs(2 * G * MSUN / C ** 2 * 1e2 - 2.954e5) < 10      # r_s in cm
    # the value COSM quotes for 1e9 M_sun needs an implausibly high dispersion
    needed = np.sqrt(2 * G * 1e9 * MSUN / (30 * PARSEC))
    assert needed / 1e3 > 500, needed / 1e3
    at_m_sigma = 2 * G * 1e9 * MSUN / (275e3) ** 2 / PARSEC
    assert 100 < at_m_sigma < 120, at_m_sigma


# --- The MBH mass ladder, COSM Sec. 5.3 ---

def check_s2_orbit_is_self_consistent():
    """S2's quoted P, e, r_p and M satisfy Kepler; the set is over-determined."""
    mass = 4e6 * MSUN
    period = 15.0 * YEAR
    semi = (G * mass * (period / (2 * np.pi)) ** 2) ** (1 / 3)
    assert abs(semi / AU - 1000) < 60, semi / AU
    periastron = semi * (1 - 0.88)
    schwarzschild = 2 * G * mass / C ** 2
    assert 1400 < periastron / schwarzschild < 2100, periastron / schwarzschild
    # and the orbit stays Newtonian: v_p/c is small
    speed = np.sqrt(G * mass * (1 + 0.88) / (semi * (1 - 0.88)))
    assert speed / C < 0.03, speed / C


def check_dispersion_profile_distinguishes_a_point_mass():
    """sigma -> 0 for a cusp with gamma < 2, sigma ~ r^-1/2 with a point mass."""
    radius = sp.symbols("r", positive=True)
    for slope in (sp.Rational(1, 2), 1, sp.Rational(3, 2)):
        enclosed = radius ** (3 - slope)                # M(<r) for rho ~ r^-gamma
        cusp = sp.sqrt(enclosed / radius)
        assert sp.limit(cusp, radius, 0, "+") == 0, slope
    central = sp.sqrt((1 + radius ** (3 - 1)) / radius)  # point mass plus cusp
    assert sp.limit(central, radius, 0, "+") == sp.oo
    leading = sp.limit(central * sp.sqrt(radius), radius, 0, "+")
    assert leading == 1                                  # exactly the r^-1/2 branch


def check_ladder_error_budget():
    """0.3, 0.4 and 0.5 dex are factors of 2.0, 2.5 and 3.2."""
    assert abs(10 ** 0.3 - 2.0) < 0.01
    assert abs(10 ** 0.4 - 2.5) < 0.02
    assert abs(10 ** 0.5 - 3.16) < 0.01
    # COSM's "factor of three at most" is the single worst rung, not the sum
    assert 10 ** np.sqrt(0.3 ** 2 + 0.5 ** 2 + 0.4 ** 2) > 4.5


def check_influence_radius_limits_direct_measurement():
    """1 mas resolves 0.49 pc at 100 Mpc, and r_i of a typical MBH is ~1.7 pc.

    COSM's "well resolved within ~100 Mpc" follows once "well resolved" is made
    explicit as a few resolution elements across r_i, which is the step the text
    leaves implicit.
    """
    milliarcsecond = 1e-3 / 206264.806
    assert abs(milliarcsecond * 100e6 - 0.485) < 0.01          # pc at 100 Mpc
    # M-sigma gives the dispersion of a typical 1e6 M_sun host
    dispersion = 200e3 * (1e6 / 1.9e8) ** (1 / 5.1)
    assert 65e3 < dispersion < 80e3, dispersion
    influence = 2 * G * 1e6 * MSUN / dispersion ** 2 / PARSEC
    assert 1.5 < influence < 1.9, influence
    one_element = influence / milliarcsecond / 1e6              # Mpc
    assert 300 < one_element < 400, one_element
    assert 90 < one_element / 3 < 140, one_element / 3          # COSM's 100 Mpc


CHECKS = [
    ("COSM Eq. (5.1)   is algebraically FH Eq. (6.1) of layer 01",
     check_characteristic_frequency_matches_layer_one),
    ("COSM Eq. (5.1)   1 kHz at 10 Msun and 1e4 Hz at 1 Msun agree",
     check_characteristic_frequency_normalisations_agree),
    ("COSM Eq. (4.117) B is the (64/5) mu M^2 of layer 02",
     check_hardening_coefficient_is_peters),
    ("COSM Eq. (4.118) crossover separation and lifetime, 30+30",
     check_crossover_separation_and_lifetime),
    ("COSM Eq. (4.119) a^2 against a^-3: the crossover is a bottleneck",
     check_the_crossover_is_a_bottleneck),
    ("COSM Sec. 4.3.3  heavier binaries clear the bottleneck faster",
     check_heavier_binaries_merge_more_easily),
    ("COSM Sec. 4.3.3  eccentricity shortens the bottleneck via F(e)",
     check_eccentricity_shortens_the_bottleneck),
    ("COSM Eq. (5.22)  Newtonian efficiency 1/(4 beta)",
     check_newtonian_radiative_efficiency),
    ("COSM Sec. 5.2.3  epsilon = 1 - sqrt(8/9), the layer 04 anchor",
     check_relativistic_efficiency_is_the_isco_binding_energy),
    ("COSM Eq. (5.50)  t_Edd = 0.45 Gyr and the mass cancels",
     check_eddington_timescale),
    ("COSM Eq. (5.51)  higher efficiency means slower growth",
     check_efficiency_slows_growth),
    ("COSM Eq. (5.52)  t_Edd = sigma_T c/(4 pi G m_p) = 0.450 Gyr",
     check_eddington_time),
    ("COSM Eq. (5.53)  the spin-efficiency table, from the Kerr ISCO",
     check_efficiency_table),
    ("COSM Eq. (5.54)  epsilon = 0.42 is the extremal limit, not a = 0.998",
     check_extremal_efficiency_is_the_quoted_value),
    ("derived        the extremal limit is a (1-a)^(1/3) cusp",
     check_the_extremal_limit_is_a_cube_root_cusp),
    ("COSM Eq. (5.52)  spin slows growth by a factor of 7.8",
     check_spin_dominates_the_efolding_time),
    ("COSM Sec. 5.4.5  z = 7.54 is 0.69 Gyr; the quasar peak has 5x more",
     check_age_at_the_record_quasar),
    ("COSM Sec. 5.4.5  e-folds available: 23 at a = 0, 2.3 at a = 0.998",
     check_efolds_available),
    ("COSM Sec. 5.4.4  required seed exceeds the direct-collapse ceiling",
     check_required_seed_mass),
    ("COSM Eq. (5.13)  Bondi rate is the Bondi-sphere flux at lambda = 1",
     check_bondi_rate_is_the_bondi_sphere_flux),
    ("COSM Eq. (5.13)  Mdot ~ M^2 and ~ c_s^-3",
     check_bondi_scalings),
    ("COSM Sec. 5.2.1  Bondi diverges in finite time, Eddington does not",
     check_bondi_diverges_in_finite_time),
    ("derived        Bondi-Eddington crossover at 9e5 M_sun",
     check_bondi_eddington_crossover),
    ("COSM Eq. (5.25)  r_i/r_s = (c/sigma)^2 identically",
     check_influence_radius_ratio_is_a_speed_ratio),
    ("COSM Sec. 5.3.1  S2's period, eccentricity, periastron and mass agree",
     check_s2_orbit_is_self_consistent),
    ("COSM Eq. (5.28)  a point mass gives a rising sigma ~ r^-1/2",
     check_dispersion_profile_distinguishes_a_point_mass),
    ("COSM Sec. 5.3.3  the ladder's dex-to-factor budget",
     check_ladder_error_budget),
    ("COSM Sec. 5.3    1 mas limits direct masses to ~100 Mpc",
     check_influence_radius_limits_direct_measurement),
    ("COSM Eq. (5.31)  MBH growth outshines the host's binding energy by 250",
     check_feedback_energy_exceeds_galaxy_binding_energy),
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
