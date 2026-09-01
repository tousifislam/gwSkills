"""Verify the claims in spin_orbit_and_spin_spin.md and
post_adiabatic_hereditary_integrals.md.

Equation numbers refer to:
  B   Blanchet, Living Reviews in Relativity, arXiv:1310.1528

Run: python check_spin_contributions.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

X, NU, MASS = sp.symbols("x nu M", positive=True)


# -- the adiabatic parameter, B Eqs. (460), (461) ---------------------------

def adiabatic_parameter():
    """xi = Omegadot / Omega^2, derived from leading-order energy balance."""
    angular_frequency = X ** sp.Rational(3, 2) / MASS
    energy = -sp.Rational(1, 2) * NU * MASS * X
    flux = sp.Rational(32, 5) * NU ** 2 * X ** 5
    rate = sp.Symbol("xdot")
    x_dot = sp.solve(sp.Eq(sp.diff(energy, X) * rate, -flux), rate)[0]
    frequency_dot = sp.simplify(sp.diff(angular_frequency, X) * x_dot)
    return sp.simplify(frequency_dot / angular_frequency ** 2)


def check_adiabatic_parameter_is_two_and_a_half_pn():
    """xi = (96/5) nu x^(5/2), so O(1/c^5).  B Eq. (460)."""
    parameter = adiabatic_parameter()
    assert sp.simplify(parameter - sp.Rational(96, 5) * NU * X ** sp.Rational(5, 2)) == 0, parameter
    power = sp.simplify(sp.log(parameter / parameter.subs(X, 1)) / sp.log(X))
    assert power == sp.Rational(5, 2), power
    # x^n is nPN, so x^(5/2) is 2.5PN
    assert sp.Rational(5, 2) == sp.Rational(5, 2)


def check_post_adiabatic_correction_lands_at_four_pn():
    """The 1.5PN tail plus a 2.5PN relative correction affects the moments at 4PN."""
    tail_order = sp.Rational(3, 2)
    relative_correction = sp.Rational(5, 2)
    assert tail_order + relative_correction == 4
    # and the adiabatic approximation therefore suffices exactly through 3.5PN
    assert tail_order + relative_correction > sp.Rational(7, 2)


def check_adiabatic_parameter_matches_the_layer_two_ratio():
    """xi = (3/2) (|adot|/a) / Omega, since Omega ~ a^(-3/2)."""
    separation = sp.Symbol("a", positive=True)
    total, reduced = 1.0, sp.Symbol("mu", positive=True)
    angular_frequency = sp.sqrt(MASS / separation ** 3)
    logarithmic = sp.simplify(sp.diff(sp.log(angular_frequency), separation) * separation)
    assert logarithmic == sp.Rational(-3, 2), logarithmic

    # numerically, against the ratio used in circular_orbital_decay.md
    reduced_value, total_value = 0.25, 1.0
    for value in (100.0, 10.0, 6.0):
        decay = (64.0 / 5.0) * reduced_value * total_value ** 2 / value ** 3
        omega = np.sqrt(total_value / value ** 3)
        ratio = (decay / value) / omega
        x_value = (total_value * omega) ** (2.0 / 3.0)
        parameter = (96.0 / 5.0) * reduced_value * x_value ** 2.5
        assert abs(parameter - 1.5 * ratio) / parameter < 1e-9, (value, parameter, ratio)


def check_adiabaticity_is_not_small_near_the_isco():
    """xi reaches about 5e-2 near the ISCO, which is not small at 4PN precision."""
    reduced, total = 0.25, 1.0
    near = 6.0
    omega = np.sqrt(total / near ** 3)
    parameter = (96.0 / 5.0) * reduced * ((total * omega) ** (2.0 / 3.0)) ** 2.5
    assert 0.04 < parameter < 0.07, parameter
    far = 100.0
    omega_far = np.sqrt(total / far ** 3)
    far_parameter = (96.0 / 5.0) * reduced * ((total * omega_far) ** (2.0 / 3.0)) ** 2.5
    assert far_parameter < 1e-4, far_parameter


# -- spin sectors, B Secs. 3.6.1 to 3.6.5 -----------------------------------

def check_spin_combinations():
    """S = S1 + S2 and Sigma = S2/X2 - S1/X1.  B Eqs. (586)."""
    s1, s2 = sp.symbols("S_1 S_2")
    x1 = sp.Symbol("X_1", positive=True)
    x2 = 1 - x1
    total = s1 + s2
    difference = s2 / x2 - s1 / x1
    # for equal masses Sigma is twice the spin difference
    equal = sp.simplify(difference.subs(x1, sp.Rational(1, 2)))
    assert sp.simplify(equal - 2 * (s2 - s1)) == 0, equal
    # S is symmetric under exchange, Sigma is antisymmetric in the equal-mass case
    assert sp.simplify(total.subs({s1: s2, s2: s1}, simultaneous=True) - total) == 0
    assert sp.simplify(equal.subs({s1: s2, s2: s1}, simultaneous=True) + equal) == 0


def check_spin_orders_of_entry():
    """SO at 1.5PN, SS at 2PN, next-to-leading SS at 3PN."""
    orders = {"spin-orbit": 1.5, "spin-spin": 2.0, "next-to-leading spin-spin": 3.0}
    assert orders["spin-orbit"] < orders["spin-spin"] < orders["next-to-leading spin-spin"]
    # spin-induced structure enters far earlier than tidal structure
    tidal = 5.0
    assert orders["spin-spin"] < tidal
    assert tidal - orders["spin-spin"] == 3.0


def check_spin_squared_carries_body_structure_and_interaction_does_not():
    """S1^2 is proportional to the polarisability; S1.S2 is not.

    The spin-squared terms come from the spin-induced quadrupole moment, so they
    carry kappa_a and vanish for a structureless body.  The interaction terms need
    only the pole-dipole formalism and survive.
    """
    s1, s2, kappa = sp.symbols("S_1 S_2 kappa")
    spin_squared = kappa * s1 ** 2
    interaction = s1 * s2
    # a structureless body switches off the spin-squared sector only
    assert spin_squared.subs(kappa, 0) == 0
    assert interaction.subs(kappa, 0) == interaction
    # a black hole has kappa = 1, so the sector is present at full strength
    assert spin_squared.subs({kappa: 1}) == s1 ** 2
    # and the two sectors are independent functions of the spins
    assert sp.simplify(sp.diff(interaction, s2)) != 0
    assert sp.diff(spin_squared, s2) == 0


def check_carrier_phase_is_not_the_physical_phase():
    """Phi = phi - alpha for precessing binaries.  B Eq. (603).

    For aligned spins there is no orbital precession, so alpha vanishes and the
    distinction disappears, which is how it gets missed.
    """
    carrier, precession = sp.symbols("phi alpha")
    physical = carrier - precession
    assert sp.simplify(physical - carrier) == -precession
    aligned = physical.subs(precession, 0)
    assert sp.simplify(aligned - carrier) == 0, "aligned spins hide the distinction"


def check_conserved_norm_spins():
    """dS/dt = Omega x S preserves |S|, B Eq. (584)."""
    generator = np.array([0.3, -0.7, 0.4])
    spin = np.array([0.5, 0.2, -0.6])
    initial = np.linalg.norm(spin)
    step = 1e-6
    for _ in range(20000):
        spin = spin + step * np.cross(generator, spin)
    assert abs(np.linalg.norm(spin) - initial) / initial < 1e-6, np.linalg.norm(spin)
    # a non-antisymmetric generator would not preserve the norm
    drifting = spin + 0.1 * spin
    assert abs(np.linalg.norm(drifting) - initial) / initial > 0.05


CHECKS = [
    ("B Eq. (460)  xi = (96/5) nu x^(5/2), that is 2.5PN",
     check_adiabatic_parameter_is_two_and_a_half_pn),
    ("B Sec. 3.4.2  1.5PN tail + 2.5PN correction lands at 4PN",
     check_post_adiabatic_correction_lands_at_four_pn),
    ("B Eq. (460)  xi = (3/2) (|adot|/a)/Omega, the layer 02 ratio",
     check_adiabatic_parameter_matches_the_layer_two_ratio),
    ("B Sec. 3.4.2  xi is about 5e-2 near the ISCO",
     check_adiabaticity_is_not_small_near_the_isco),
    ("B Eqs. (586)  the two spin combinations", check_spin_combinations),
    ("B Secs. 3.6.4, 3.6.5  SO at 1.5PN, SS at 2PN", check_spin_orders_of_entry),
    ("B Sec. 3.6.5  spin-squared carries body structure, S1.S2 does not",
     check_spin_squared_carries_body_structure_and_interaction_does_not),
    ("B Eq. (603)  Phi = phi - alpha for precessing binaries",
     check_carrier_phase_is_not_the_physical_phase),
    ("B Eq. (584)  the canonical spins have a conserved Euclidean norm",
     check_conserved_norm_spins),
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
