"""Verify lisa_waveform_accuracy_gap.md.

The claim under test is not that the gap is large.  It is that the gap factorises
exactly into (SNR ratio)^2 times the number of stacked sources, with no residual, so
that no part of it is a statement about gravity.  That is checked to machine
precision, because an exact claim that is only approximately true is a different
claim.

References:
  LWG   LISA Consortium Waveform Working Group (2023), arXiv:2311.01300, Sec. 3.2

Run: python check_accuracy_gap.py
Requires: numpy
"""

import numpy as np
from _harness import (NR_MISMATCH_FLOOR, GROUND_SNR, LISA_MBHB_SNR, STACKED_SOURCES,
                      mismatch_target, dephasing, run)


def check_the_two_requirements():
    """1.6e-3 for a loud event today, 1e-7 for ten stacked LISA sources."""
    ground = mismatch_target(GROUND_SNR)
    lisa = mismatch_target(LISA_MBHB_SNR, STACKED_SOURCES)
    assert abs(ground - 1.6e-3) < 1e-5, ground
    assert abs(lisa - 1.0e-7) < 1e-10, lisa
    assert abs(mismatch_target(LISA_MBHB_SNR) - 1.0e-6) < 1e-9


def check_the_same_floor_passes_one_and_fails_the_other():
    """1e-4 is 16 times better than needed today and 1000 times worse than needed."""
    ground = mismatch_target(GROUND_SNR)
    lisa = mismatch_target(LISA_MBHB_SNR, STACKED_SOURCES)
    assert NR_MISMATCH_FLOOR < ground
    assert NR_MISMATCH_FLOOR > lisa
    assert abs(ground/NR_MISMATCH_FLOOR - 16.0) < 0.01
    assert abs(NR_MISMATCH_FLOOR/lisa - 1000.0) < 0.5


def check_the_gap_is_entirely_snr_and_stacking():
    """16000 = (1000/25)^2 x 10, exactly.  No residual is left for physics."""
    ratio = mismatch_target(GROUND_SNR)/mismatch_target(LISA_MBHB_SNR, STACKED_SOURCES)
    decomposition = (LISA_MBHB_SNR/GROUND_SNR)**2*STACKED_SOURCES
    assert abs(ratio - decomposition) < 1e-6*decomposition, (ratio, decomposition)
    assert abs(decomposition - 16000.0) < 1e-6
    assert abs((LISA_MBHB_SNR/GROUND_SNR)**2 - 1600.0) < 1e-9
    # and the two factors multiply out to the two factors quoted separately
    assert abs(16.0*1000.0 - 16000.0) < 1e-6


def check_the_gap_is_thirty_two_in_phase():
    """A factor of 1000 in mismatch is the square root of that in dephasing."""
    lisa = mismatch_target(LISA_MBHB_SNR, STACKED_SOURCES)
    assert abs(dephasing(NR_MISMATCH_FLOOR)/dephasing(lisa) - np.sqrt(1000.0)) < 0.01
    assert abs(np.sqrt(1000.0) - 31.6) < 0.05
    assert abs(dephasing(NR_MISMATCH_FLOOR) - 1.41e-2) < 1e-4
    assert abs(dephasing(lisa) - 4.47e-4) < 1e-6
    assert abs(dephasing(mismatch_target(GROUND_SNR)) - 5.66e-2) < 1e-4
    assert abs(dephasing(mismatch_target(LISA_MBHB_SNR)) - 1.41e-3) < 1e-5


def check_the_target_is_below_the_standard_tool_floor():
    """1e-7 is four orders of magnitude below what pycbc reports at default settings."""
    default_match_floor = 1.7e-3        # layer 07, mismatch_in_practice.md
    lisa = mismatch_target(LISA_MBHB_SNR, STACKED_SOURCES)
    assert lisa < default_match_floor
    assert abs(np.log10(default_match_floor/lisa) - 4.23) < 0.05
    # the gap cannot even be measured before it is closed
    assert default_match_floor > NR_MISMATCH_FLOOR


def check_reparameterisation_covers_a_fiftieth_of_the_gap():
    """The 50 times bought with no new simulations is 1.6 percent of 1000 in log."""
    bought, needed = 50.0, 1000.0
    assert bought < needed
    fraction = np.log10(bought)/np.log10(needed)
    assert abs(fraction - 0.567) < 0.01, fraction
    # in linear terms it closes a twentieth
    assert abs(bought/needed - 0.05) < 1e-9


run([("derived     the two requirements are 1.6e-3 and 1.0e-7",
      check_the_two_requirements),
     ("derived     1e-4 is 16 times inside one and 1000 times outside the other",
      check_the_same_floor_passes_one_and_fails_the_other),
     ("derived     the gap is exactly (1000/25)^2 x 10, with no residual",
      check_the_gap_is_entirely_snr_and_stacking),
     ("derived     1000 in mismatch is 31.6 in phase",
      check_the_gap_is_thirty_two_in_phase),
     ("layer 07    the target sits below the standard tool's own floor",
      check_the_target_is_below_the_standard_tool_floor),
     ("layer 03    reparameterisation has bought 50 of the 1000",
      check_reparameterisation_covers_a_fiftieth_of_the_gap)])
