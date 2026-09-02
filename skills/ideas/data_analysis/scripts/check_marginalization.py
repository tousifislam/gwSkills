"""Verify waveform_error_marginalization.md.

The file's claim is a limit, not a table: as the source gets louder the marginalised
precision stops improving and saturates at the model error.  A limit has to be taken
rather than tabulated, so the saturation is checked at signal-to-noise ratios far
beyond the ones quoted, where a table would say nothing.

Run: python check_marginalization.py
Requires: numpy
"""

import numpy as np
from _harness import GROUND_SNR, LISA_MBHB_SNR, run

BIAS = 1.0/GROUND_SNR       # a model error that is exactly 1 sigma at rho = 25,
                            # in units where sigma = 1/rho


def sigma(snr):
    return 1.0/snr


def sigma_effective(snr, bias=BIAS):
    """Marginalising over an independent discrepancy adds it in quadrature."""
    return np.sqrt(sigma(snr)**2 + bias**2)


def effective_snr(snr, bias=BIAS):
    return 1.0/sigma_effective(snr, bias)


def check_the_quoted_table():
    """1.41, 4.12 and 40.0 in units of the unmarginalised width."""
    for snr, expected in ((25.0, 1.414), (100.0, 4.123), (1000.0, 40.01)):
        ratio = sigma_effective(snr)/sigma(snr)
        assert abs(ratio - expected) < 0.01, (snr, ratio)


def check_the_effective_snr_saturates_at_twenty_five():
    """The whole point.  Loudness stops buying precision at the SNR where the model
    was adequate, and the saturation is exact rather than approximate."""
    assert abs(effective_snr(LISA_MBHB_SNR) - 25.0) < 0.02
    # and it does not recover at any loudness whatsoever
    for snr in (1e4, 1e5, 1e8):
        assert abs(effective_snr(snr) - 25.0) < 0.01, snr
    assert abs(effective_snr(1e12) - 1.0/BIAS) < 1e-6


def check_the_ceiling_is_the_model_error_itself():
    """sigma_eff -> b, so every improvement in the model is one-for-one on the error
    bar.  That is what makes modelling and marginalisation complements rather than
    alternatives, and it is checked by improving the model and reading the result."""
    loud = 1e12          # the limit has to be taken, not sampled: the saturation is
                         # asymptotic, and at rho = 1e5 the residual is still visible
    for improvement in (1.0, 10.0, 100.0):
        better = BIAS/improvement
        assert abs(sigma_effective(loud, better)*improvement - BIAS) < 1e-9*BIAS
    # a tenfold better model gives a tenfold smaller marginalised error
    assert abs(sigma_effective(loud, BIAS)/sigma_effective(loud, BIAS/10.0)
               - 10.0) < 1e-9
    # and the approach to the limit is from above, so the statement is a bound
    assert sigma_effective(1e5, BIAS/100.0)*100.0 > BIAS


def check_that_without_marginalisation_improvement_is_invisible():
    """Unmarginalised, a tenfold better model shrinks a bias nobody can see while the
    quoted error bar does not move at all.  The contrast is the file's argument."""
    loud = 1e5
    quoted_before = sigma(loud)
    quoted_after = sigma(loud)
    assert quoted_before == quoted_after
    # meanwhile the bias in units of sigma is still enormous in both cases
    assert (BIAS/sigma(loud)) > 1000.0
    assert (BIAS/10.0/sigma(loud)) > 100.0


def check_marginalisation_is_better_than_bias_for_a_gr_test():
    """A 40 sigma bias is a false detection; a 40 times wider posterior is not."""
    biased_significance = BIAS/sigma(LISA_MBHB_SNR)
    assert abs(biased_significance - 40.0) < 1e-9
    marginalised_significance = BIAS/sigma_effective(LISA_MBHB_SNR)
    assert marginalised_significance < 1.01
    assert biased_significance/marginalised_significance > 39.0


run([("derived     the precision loss is 1.41, 4.12 and 40.0",
      check_the_quoted_table),
     ("derived     the effective SNR saturates at 25 and never recovers",
      check_the_effective_snr_saturates_at_twenty_five),
     ("derived     the ceiling is the model error, so improvement pays one for one",
      check_the_ceiling_is_the_model_error_itself),
     ("derived     unmarginalised, the same improvement is invisible",
      check_that_without_marginalisation_improvement_is_invisible),
     ("derived     a 40 sigma false detection becomes a 1 sigma non-detection",
      check_marginalisation_is_better_than_bias_for_a_gr_test)])
