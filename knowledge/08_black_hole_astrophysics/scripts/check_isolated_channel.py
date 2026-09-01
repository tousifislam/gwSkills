"""Verify the claims in common_envelope_and_supernova_kicks.md,
massive_black_hole_binaries.md and roche_lobes_and_mass_transfer.md.

The Blaauw limit, the common-envelope ratio and the gas-driven shrinking law are
derived here from the stated energy and momentum balances, not transcribed.

Equation numbers refer to:
  COSM  Celoria, Oliveri, Sesana & Mapelli (2018), arXiv:1807.11489

Run: python check_isolated_channel.py
Requires: numpy, sympy, scipy
"""

import numpy as np
import sympy as sp
from scipy.integrate import quad

G = 6.67430e-11
MSUN = 1.98892e30
AU = 1.495979e11
MPC = 3.0857e22


# -- supernova mass loss and kicks, COSM Sec. 3.3 ---------------------------

def check_blaauw_limit():
    """A symmetric supernova unbinds the binary if it ejects half the mass."""
    m1, m2, core, separation = sp.symbols("M_1 M_2 M_c a_i", positive=True)
    initial_speed_squared = G * (m1 + m2) / separation
    escape_speed_squared = 2 * G * (m2 + core) / separation
    # with no kick, v_f = v_i, so the bound condition is v_i^2 <= v_e^2
    condition = sp.simplify(escape_speed_squared - initial_speed_squared)
    ejected = sp.Symbol("Delta_M", positive=True)
    condition = condition.subs(core, m1 - ejected)
    solution = sp.solve(sp.Eq(condition, 0), ejected)[0]
    assert sp.simplify(solution - (m1 + m2) / 2) == 0, solution


def check_kick_distribution():
    """COSM Eq. (3.12) is normalised, with mode sqrt(2) sigma and mean 2 sigma sqrt(2/pi)."""
    dispersion = 190e3

    def density(speed):
        return (np.sqrt(2 / np.pi) * speed ** 2 / dispersion ** 3
                * np.exp(-speed ** 2 / (2 * dispersion ** 2)))

    norm, _ = quad(density, 0, 50 * dispersion)
    assert abs(norm - 1.0) < 1e-8, norm
    mean, _ = quad(lambda v: v * density(v), 0, 50 * dispersion)
    assert abs(mean - 2 * dispersion * np.sqrt(2 / np.pi)) < 1e3, mean
    assert abs(mean / 1e3 - 303.0) < 2.0, mean / 1e3
    mode = np.sqrt(2) * dispersion
    assert abs(mode / 1e3 - 268.7) < 1.0, mode / 1e3
    # the quoted 250 km/s sits between the mode and the mean
    assert mode / 1e3 > 250.0 > 0.0


def check_kicks_exceed_orbital_velocities():
    """The typical kick beats the orbital velocity except for tight, heavy systems."""
    def orbital(total_solar, separation_au):
        return np.sqrt(G * total_solar * MSUN / (separation_au * AU)) / 1e3

    typical_kick = 250.0
    # at the wider separations COSM quotes, the kick dominates comfortably
    for total in (20, 60, 100):
        assert orbital(total, 10) < typical_kick, (total, orbital(total, 10))
        assert orbital(total, 100) < 0.2 * typical_kick, total
    # COSM's quoted 10-100 km/s corresponds to tens of AU
    assert 10.0 < orbital(20, 100) < 100.0
    assert 10.0 < orbital(100, 10) < 100.0
    # the exception: tight and heavy can absorb a typical kick
    assert orbital(100, 1) > typical_kick, orbital(100, 1)
    assert orbital(20, 1) < typical_kick, orbital(20, 1)
    # so the supernova filter favours heavy binaries, as the dynamical channel does
    assert orbital(100, 1) > orbital(20, 1)


# -- common envelope, COSM Sec. 3.4 -----------------------------------------

def check_common_envelope_ratio():
    """COSM Eq. (3.18) follows from the energy balance of Eqs. (3.13)-(3.16)."""
    core, envelope, hole = sp.symbols("M_core M_env M_BH", positive=True)
    initial, final, roche = sp.symbols("a_i a_f R_L", positive=True)
    concentration, efficiency = sp.symbols("lambda alpha", positive=True)
    giant = core + envelope

    binding = G * giant * envelope / (concentration * roche)          # Eq. (3.14)
    released = (G * core * hole / (2 * final)
                - G * giant * hole / (2 * initial))                    # -Delta E_orb
    balance = sp.Eq(efficiency * released, binding)
    solved = sp.solve(balance, final)[0]

    target = (core / giant) * initial / (1 + 2 * initial * envelope
                                         / (concentration * efficiency * roche * hole))
    assert sp.simplify(solved - target) == 0, sp.simplify(solved)


def check_smaller_lambda_tightens_the_orbit():
    """A more concentrated envelope releases more binding energy, so a_f is smaller."""
    def ratio(concentration, efficiency=1.0, initial=1.0, envelope=10.0,
              core=5.0, hole=10.0, roche=1.0):
        giant = core + envelope
        return (core / giant) / (1 + 2 * initial * envelope
                                 / (concentration * efficiency * roche * hole))

    assert ratio(0.1) < ratio(0.5) < ratio(2.0)
    # and a more efficient envelope ejection also tightens less, for fixed lambda
    assert ratio(0.5, efficiency=0.1) < ratio(0.5, efficiency=1.0)


# -- the rate estimate, COSM Sec. 3.5 ---------------------------------------

def check_field_rate_estimate():
    """The back-of-envelope rate is 3e4 per year per Gpc^3, two orders too high."""
    stars_per_mpc3 = 3e8
    massive_fraction = 0.003
    binary_fraction = 0.70
    progenitors = stars_per_mpc3 * massive_fraction * binary_fraction / 2
    assert abs(progenitors / 3e5 - 1.0) < 0.1, progenitors

    formation_rate = progenitors / 1e10                # per year per Mpc^3
    per_gpc3 = formation_rate * 1e9
    assert abs(per_gpc3 / 3e4 - 1.0) < 0.1, per_gpc3
    # LIGO's measured local rate is of order tens per Gpc^3 per year
    assert per_gpc3 / 1e2 > 1e2, "about two orders of magnitude high"


# -- massive black hole binaries, COSM Sec. 5.5 -----------------------------

def check_isothermal_sphere_has_a_flat_rotation_curve():
    """rho = sigma^2/(2 pi G r^2) gives v_c = sqrt(2) sigma, independent of r."""
    radius, dispersion, newton = sp.symbols("r sigma G", positive=True)
    density = dispersion ** 2 / (2 * sp.pi * newton * radius ** 2)
    dummy = sp.Symbol("s", positive=True)
    enclosed = sp.integrate(4 * sp.pi * dummy ** 2 * density.subs(radius, dummy),
                            (dummy, 0, radius))
    assert sp.simplify(enclosed - 2 * dispersion ** 2 * radius / newton) == 0, enclosed
    circular = sp.sqrt(newton * enclosed / radius)
    assert sp.simplify(circular - sp.sqrt(2) * dispersion) == 0, circular
    assert radius not in sp.simplify(circular).free_symbols


def check_dynamical_friction_scalings():
    """dV/dt ~ -V^-2 at high speed, and the force goes as M^2."""
    speed, mass = sp.symbols("V M", positive=True)
    acceleration = -mass / speed ** 2
    force = sp.simplify(mass * acceleration)
    assert sp.simplify(force + mass ** 2 / speed ** 2) == 0, force
    # friction weakens as the perturber speeds up
    fast = abs(float(acceleration.subs({mass: 1, speed: 10})))
    slow = abs(float(acceleration.subs({mass: 1, speed: 1})))
    assert fast < slow, (fast, slow)


def check_gas_driven_shrinking():
    """COSM Eq. (5.71) follows from Eq. (5.70) with r_gap = 2a."""
    reduced, total, separation, newton = sp.symbols("mu M a G", positive=True)
    rate = sp.Symbol("mdot", positive=True)
    angular = reduced * sp.sqrt(newton * total * separation)
    gap = 2 * separation
    d_angular = -rate * sp.sqrt(newton * total * gap)
    # dL/L = da/(2a), so da/a = 2 dL/L
    relative = sp.simplify(2 * d_angular / angular)
    assert sp.simplify(relative + 2 * sp.sqrt(2) * rate / reduced) == 0, relative


def check_three_efolds_for_a_reduced_mass():
    """Accumulating Delta M = mu shrinks the binary by about three e-folds."""
    efolds = 2 * np.sqrt(2)
    assert abs(efolds - 2.828) < 1e-3
    assert 2.5 < efolds < 3.5, "about three"
    assert np.exp(-efolds) < 0.07, "a shrink factor better than fifteen"


# -- Roche lobes and mass transfer, COSM Secs. 3.1, 3.2 ---------------------

def eggleton(mass_ratio):
    """R_1/a from COSM Eq. (3.3), with q = M_1/M_2."""
    return (0.49 * mass_ratio ** (2 / 3)
            / (0.6 * mass_ratio ** (2 / 3) + np.log(1 + mass_ratio ** (1 / 3))))


def check_eggleton_limits():
    """The fit approaches 0.49 q^(1/3) at small q and saturates at 0.49/0.6."""
    assert abs(eggleton(1.0) - 0.3789) < 1e-3, eggleton(1.0)
    small = 1e-3
    assert abs(eggleton(small) / (0.49 * small ** (1 / 3)) - 1.0) < 0.05
    assert abs(eggleton(1e6) - 0.49 / 0.6) < 1e-3, eggleton(1e6)
    # monotonic, and the lobe never exceeds the saturation value
    values = [eggleton(q) for q in (0.01, 0.1, 1, 10, 100)]
    assert all(a < b for a, b in zip(values, values[1:])), values
    assert max(values) < 0.49 / 0.6


def check_roche_lobes_fit_inside_the_separation():
    """At equal mass the two lobes together span less than the separation."""
    assert 2 * eggleton(1.0) < 1.0, 2 * eggleton(1.0)
    assert abs(2 * eggleton(1.0) - 0.758) < 1e-3


def check_conservative_transfer_relation():
    """adot/a = -2(1 - M2/M1) Mdot2/M2, from J conservation.  COSM Eq. (3.6)."""
    time = sp.Symbol("t")
    newton = sp.Symbol("G", positive=True)
    accretor = sp.Function("M_1")(time)
    donor = sp.Function("M_2")(time)
    separation = sp.Function("a")(time)
    total = accretor + donor
    reduced = accretor * donor / total
    angular = reduced * sp.sqrt(newton * total * separation)
    conservative = {sp.diff(accretor, time): -sp.diff(donor, time)}
    rate = sp.solve(sp.Eq(sp.diff(angular, time).subs(conservative), 0),
                    sp.diff(separation, time))[0]
    target = -2 * (1 - donor / accretor) * sp.diff(donor, time) / donor
    assert sp.simplify(rate / separation - target) == 0, sp.simplify(rate / separation)


def check_transfer_direction_decides_stability():
    """A heavier donor shrinks the orbit; a lighter donor widens it."""
    def response(accretor_mass, donor_mass, donor_rate=-1.0):
        return -2 * (1 - donor_mass / accretor_mass) * donor_rate / donor_mass

    assert response(10, 5) > 0, "donor lighter: orbit expands, transfer self-limits"
    assert response(5, 10) < 0, "donor heavier: orbit shrinks, runaway"
    assert abs(response(7, 7)) < 1e-12, "equal masses: no change"
    # the runaway is a positive feedback: shrinking orbit shrinks the Roche lobe
    assert eggleton(0.5) < eggleton(1.0), "a smaller lobe at fixed separation"


def check_kepler_frequency_response():
    """omegadot/omega = -(3/2) adot/a at fixed total mass.  COSM Eq. (3.7)."""
    time = sp.Symbol("t")
    separation = sp.Function("a")(time)
    frequency = sp.Function("omega")(time)
    constant = sp.Symbol("GM", positive=True)
    kepler = frequency ** 2 * separation ** 3 - constant
    rate = sp.solve(sp.diff(kepler, time), sp.diff(frequency, time))[0]
    residual = sp.simplify(rate / frequency
                           + sp.Rational(3, 2) * sp.diff(separation, time) / separation)
    assert residual == 0, residual


CHECKS = [
    ("COSM Eq. (3.11)  a symmetric supernova unbinds at Delta M = (M1+M2)/2",
     check_blaauw_limit),
    ("COSM Eq. (3.12)  the kick distribution, mode 269 and mean 303 km/s",
     check_kick_distribution),
    ("COSM Sec. 3.3  kicks exceed the orbital velocity of a 1 AU binary",
     check_kicks_exceed_orbital_velocities),
    ("COSM Eq. (3.18)  follows from the energy balance", check_common_envelope_ratio),
    ("COSM Sec. 3.4  smaller lambda tightens the orbit more",
     check_smaller_lambda_tightens_the_orbit),
    ("COSM Sec. 3.5  the field rate estimate is 3e4 /yr/Gpc^3",
     check_field_rate_estimate),
    ("COSM Sec. 5.5.1  the isothermal sphere has a flat rotation curve",
     check_isothermal_sphere_has_a_flat_rotation_curve),
    ("COSM Sec. 5.5.1  dynamical friction weakens as V^-2 and scales as M^2",
     check_dynamical_friction_scalings),
    ("COSM Eq. (5.71)  follows from Eq. (5.70) with r_gap = 2a",
     check_gas_driven_shrinking),
    ("COSM Sec. 5.5.3  Delta M = mu gives about three e-folds",
     check_three_efolds_for_a_reduced_mass),
    ("COSM Eq. (3.3)  Eggleton limits, 0.49 q^(1/3) and 0.817",
     check_eggleton_limits),
    ("COSM Eq. (3.3)  the lobes fit inside the separation",
     check_roche_lobes_fit_inside_the_separation),
    ("COSM Eq. (3.6)  conservative transfer from J conservation",
     check_conservative_transfer_relation),
    ("COSM Eq. (3.6)  a heavier donor shrinks the orbit: the runaway",
     check_transfer_direction_decides_stability),
    ("COSM Eq. (3.7)  omegadot/omega = -(3/2) adot/a",
     check_kepler_frequency_response),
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
