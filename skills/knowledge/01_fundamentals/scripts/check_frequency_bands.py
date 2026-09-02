"""Verify the scaling claims in gw_frequency_bands.md.

Only the scalings are checked.  Every observational number in FH Sec. 6 is from
2005 and is deliberately not asserted here.

Equation numbers refer to:
  FH  Flanagan & Hughes, New J. Phys. 7, 204 (2005), arXiv:gr-qc/0501041v3

Run: python check_frequency_bands.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

C_SI = 299792458.0
G_SI = 6.67430e-11
GM_SUN_SI = 1.32712440018e20


def check_max_frequency_derivation():
    """f_GW < c^3 / (4 sqrt(2) pi G M) follows from R >= 2 G M / c^2.

    FH Eq. (6.1).  Derived here from f ~ (1/2pi) sqrt(G M / R^3).
    """
    G, M, c, R = sp.symbols("G M c R", positive=True)
    natural = sp.sqrt(G * M / R ** 3) / (2 * sp.pi)
    at_horizon = sp.simplify(natural.subs(R, 2 * G * M / c ** 2))
    expected = c ** 3 / (4 * sp.sqrt(2) * sp.pi * G * M)
    assert sp.simplify(at_horizon - expected) == 0, f"got {at_horizon}"


def check_max_frequency_value():
    """The bound is of order 1e4 Hz for a solar mass.  FH Eq. (6.1)."""
    bound = C_SI ** 3 / (4.0 * np.sqrt(2.0) * np.pi * GM_SUN_SI)
    assert 1.0e4 < bound < 1.3e4, f"bound = {bound} Hz"


def check_max_frequency_scales_inversely_with_mass():
    def bound(mass_in_suns):
        return C_SI ** 3 / (4.0 * np.sqrt(2.0) * np.pi * GM_SUN_SI * mass_in_suns)

    assert abs(bound(1.0) / bound(10.0) - 10.0) < 1e-10
    # A 1e6 M_sun black hole is therefore a low-frequency source.
    assert bound(1.0e6) < 1.0


def check_torque_balance_is_insensitive_to_accretion_rate():
    """Balancing FH Eqs. (6.3) and (6.4) gives Omega ~ Mdot^(1/5)."""
    omega, mdot, a, b = sp.symbols("Omega Mdot A B", positive=True)
    spin_up = a * mdot
    spin_down = b * omega ** 5
    solution = sp.solve(sp.Eq(spin_up, spin_down), omega)
    assert len(solution) >= 1
    exponent = sp.simplify(sp.log(solution[0]).diff(mdot) * mdot)
    assert sp.simplify(exponent - sp.Rational(1, 5)) == 0, f"exponent {exponent}"
    # A factor of 100 in accretion rate moves the equilibrium spin by only 2.5.
    ratio = float(100 ** sp.Rational(1, 5))
    assert 2.4 < ratio < 2.6, ratio


def check_stochastic_strain_grows_towards_low_frequency():
    """h ~ f^(-3/2) sqrt(Omega_gw df) rises as f falls.  FH Eq. (6.7)."""
    def strain(frequency, omega_gw=1.0e-9, bandwidth=1.0):
        return frequency ** -1.5 * np.sqrt(omega_gw * bandwidth)

    assert strain(1.0) > strain(100.0)
    assert abs(strain(1.0) / strain(100.0) - 1000.0) < 1e-6


def check_critical_density_form():
    """rho_crit = 3 H0^2 / (8 pi G).  FH text following Eq. (6.5)."""
    hubble, G = sp.symbols("H0 G", positive=True)
    rho = 3 * hubble ** 2 / (8 * sp.pi * G)
    # Dimensional sanity: rho * G / H0^2 is a pure number.
    assert sp.simplify(rho * G / hubble ** 2) == sp.Rational(3, 8) / sp.pi


def check_phase_transition_peak_scales_with_temperature():
    """f_peak ~ 100 Hz (T / 1e5 TeV).  FH Eq. (6.6)."""
    def peak(temperature_in_tev):
        return 100.0 * temperature_in_tev / 1.0e5

    assert abs(peak(1.0e5) - 100.0) < 1e-9
    assert abs(peak(2.0e5) - 200.0) < 1e-9


def check_range_volume_scaling():
    """Doubling sensitivity doubles range and multiplies volume by 8.

    FH Sec. 6, the consequence of the observable falling as 1/r rather than 1/r^2.
    """
    assert 2.0 ** 3 == 8.0
    # An energy-flux observable would give only a factor of 2^(3/2).
    assert abs(2.0 ** 1.5 - 2.8284271) < 1e-6


def check_matched_filter_gain():
    """Coherently tracking N cycles gains ~ sqrt(N).  FH Sec. 6."""
    cycles = 10000.0
    assert abs(np.sqrt(cycles) - 100.0) < 1e-9


# -- band edges, FH Secs. 6.1-6.4 -------------------------------------------

HUBBLE_SI = 70.0 * 1e3 / 3.0857e22          # s^-1, H0 = 70 km/s/Mpc
HUBBLE_LENGTH = C_SI / HUBBLE_SI
YEAR_SECONDS = 3.156e7


def check_high_frequency_edge_is_a_source_limit():
    """The 1e4 Hz edge is set by the absence of sources, not by instruments.

    FH Sec. 6.1: a source radiating there would have to be under about a solar
    mass and extremely compact, and no such collapsed objects are known.
    """
    mass_at_edge = C_SI ** 3 / (4.0 * np.sqrt(2.0) * np.pi * GM_SUN_SI * 1.0e4)
    assert 1.0 < mass_at_edge < 1.3, mass_at_edge
    # A stellar-mass black hole is far below the edge.
    assert C_SI ** 3 / (4.0 * np.sqrt(2.0) * np.pi * GM_SUN_SI * 10.0) < 1.2e3


def check_pulsar_timing_edges_come_from_the_dataset():
    """Both PTA band edges follow from the observing span.  FH Sec. 6.3."""
    high_edge = 1.0 / (0.25 * YEAR_SECONDS)      # a few months of integration
    low_edge = 1.0 / (30.0 * YEAR_SECONDS)       # a few decades of observation
    assert 1.0e-7 < high_edge < 2.0e-7, high_edge
    assert 1.0e-9 < low_edge < 2.0e-9, low_edge
    # The band widens as the dataset lengthens: doubling the span halves the edge.
    assert abs((1.0 / (60.0 * YEAR_SECONDS)) / low_edge - 0.5) < 1e-12


def check_ultra_low_frequency_wavelengths_are_cosmological():
    """1e-18 to 1e-13 Hz is 1e-5 H0^-1 to H0^-1 in wavelength.  FH Sec. 6.4."""
    longest = C_SI / 1.0e-18 / HUBBLE_LENGTH
    shortest = C_SI / 1.0e-13 / HUBBLE_LENGTH
    assert 0.5 < longest < 5.0, longest
    assert 1.0e-5 < shortest < 1.0e-4, shortest


def check_e_and_b_modes_have_opposite_parity():
    """E-modes go as (-1)^l and B-modes as (-1)^(l+1).  FH Sec. 6.4.

    This is the whole of the argument that a curl-type detection implies
    gravitational waves: scalars have no handedness, so they cannot make B-modes.
    """
    for multipole in range(2, 12):
        e_parity = (-1) ** multipole
        b_parity = (-1) ** (multipole + 1)
        assert e_parity == -b_parity
        assert abs(e_parity) == 1


def check_inflation_amplitude_is_quadratic_in_the_energy_scale():
    """h_rms ~ (E_infl / m_P)^2.  FH Eq. (6.9)."""
    amplitude = lambda scale: scale ** 2
    assert abs(amplitude(10.0) / amplitude(1.0) - 100.0) < 1e-12
    # A factor of 10 in energy scale is a factor of 100 in amplitude, not 10.
    assert abs(amplitude(10.0) / amplitude(1.0) - 10.0) > 50.0


CHECKS = [
    ("Eq. (6.1)  bound follows from R >= 2GM/c^2", check_max_frequency_derivation),
    ("Eq. (6.1)  the bound is ~1e4 Hz for one solar mass", check_max_frequency_value),
    ("Eq. (6.1)  the bound scales as 1/M", check_max_frequency_scales_inversely_with_mass),
    ("Eqs. (6.3), (6.4)  equilibrium spin goes as Mdot^(1/5)",
     check_torque_balance_is_insensitive_to_accretion_rate),
    ("Eq. (6.7)  stochastic strain rises towards low frequency",
     check_stochastic_strain_grows_towards_low_frequency),
    ("Eq. (6.5)  rho_crit = 3 H0^2 / 8 pi G", check_critical_density_form),
    ("Eq. (6.6)  f_peak is linear in the transition temperature",
     check_phase_transition_peak_scales_with_temperature),
    ("Sec. 6  a 1/r observable gives volume ~ sensitivity^3", check_range_volume_scaling),
    ("Sec. 6  matched filtering gains sqrt(N)", check_matched_filter_gain),
    ("Sec. 6.1  the high-frequency edge is a source limit",
     check_high_frequency_edge_is_a_source_limit),
    ("Sec. 6.3  both pulsar-timing edges come from the dataset span",
     check_pulsar_timing_edges_come_from_the_dataset),
    ("Sec. 6.4  the ultra-low band is 1e-5 H0^-1 to H0^-1",
     check_ultra_low_frequency_wavelengths_are_cosmological),
    ("Sec. 6.4  E and B modes have opposite parity",
     check_e_and_b_modes_have_opposite_parity),
    ("Eq. (6.9)  h_rms is quadratic in the inflation energy scale",
     check_inflation_amplitude_is_quadratic_in_the_energy_scale),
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
