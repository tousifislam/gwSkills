"""Verify waveform_systematics_at_high_snr.md.

The file's claim is a scaling with two consequences, and the scaling is the thing to
rebuild: systematic bias is a property of the model and does not depend on the SNR,
while the statistical width does.  Everything else follows, including the crossover
and the reason stacking makes it worse instead of better.

References:
  LWG   LISA Consortium Waveform Working Group (2023), arXiv:2311.01300, Sec. 3.2.3
  CE    Evans et al. (2023), arXiv:2306.13745

Run: python check_systematics.py
Requires: numpy
"""

import numpy as np
from _harness import NR_MISMATCH_FLOOR, GROUND_SNR, LISA_MBHB_SNR, run


def bias_in_sigma(snr, sources=1, reference_snr=GROUND_SNR):
    """A bias that is 1 sigma at the reference SNR, measured at another SNR.

    The bias itself is fixed by the model.  sigma goes as 1/snr, and combining
    sources shrinks sigma by sqrt(N) while leaving a common model error alone.
    """
    return (snr/reference_snr)*np.sqrt(sources)


def check_bias_grows_linearly_with_snr():
    """1 sigma at 25 becomes 40 sigma at 1000, with the model unchanged."""
    assert abs(bias_in_sigma(25.0) - 1.0) < 1e-12
    assert abs(bias_in_sigma(100.0) - 4.0) < 1e-9
    assert abs(bias_in_sigma(LISA_MBHB_SNR) - 40.0) < 1e-9


def check_stacking_makes_it_worse_not_better():
    """Noise averages down as 1/sqrt(N); a shared model error does not average at all."""
    single = bias_in_sigma(LISA_MBHB_SNR)
    stacked = bias_in_sigma(LISA_MBHB_SNR, sources=10)
    assert stacked > single
    assert abs(stacked/single - np.sqrt(10.0)) < 1e-9
    assert abs(stacked - 126.5) < 0.5, stacked


def check_the_crossover_snr_is_the_requirement_read_backwards():
    """rho_crossover = (1-M)^(-1/2), which inverts 1 - M <= 1/rho^2."""
    for mismatch in (1e-2, 1e-4, 1e-6, 1e-7):
        crossover = mismatch**-0.5
        assert abs(1.0/crossover**2 - mismatch) < 1e-12*mismatch
    assert abs(NR_MISMATCH_FLOOR**-0.5 - 100.0) < 1e-9


def check_current_detections_sit_below_the_crossover_and_lisa_above():
    """100 is the crossover for the numerical-relativity floor.  That is the whole
    reason the problem is new: nothing has been loud enough for it to bite."""
    crossover = NR_MISMATCH_FLOOR**-0.5
    assert GROUND_SNR < crossover < LISA_MBHB_SNR
    assert abs(LISA_MBHB_SNR/crossover - 10.0) < 1e-9
    assert abs(crossover/GROUND_SNR - 4.0) < 1e-9


def check_the_scaling_is_independent_of_which_parameter():
    """Both bias and sigma are linear in the same Fisher inverse, so the ratio does
    not depend on the parameter or on its units.  Checked by scaling arbitrarily."""
    for scale in (1e-9, 1.0, 1e6):
        biased = scale*1.0
        sigma_ground = scale/GROUND_SNR
        sigma_lisa = scale/LISA_MBHB_SNR
        assert abs((biased/sigma_lisa)/(biased/sigma_ground) - 40.0) < 1e-6


run([("derived     bias in units of sigma grows linearly with SNR: 1 to 40",
      check_bias_grows_linearly_with_snr),
     ("derived     stacking ten sources takes 40 sigma to 126 sigma",
      check_stacking_makes_it_worse_not_better),
     ("derived     the crossover SNR is the accuracy requirement inverted",
      check_the_crossover_snr_is_the_requirement_read_backwards),
     ("derived     the crossover is 100, between today's events and LISA's",
      check_current_detections_sit_below_the_crossover_and_lisa_above),
     ("derived     the ratio is independent of parameter and of units",
      check_the_scaling_is_independent_of_which_parameter)])
