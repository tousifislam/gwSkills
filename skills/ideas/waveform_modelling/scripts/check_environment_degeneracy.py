"""Verify environmental_effects_in_waveforms.md.

Two things are checked.  The sensitivity advantage of a long-lived source is built
from the cycle count, and the degeneracy is exhibited rather than asserted: an
environmental term at -3-gamma PN and a ppE term at the same exponent are shown to be
the same function of frequency, so no single-band measurement can separate them.

References:
  CG    the layer 05 primary source, arXiv:2511.14841, Eqs. (4.7.44) to (4.7.47)
  LWG   LISA Consortium Waveform Working Group (2023), arXiv:2311.01300
  LFP   Arun et al. (2022), arXiv:2205.01597

Run: python check_environment_degeneracy.py
Requires: numpy
"""

import numpy as np
from _harness import run

EMRI_CYCLES = 1e5
GW150914_CYCLES = 8.0


def resolvable_fraction(cycles):
    """The fractional phase perturbation corresponding to one radian."""
    return 1.0/(2.0*np.pi*cycles)


def pn_order(gamma):
    """Layer 05: an environmental force going as r^gamma enters at -3-gamma PN."""
    return -3.0 - gamma


def check_the_cycle_count_sets_the_sensitivity():
    """1e5 cycles resolves a fractional dephasing of 1.6e-6."""
    assert abs(resolvable_fraction(EMRI_CYCLES) - 1.59e-6) < 1e-8
    assert abs(resolvable_fraction(GW150914_CYCLES) - 1.99e-2) < 1e-4


def check_the_emri_advantage_is_the_cycle_ratio():
    """1.3e4, and it is exactly the ratio of the cycle counts."""
    advantage = resolvable_fraction(GW150914_CYCLES)/resolvable_fraction(EMRI_CYCLES)
    assert abs(advantage - EMRI_CYCLES/GW150914_CYCLES) < 1e-6*advantage
    assert abs(advantage - 12500.0) < 10.0, advantage


def check_environments_enter_at_negative_pn_order():
    """Every gamma of interest gives a negative order, hence low-frequency dominance."""
    for gamma in (-1.0, 0.0, 1.0, 2.0):
        assert pn_order(gamma) < 0.0
    assert abs(pn_order(1.0) - (-4.0)) < 1e-12


def check_the_degeneracy_with_a_ppe_term_is_exact():
    """A ppE term at b PN and an environmental term at -3-gamma PN with the same
    exponent are the same function of frequency.  Dipole radiation sits at -1 PN,
    which is pn_order(gamma = -2)."""
    gamma = -2.0
    assert abs(pn_order(gamma) - (-1.0)) < 1e-12
    frequencies = np.logspace(-4, -1, 40)
    x = (np.pi*frequencies)**(2.0/3.0)
    environmental = x**(-3.0 - gamma)
    dipole = x**(-1.0)
    assert np.allclose(environmental, dipole, rtol=1e-12)
    # and no amplitude rescaling can separate them either: the ratio is constant
    ratio = environmental/dipole
    assert np.allclose(ratio, ratio[0], rtol=1e-12)


def check_a_frequency_lever_arm_is_what_separates_exponents():
    """Two exponents differing by 1 are separated by a factor f^(2/3) in their ratio,
    so the discriminating power is the span in frequency, not the SNR at one point."""
    f_low, f_high = 1e-4, 1e2          # LISA band to ground-based band
    span = (f_high/f_low)**(2.0/3.0)
    assert abs(np.log10(span) - 4.0) < 0.01, span
    # a single band spanning three decades gives only two
    single_band = (1e-1/1e-4)**(2.0/3.0)
    assert abs(np.log10(single_band) - 2.0) < 0.01
    assert span/single_band > 50.0


run([("derived     1e5 cycles resolves a fractional dephasing of 1.6e-6",
      check_the_cycle_count_sets_the_sensitivity),
     ("derived     the EMRI advantage is 1.3e4, the ratio of cycle counts",
      check_the_emri_advantage_is_the_cycle_ratio),
     ("layer 05    every environment of interest enters at negative PN order",
      check_environments_enter_at_negative_pn_order),
     ("derived     an environment and a dipole at the same order are one function",
      check_the_degeneracy_with_a_ppe_term_is_exact),
     ("derived     separating exponents takes a frequency span, not signal strength",
      check_a_frequency_lever_arm_is_what_separates_exponents)])
