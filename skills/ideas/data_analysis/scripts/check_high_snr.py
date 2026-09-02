"""Verify high_snr_parameter_estimation.md.

The file proposes a requirement nobody states: a numerical reproducibility budget for
waveform generators, eps < 1/(2 rho^2), arrived at from the dynamic range of the
log-likelihood rather than from physics.  It is built here from that dynamic range so
that the coincidence of form with the accuracy requirement is exhibited rather than
claimed, since the whole point is that two different arguments land on one expression.

Run: python check_high_snr.py
Requires: numpy
"""

import numpy as np
from _harness import GROUND_SNR, LISA_MBHB_SNR, run

DEFAULT_MATCH_FLOOR = 1.7e-3        # layer 07, mismatch_in_practice.md


def log_likelihood_at_peak(snr):
    return 0.5*snr**2


def reproducibility_budget(snr):
    """A coherent relative error eps shifts log L by about rho^2 eps.  Requiring that
    to stay below the half-unit that separates the peak from one sigma gives this."""
    return 1.0/(2.0*snr**2)


def check_the_dynamic_range():
    """5e5 at rho = 1000, against a half-unit that must be resolved inside it."""
    assert abs(log_likelihood_at_peak(LISA_MBHB_SNR) - 5.0e5) < 1.0
    assert abs(log_likelihood_at_peak(GROUND_SNR) - 312.5) < 0.1
    relative = 0.5/log_likelihood_at_peak(LISA_MBHB_SNR)
    assert abs(relative - 1.0e-6) < 1e-9


def check_the_reproducibility_budget():
    """8e-4 today, 5e-7 at LISA loudness."""
    assert abs(reproducibility_budget(GROUND_SNR) - 8.0e-4) < 1e-6
    assert abs(reproducibility_budget(LISA_MBHB_SNR) - 5.0e-7) < 1e-10


def check_it_has_the_same_form_as_the_accuracy_requirement():
    """1/(2 rho^2) against 1/rho^2.  Same scaling, different quantity, which is why
    it has been missed: it looks like the requirement everyone knows."""
    for snr in (25.0, 100.0, 1000.0):
        assert abs(reproducibility_budget(snr)*2.0 - 1.0/snr**2) < 1e-15
    # but one is a relative amplitude and the other a mismatch, so they are not
    # comparable numbers even though they are the same function of rho
    assert reproducibility_budget(1000.0) < 1.0/1000.0**2


def check_the_tooling_floor_sits_far_above_it():
    """1.7e-3 against 5e-7: three orders of magnitude, which is evidence that nobody
    has been working in the regime where the budget binds."""
    ratio = DEFAULT_MATCH_FLOOR/reproducibility_budget(LISA_MBHB_SNR)
    assert abs(np.log10(ratio) - 3.53) < 0.05, ratio


def check_the_fisher_approximation_improves_with_loudness():
    """The posterior width goes as 1/rho, so linearity is needed over a region 40
    times smaller.  The counterintuitive half of the file."""
    width_ratio = (1.0/LISA_MBHB_SNR)/(1.0/GROUND_SNR)
    assert abs(width_ratio - 1.0/40.0) < 1e-9
    assert width_ratio < 1.0


def check_degeneracies_do_not_improve_and_get_sharper():
    """A degenerate direction has zero curvature at every rho, so the aspect ratio of
    the posterior grows with rho while the degeneracy itself is untouched."""
    measured = 1.0/LISA_MBHB_SNR
    degenerate = 1.0                    # unchanged by loudness, by definition
    aspect = degenerate/measured
    assert abs(aspect - 1000.0) < 1e-9
    assert aspect/(degenerate/(1.0/GROUND_SNR)) == 40.0


run([("derived     log L at the peak is 5e5, needing 1e-6 relative resolution",
      check_the_dynamic_range),
     ("derived     the reproducibility budget is 5e-7 at rho = 1000",
      check_the_reproducibility_budget),
     ("derived     it has the same form as the accuracy requirement, and is not it",
      check_it_has_the_same_form_as_the_accuracy_requirement),
     ("layer 07    the standard tool's floor is 3.5 orders above the budget",
      check_the_tooling_floor_sits_far_above_it),
     ("derived     the Fisher approximation gets better, by 40",
      check_the_fisher_approximation_improves_with_loudness),
     ("derived     degenerate aspect ratios grow with rho",
      check_degeneracies_do_not_improve_and_get_sharper)])
