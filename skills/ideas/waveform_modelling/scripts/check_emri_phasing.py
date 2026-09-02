"""Verify second_order_self_force_waveforms.md, beyond_adiabatic_emri_dynamics.md
and generic_emri_waveforms.md.

The three files share one hierarchy, so they share one script.  Its job is to build
the hierarchy from the exponents rather than from the papers, because the whole
argument of this group is an ordering, and an ordering restated by hand is an
ordering that can be restated wrongly.

  Phi = eps^-1 [ Phi_0 + eps Phi_1 + O(eps^2) ]

  adiabatic order         eps^-1     the leading phase
  resonance crossing      eps^-1/2   Flanagan and Hinderer scaling
  post-adiabatic order    eps^0      requires second-order self-force
  neglected thereafter    eps^1

References:
  LWG   LISA Consortium Waveform Working Group (2023), arXiv:2311.01300

Run: python check_emri_phasing.py
Requires: numpy
"""

import numpy as np
from _harness import LISA_MBHB_SNR, mismatch_target, dephasing, run

EMRI_EPS = 1e-5
EMRI_CYCLES = 1e5
REQUIRED_DEPHASING = dephasing(mismatch_target(LISA_MBHB_SNR))    # 1.41e-3 rad


def term(eps, order):
    """The size in radians of the term at a given power of the mass ratio."""
    return eps**order


def check_adiabatic_order_omits_a_radian_at_every_mass_ratio():
    """The neglected post-adiabatic term is O(1), independent of eps.  That is why
    adiabatic order fails: the failure does not shrink as the system gets easier."""
    for eps in (1e-5, 1e-3, 1e-2):
        assert abs(term(eps, 0) - 1.0) < 1e-12
    assert 1.0 > REQUIRED_DEPHASING
    assert abs(1.0/REQUIRED_DEPHASING - 707.0) < 5.0


def check_post_adiabatic_order_is_more_than_enough_for_an_emri():
    """What it neglects, O(eps) = 1e-5 rad, is 141 times below the requirement."""
    neglected = term(EMRI_EPS, 1)
    assert abs(neglected - 1e-5) < 1e-12
    assert neglected < REQUIRED_DEPHASING
    assert abs(REQUIRED_DEPHASING/neglected - 141.0) < 1.0
    # so third order is unnecessary by two orders of magnitude
    assert REQUIRED_DEPHASING/neglected > 100.0


def check_the_leading_phase_is_the_cycle_count():
    """1/eps radians at eps = 1e-5 is 1e5, which is the quoted orbit count."""
    assert abs(term(EMRI_EPS, -1) - EMRI_CYCLES) < 1e-9
    # LWG quotes 1e4 to 1e5 orbits; the scaling reproduces the upper end
    assert 1e4 <= term(EMRI_EPS, -1) <= 1e5


def check_resonances_exceed_the_term_being_computed():
    """eps^-1/2 sits between adiabatic and post-adiabatic, at 316 radians."""
    resonance = term(EMRI_EPS, -0.5)
    assert abs(resonance - 316.2) < 0.5, resonance
    assert term(EMRI_EPS, -1) > resonance > term(EMRI_EPS, 0)
    assert abs(resonance/term(EMRI_EPS, 0) - 316.2) < 0.5
    # and seven orders above what post-adiabatic order neglects
    assert abs(np.log10(resonance/term(EMRI_EPS, 1)) - 7.5) < 0.05


def check_the_ordering_holds_at_every_mass_ratio():
    """The hierarchy is an ordering of exponents, so it cannot invert."""
    for eps in (1e-6, 1e-5, 1e-4, 1e-3, 1e-2):
        sizes = [term(eps, -1), term(eps, -0.5), term(eps, 0), term(eps, 1)]
        assert sizes == sorted(sizes, reverse=True), (eps, sizes)


def check_coherence_over_the_cycle_count():
    """1e5 cycles demands fractional frequency accuracy of 1.6e-6."""
    fractional = 1.0/(2.0*np.pi*EMRI_CYCLES)
    assert abs(fractional - 1.59e-6) < 1e-8, fractional
    # which is the same order as the quoted parameter measurement accuracy,
    # because they are the same number seen from two sides
    assert 1e-6 <= fractional <= 1e-4


def check_the_sampling_cost_of_one_source():
    """1e6 evaluations at 0.1 s is 1.2 days."""
    seconds = 1e6*0.1
    assert abs(seconds/86400.0 - 1.157) < 0.01
    assert abs(1e7*0.1/86400.0 - 11.57) < 0.05


run([("derived     adiabatic order omits O(1) rad at every mass ratio",
      check_adiabatic_order_omits_a_radian_at_every_mass_ratio),
     ("derived     post-adiabatic order clears the requirement by 141",
      check_post_adiabatic_order_is_more_than_enough_for_an_emri),
     ("LWG         the leading phase reproduces the quoted orbit count",
      check_the_leading_phase_is_the_cycle_count),
     ("derived     resonances are 316 times the post-adiabatic term",
      check_resonances_exceed_the_term_being_computed),
     ("derived     the ordering cannot invert at any mass ratio",
      check_the_ordering_holds_at_every_mass_ratio),
     ("derived     1e5 cycles is fractional frequency accuracy 1.6e-6",
      check_coherence_over_the_cycle_count),
     ("derived     one EMRI at 0.1 s per waveform is 1.2 days",
      check_the_sampling_cost_of_one_source)])
