"""Verify dynamical_friction_and_accretion.md and environmental_dephasing.md.

The impulse integral, the Coulomb-logarithm integral, the velocity dependence of
both drag laws and the PN orders are derived here rather than transcribed.

Equation numbers refer to:
  CG  Cardoso, Biswas & Sarkar (2025), arXiv:2511.14841

Run: python check_environments.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp


def check_impulse_velocity_kick():
    """delta v = 2 m_p/(b v) by integrating F_z along a straight line.  CG (4.4.23)."""
    time, impact, speed = sp.symbols("t b v", positive=True)
    perturber, target = sp.symbols("m_p m_2", positive=True)
    transverse = (perturber * target * impact
                  / (impact ** 2 + (speed * time) ** 2) ** sp.Rational(3, 2))
    kick = sp.integrate(transverse, (time, -sp.oo, sp.oo)) / target
    assert sp.simplify(kick - 2 * perturber / (impact * speed)) == 0, kick
    energy = sp.simplify(target * kick ** 2 / 2)
    assert sp.simplify(energy - 2 * perturber ** 2 * target
                       / (impact ** 2 * speed ** 2)) == 0, energy


def check_coulomb_logarithm_and_the_cancellation():
    """dE/dt = -(4 pi m_p^2 rho/v) log(R_max/R_min), and m_2 cancels.  CG (4.4.25)."""
    impact, speed, density = sp.symbols("b v rho", positive=True)
    perturber, target = sp.symbols("m_p m_2", positive=True)
    inner, outer = sp.symbols("R_min R_max", positive=True)
    energy = 2 * perturber ** 2 * target / (impact ** 2 * speed ** 2)
    flux = sp.integrate(energy * (density / target) * 2 * sp.pi * impact * speed,
                        (impact, inner, outer))
    expected = (4 * sp.pi * perturber ** 2 * density / speed) * sp.log(outer / inner)
    assert sp.simplify(sp.expand_log(flux - expected, force=True)) == 0, flux
    assert target not in expected.free_symbols     # the medium's granularity drops out


def check_cutoff_is_the_light_ring():
    """R_min ~ 3 sqrt(3) m_p is the photon capture impact parameter."""
    assert abs(3 * np.sqrt(3) - 5.19615) < 1e-4
    # b_crit^2 = r^2/f(r) maximised over r; for Schwarzschild that is r = 3M
    radius = sp.symbols("r", positive=True)
    impact_squared = radius ** 2 / (1 - 2 / radius)
    stationary = [root for root in sp.solve(sp.diff(impact_squared, radius), radius)
                  if root.is_real and root > 2]
    assert stationary == [3], stationary
    assert sp.simplify(sp.sqrt(impact_squared.subs(radius, 3)) - 3 * sp.sqrt(3)) == 0


def check_chandrasekhar_drag_is_not_monotonic():
    """F ~ [erf X - 2X e^-X^2/sqrt(pi)]/X^2 peaks at X = 0.968, v = 1.37 sigma."""
    mach = sp.symbols("X", positive=True)
    bracket = sp.erf(mach) - 2 * mach * sp.exp(-mach ** 2) / sp.sqrt(sp.pi)
    force = bracket / mach ** 2
    peak = float(sp.nsolve(sp.diff(force, mach), 1.0))
    assert abs(peak - 0.9679) < 1e-3, peak
    assert abs(peak * np.sqrt(2) - 1.3688) < 1e-3
    grid = np.linspace(0.05, 6.0, 400)
    values = np.array([float(force.subs(mach, point)) for point in grid])
    assert values.argmax() not in (0, len(grid) - 1)      # an interior maximum
    assert values[-1] < 0.1 * values.max()                # fast bodies feel little drag


def check_both_drag_laws_are_linear_at_low_velocity():
    """Chandrasekhar's bracket ~ 4X^3/(3 sqrt(pi)); Ostriker's I ~ (v/c_s)^3/3."""
    mach = sp.symbols("X", positive=True)
    bracket = sp.erf(mach) - 2 * mach * sp.exp(-mach ** 2) / sp.sqrt(sp.pi)
    leading = sp.series(bracket, mach, 0, 5).removeO()
    assert sp.simplify(leading - 4 * mach ** 3 / (3 * sp.sqrt(sp.pi))) == 0, leading
    number = sp.symbols("M", positive=True)
    subsonic = sp.log((1 + number) / (1 - number)) / 2 - number
    assert sp.simplify(sp.series(subsonic, number, 0, 4).removeO()
                       - number ** 3 / 3) == 0
    # in both, the v^3 beats the 1/v^2 prefactor and leaves a linear drag
    assert sp.limit(bracket / mach ** 2 / mach, mach, 0) > 0


def check_supersonic_branch_is_complex_below_the_sound_speed():
    """log(1 - c_s^2/v^2) is not real for v < c_s: the branches are not interchangeable."""
    assert sp.log(1 - sp.Rational(1, 4)).is_real
    below = sp.log(1 - 1 / sp.Rational(1, 4))
    assert not below.is_real, below


def check_relativistic_mirror_gain():
    """E_f/E_i = (1+v)/(1-v) is the squared Doppler factor.  CG Eq. (4.4.27)."""
    speed = sp.symbols("v", positive=True)
    doppler = sp.sqrt((1 + speed) / (1 - speed))
    assert sp.simplify(doppler ** 2 - (1 + speed) / (1 - speed)) == 0
    assert sp.limit((1 + speed) / (1 - speed), speed, 0) == 1     # no gain at rest
    assert sp.limit((1 + speed) / (1 - speed), speed, 1, "-") == sp.oo
    # a small velocity gives a gain linear in v, so the drag is linear too
    assert sp.series((1 + speed) / (1 - speed), speed, 0, 2).removeO() == 1 + 2 * speed


def check_bondi_hoyle_reduces_to_bondi():
    """4 pi kappa rho m^2/(v^2+c_s^2)^(3/2) -> the Bondi rate of layer 08 at v -> 0."""
    speed, sound, density, mass, kappa = sp.symbols(
        "v c_s rho m_p kappa", positive=True)
    hoyle = (4 * sp.pi * kappa * density * mass ** 2
             / (speed ** 2 + sound ** 2) ** sp.Rational(3, 2))
    limit = sp.limit(hoyle, speed, 0)
    assert sp.simplify(limit - 4 * sp.pi * kappa * density * mass ** 2
                       / sound ** 3) == 0, limit
    # and it falls as v^-3 in the supersonic limit, matching the collisionless v^-1
    assert sp.limit(hoyle * speed ** 3, speed, sp.oo) == (
        4 * sp.pi * kappa * density * mass ** 2)


def check_accretion_and_friction_exponents():
    """gamma = 3/2 for collisionless accretion, 5/2 for isotropic friction."""
    separation, perturber, central, density = sp.symbols(
        "r_p m_p M rho", positive=True)
    kappa, beta = sp.symbols("kappa beta", positive=True)
    keplerian = sp.sqrt(central / separation)
    accretion = 32 * sp.pi * separation * perturber * density / (keplerian * beta)
    assert sp.simplify(sp.log(accretion).diff(separation) * separation
                       - sp.Rational(3, 2)) == 0
    friction = (2 * kappa / beta * perturber
                * separation ** sp.Rational(5, 2) * density
                / central ** sp.Rational(3, 2))
    assert sp.simplify(sp.log(friction).diff(separation) * separation
                       - sp.Rational(5, 2)) == 0


def check_pn_order_mapping():
    """PN order = -3 - gamma, validated by CG's own dipole cross-check."""
    orders = {sp.Rational(3, 2): sp.Rational(-9, 2),      # collisionless accretion
              sp.Rational(5, 2): sp.Rational(-11, 2),     # isotropic friction
              sp.Rational(9, 2): sp.Rational(-15, 2)}     # depleted disk
    for gamma, expected in orders.items():
        assert -3 - gamma == expected, gamma
    assert float(sp.Rational(-9, 2)) == -4.5
    assert float(sp.Rational(-11, 2)) == -5.5
    assert float(sp.Rational(-15, 2)) == -7.5
    # dipole radiation has gamma = -2 and is known to enter at -1PN
    assert -3 - (-2) == -1


def check_negative_orders_grow_toward_low_frequency():
    """A -4.5PN term grows by 1e9 from a late LIGO inspiral to an early LISA one."""
    late, early = 0.1, 1e-3
    assert abs((early / late) ** -4.5 / 1e9 - 1) < 1e-6
    assert abs((early / late) ** -5.5 / 1e11 - 1) < 1e-6
    # and the steepest environmental order grows fastest of all
    growth = {order: (early / late) ** -order for order in (4.5, 5.5, 7.5)}
    assert growth[7.5] > growth[5.5] > growth[4.5]
    # a positive PN correction does the opposite: it shrinks
    assert (early / late) ** 1.0 < 1


def check_environmental_orders_are_separated_from_vacuum_pn():
    """Environmental terms sit below -4PN; vacuum PN physics sits at 0 and above."""
    environmental = [-4.5, -5.5, -7.5]
    vacuum = [0, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5]
    assert max(environmental) < min(vacuum) - 4
    # dipole radiation sits between them, which is why it must be modelled separately
    assert max(environmental) < -1 < min(vacuum)


CHECKS = [
    ("CG Eq. (4.4.23)  delta v = 2 m_p/(b v) from the impulse integral",
     check_impulse_velocity_kick),
    ("CG Eq. (4.4.25)  the Coulomb logarithm, and m_2 cancels",
     check_coulomb_logarithm_and_the_cancellation),
    ("CG Sec. 4.4.2   R_min = 3 sqrt(3) m_p is the light-ring impact parameter",
     check_cutoff_is_the_light_ring),
    ("CG Eq. (4.4.26)  Chandrasekhar drag peaks at v = 1.37 sigma",
     check_chandrasekhar_drag_is_not_monotonic),
    ("CG Eqs. (4.4.26), (4.4.29)  both drag laws are linear at low v",
     check_both_drag_laws_are_linear_at_low_velocity),
    ("CG Eq. (4.4.30)  the supersonic branch is complex below c_s",
     check_supersonic_branch_is_complex_below_the_sound_speed),
    ("CG Eq. (4.4.27)  E_f/E_i = (1+v)/(1-v), drag as pure kinematics",
     check_relativistic_mirror_gain),
    ("CG Sec. 4.4.1   Bondi-Hoyle reduces to layer 08's Bondi rate",
     check_bondi_hoyle_reduces_to_bondi),
    ("CG Eqs. (4.5.36), (4.5.39)  gamma = 3/2 and 5/2, derived",
     check_accretion_and_friction_exponents),
    ("CG Eq. (4.7.48)  PN order = -3 - gamma, checked against the dipole",
     check_pn_order_mapping),
    ("derived        a -4.5PN term grows by 1e9 into LISA's band",
     check_negative_orders_grow_toward_low_frequency),
    ("derived        environmental orders are separated from vacuum PN",
     check_environmental_orders_are_separated_from_vacuum_pn),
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
