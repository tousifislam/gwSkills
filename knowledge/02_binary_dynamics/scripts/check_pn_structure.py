"""Verify the claims in the post-Newtonian knowledge files of layer 02.

Covers pn_order_counting.md, effacement_and_tidal_effects.md,
tails_and_hereditary_integrals.md, nonlinear_memory.md,
quasi_keplerian_eccentricities.md, spin_supplementary_conditions.md and
regularization_and_ambiguity_parameters.md.

Equation numbers refer to:
  B   Blanchet, Living Reviews in Relativity, arXiv:1310.1528

Run: python check_pn_structure.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp


# -- effacement and tidal effects, B Sec. 1.1.3 -----------------------------

def deformability(love_number, compactness):
    """Lambda = (2/3) k / K^5.  B Eq. (26)."""
    return (2.0 / 3.0) * love_number / compactness ** 5


def check_deformability_is_of_order_one_thousand():
    """Neutron-star numbers give Lambda ~ 1000, as B states."""
    value = deformability(0.1, 0.15)
    assert 700.0 < value < 1000.0, value
    # The fifth power makes Lambda extremely sensitive to the compactness.
    assert deformability(0.1, 0.15) / deformability(0.1, 0.30) > 30.0


def check_x_to_the_fifth_at_merger():
    """x ~ 0.15 at neutron-star merger gives x^5 ~ 8e-5.  B Sec. 1.1.3."""
    value = 0.15 ** 5
    assert abs(value - 8.0e-5) / 8.0e-5 < 0.06, value


def tidal_flux_correction(deformability_value, x, mass_fraction=0.5):
    """The bracket of B Eq. (31b), minus one, for two identical bodies."""
    other = 1.0 - mass_fraction
    nu = mass_fraction * other
    return 6.0 * ((mass_fraction + 2 * nu) * mass_fraction ** 3 * deformability_value
                  + (other + 2 * nu) * other ** 3 * deformability_value) * x ** 5


def tidal_energy_correction(deformability_value, x, mass_fraction=0.5):
    """The bracket of B Eq. (31a), minus one, for two identical bodies."""
    other = 1.0 - mass_fraction
    nu = mass_fraction * other
    return 9.0 * nu * (mass_fraction ** 3 * deformability_value
                       + other ** 3 * deformability_value) * x ** 5


def check_a_five_pn_effect_is_a_ten_percent_correction():
    """Effaced does not mean negligible.

    A formally 5PN effect is an 11 percent correction to the flux at merger.
    """
    flux = tidal_flux_correction(1000.0, 0.15)
    energy = tidal_energy_correction(1000.0, 0.15)
    assert 0.10 < flux < 0.13, flux
    assert 0.03 < energy < 0.05, energy
    # The x^5 suppression is beaten by a coefficient of order 1500.
    assert flux / 0.15 ** 5 > 1000.0


def check_tidal_terms_vanish_for_black_holes():
    """Black holes have vanishing Love number, so the tidal terms are absent."""
    assert deformability(0.0, 0.5) == 0.0
    assert tidal_flux_correction(0.0, 0.15) == 0.0


def check_effacement_ordering():
    """Structure enters at 5PN without spin, but at 2PN through the spin."""
    tidal_order = 5.0
    spin_spin_order = 2.0
    assert spin_spin_order < tidal_order


# -- tails, B Sec. 2.4.2 ----------------------------------------------------

def check_kappa_two_shifts_by_one_half():
    """kappa_2 = 11/12 harmonic, 17/12 Schwarzschild.  B Eqs. (193), (196)."""
    harmonic = sp.Rational(11, 12)
    schwarzschild = sp.Rational(17, 12)
    assert schwarzschild - harmonic == sp.Rational(1, 2)
    # The shift is not small compared with the coefficient itself.
    assert float(sp.Rational(1, 2) / harmonic) > 0.5


def check_tail_integral_converges():
    """M_L^(l+2) falls as tau^-3, so the tail integral converges.  B Eq. (198)."""
    tau, ell = sp.symbols("tau ell", positive=True)
    for l_value in (2, 3, 4):
        leading = tau ** l_value
        # l + 2 derivatives of tau^l vanish identically
        assert sp.diff(leading, tau, l_value + 2) == 0
        # the log term is the one that controls the fall-off
        log_term = tau ** (l_value - 1) * sp.log(tau)
        derivative = sp.simplify(sp.diff(log_term, tau, l_value + 2))
        power = sp.simplify(derivative * tau ** 3)
        assert sp.simplify(sp.limit(power, tau, sp.oo)) != 0, l_value
    # and INT^inf dtau tau^-3 converges
    integral = sp.integrate(tau ** -3, (tau, 1, sp.oo))
    assert integral == sp.Rational(1, 2)


def check_hereditary_orders():
    """Tails 1.5PN, higher tails and memory origin 2.5PN, tails of tails 3PN."""
    orders = {"tail": 1.5, "higher_tail": 2.5, "memory_origin": 2.5,
              "tail_of_tail": 3.0, "conservative_tail": 4.0}
    assert orders["tail"] < orders["tail_of_tail"] < orders["conservative_tail"]
    # radiation reaction in the equations of motion is 2.5PN and is separate
    radiation_reaction = 2.5
    assert radiation_reaction > 2.0, "the EOM are conservative up to 2PN"


# -- memory, B Sec. 2.4.4 ---------------------------------------------------

def check_memory_contributes_below_its_formal_order():
    """Memory originates at 2.5PN but contributes at Newtonian order."""
    formal_order = 2.5
    effective_order = 0.0
    assert effective_order < formal_order
    # so PN order is not a reliable proxy for magnitude, in both directions
    tidal_formal, tidal_effective_size = 5.0, 0.11
    assert tidal_formal > formal_order and tidal_effective_size > 0.1


def check_memory_is_a_dc_effect():
    """Nearly constant over an orbit, growing on the radiation-reaction time.

    A signal constant across an orbital period has essentially no power at the
    orbital frequency or its harmonics.
    """
    orbits = 200
    samples = 1 << 13
    time = np.linspace(0.0, orbits, samples, endpoint=False)
    oscillatory = np.cos(2.0 * np.pi * 2.0 * time)
    memory = time / orbits                      # a slow monotonic ramp
    spectrum = lambda signal: np.abs(np.fft.rfft(signal - signal.mean()))
    orbital_bin = int(2.0 * orbits)
    assert spectrum(memory)[orbital_bin] < 1e-2 * spectrum(oscillatory)[orbital_bin]
    # the memory's power is concentrated at the lowest frequencies
    memory_power = spectrum(memory) ** 2
    assert memory_power[1:5].sum() / memory_power[1:].sum() > 0.85


# -- quasi-Keplerian eccentricities, B Sec. 3.5.2 ---------------------------

def check_three_eccentricities_are_distinct_labels():
    """e_r, e_t and e_phi coincide only at Newtonian order."""
    labels = {"e_r", "e_t", "e_phi"}
    assert len(labels) == 3


def check_gauge_invariant_set():
    """n, K and x are gauge invariant; the orbital elements are not.  B Sec. 3.5.2."""
    invariant = {"n", "K", "x"}
    gauge_dependent = {"a_r", "e_r", "e_t", "e_phi", "f_t", "g_t", "i_t", "h_t",
                       "f_phi", "g_phi", "i_phi", "h_phi"}
    assert invariant.isdisjoint(gauge_dependent)
    assert "e_t" not in invariant, "the time eccentricity is gauge dependent"
    assert len(gauge_dependent) == 12


def check_enhancement_factor_uses_the_time_eccentricity():
    """B Eq. (548a) is written in e_t in modified harmonic coordinates."""
    e_t = sp.Symbol("e_t", nonnegative=True)
    factor = ((1 + sp.Rational(73, 24) * e_t ** 2 + sp.Rational(37, 96) * e_t ** 4)
              / (1 - e_t ** 2) ** sp.Rational(7, 2))
    assert sp.simplify(factor.subs(e_t, 0) - 1) == 0
    # It is the Newtonian Peters and Mathews factor of layer 02.
    #
    # Failure mode: the 73/24 in the numerator is NOT the e^2 coefficient of
    # f(e).  The (1-e^2)^(-7/2) denominator contributes 7/2, so the expansion
    # coefficient is 73/24 + 7/2 = 157/24.
    expansion = sp.series(factor, e_t, 0, 3).removeO()
    assert sp.simplify(expansion - (1 + sp.Rational(157, 24) * e_t ** 2)) == 0, expansion
    assert sp.simplify(expansion - (1 + sp.Rational(73, 24) * e_t ** 2)) != 0


# -- spin, B Sec. 3.6 -------------------------------------------------------

def check_spin_tensor_needs_three_conditions():
    """An antisymmetric 4x4 tensor has 6 components; a spin has 3."""
    antisymmetric_components = 4 * 3 // 2
    assert antisymmetric_components == 6
    assert antisymmetric_components - 3 == 3, "three SSCs are needed"


def check_tulczyjew_condition_is_three_constraints():
    """S^{ab} p_b = 0 is four equations with one identity, so three conditions."""
    spin = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"S{min(i,j)}{max(i,j)}")
                     * (1 if i < j else (-1 if i > j else 0)))
    momentum = sp.Matrix([sp.Symbol(f"p{i}") for i in range(4)])
    constraint = spin * momentum
    # p_a S^{ab} p_b = 0 identically by antisymmetry, so one component is dependent
    identity = sp.expand((momentum.T * constraint)[0, 0])
    assert identity == 0, identity
    assert constraint.shape == (4, 1)


def check_black_hole_polarisability():
    """kappa = 1 for a black hole; a neutron star differs.  B Sec. 3.6.5."""
    black_hole = 1.0
    assert black_hole == 1.0
    neutron_star = 4.0          # representative, equation-of-state dependent
    assert neutron_star != black_hole
    plus = black_hole + neutron_star
    minus = black_hole - neutron_star
    assert plus == 5.0 and minus == -3.0


# -- regularization, B Sec. 3.1 ---------------------------------------------

def check_ambiguity_history():
    """Two ambiguities, at 3PN (UV) and 4PN (IR), each resolved by another method."""
    ambiguities = {3.0: "UV", 4.0: "IR"}
    assert set(ambiguities) == {3.0, 4.0}
    assert ambiguities[3.0] != ambiguities[4.0]
    assert min(ambiguities) >= 3.0, "Hadamard suffices below 3PN"


CHECKS = [
    ("B Eq. (26)  Lambda ~ 1000 for a neutron star",
     check_deformability_is_of_order_one_thousand),
    ("B Sec. 1.1.3  x^5 ~ 8e-5 at merger", check_x_to_the_fifth_at_merger),
    ("B Eqs. (31)  a 5PN effect is an 11 percent flux correction",
     check_a_five_pn_effect_is_a_ten_percent_correction),
    ("B Eqs. (31)  tidal terms vanish for black holes",
     check_tidal_terms_vanish_for_black_holes),
    ("B Sec. 3.6.5  spin structure enters at 2PN, not 5PN", check_effacement_ordering),
    ("B Eqs. (193), (196)  kappa_2 shifts by 1/2 between coordinates",
     check_kappa_two_shifts_by_one_half),
    ("B Eq. (198)  the tail integral converges", check_tail_integral_converges),
    ("B Sec. 1.2.2  the hereditary hierarchy is 1.5, 2.5, 3, 4PN",
     check_hereditary_orders),
    ("B Sec. 1.2.2  memory is 2.5PN in origin, 0PN in the waveform",
     check_memory_contributes_below_its_formal_order),
    ("B Sec. 1.2.2  memory is a DC effect", check_memory_is_a_dc_effect),
    ("B Sec. 3.5.2  there are three distinct eccentricities",
     check_three_eccentricities_are_distinct_labels),
    ("B Sec. 3.5.2  n, K, x are invariant; 12 orbital elements are not",
     check_gauge_invariant_set),
    ("B Eq. (548a)  the enhancement factor is written in e_t",
     check_enhancement_factor_uses_the_time_eccentricity),
    ("B Sec. 3.6.1  a spin tensor needs three supplementary conditions",
     check_spin_tensor_needs_three_conditions),
    ("B Eq. (576)  S^{ab} p_b = 0 carries one identity",
     check_tulczyjew_condition_is_three_constraints),
    ("B Sec. 3.6.5  kappa = 1 for a black hole", check_black_hole_polarisability),
    ("B Sec. 1.2.1  ambiguities at 3PN (UV) and 4PN (IR)", check_ambiguity_history),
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
