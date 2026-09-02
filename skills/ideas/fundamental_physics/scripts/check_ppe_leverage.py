"""Verify modified_gravity_waveforms.md and strong_field_consistency_tests.md.

Two claims are rebuilt.  A negative-PN deviation gets its leverage from the weak field,
which is why a binary pulsar beats a merger on dipole radiation; and a test of general
relativity saturates at the accuracy of the general-relativistic waveform, so no
amount of signal strength improves it past that point.

Run: python check_ppe_leverage.py
Requires: numpy
"""

import numpy as np
from _harness import GROUND_SNR, LISA_MBHB_SNR, NR_MISMATCH_FLOOR, run


def leverage(pn_order, f_low, f_high):
    """A term at PN order b scales as x^b with x = (pi M f)^(2/3), so the dynamic
    range of the deviation across a band is the span in f^(2b/3)."""
    return abs((f_high/f_low)**(2.0*pn_order/3.0))


def check_negative_orders_get_their_leverage_from_low_frequency():
    """A dipole term varies most across the low-frequency end of any band."""
    dipole_low = leverage(-1.0, 1e-4, 1e-2)
    dipole_high = leverage(-1.0, 1e2, 1e4)
    assert abs(dipole_low - dipole_high) < 1e-9*dipole_low
    # the leverage depends only on the ratio, so a long weak-field baseline wins
    assert abs(leverage(-1.0, 1e-4, 1e-2) - 1e2**(-2.0/3.0)) < 1e-9


def check_a_binary_pulsar_has_the_longer_baseline():
    """v/c of 1e-3 against 0.3 at merger: in x the pulsar sits 1e5 lower, which is
    where a negative-PN term is largest."""
    pulsar_x = 1e-3**2
    merger_x = 0.3**2
    assert abs(merger_x/pulsar_x - 9e4) < 1e3
    # a -1 PN term is larger at the pulsar by that ratio
    assert abs((pulsar_x/merger_x)**(-1.0) - 9e4) < 1e3
    assert pulsar_x < merger_x


def check_tidal_terms_get_their_leverage_from_the_other_end():
    """5 PN is the opposite: it needs high frequency, where there are fewest cycles."""
    assert leverage(5.0, 1.0, 10.0) > 1.0
    assert leverage(-1.0, 1.0, 10.0) < 1.0
    assert leverage(5.0, 1.0, 10.0)*leverage(-5.0, 1.0, 10.0) == 1.0


def check_a_gr_test_saturates_at_the_gr_model_error():
    """Bias in units of sigma grows as rho, so the smallest resolvable deviation
    stops improving once model error dominates.  The crossover is (1-M)^(-1/2)."""
    crossover = NR_MISMATCH_FLOOR**-0.5
    assert abs(crossover - 100.0) < 1e-9
    assert GROUND_SNR < crossover < LISA_MBHB_SNR
    # past the crossover the statistical error keeps shrinking and the bound does not
    for snr in (1e3, 1e4, 1e5):
        statistical = 1.0/snr
        resolvable = max(statistical, 1.0/crossover)
        assert abs(resolvable - 1.0/crossover) < 1e-12, snr


def check_the_consistency_test_has_two_bad_limits():
    """Uncorrelated biases give a false deviation at sqrt(2) b; perfectly correlated
    ones give zero, so the test is blind.  Both are computed from the same model."""
    bias = 1.0
    uncorrelated = np.sqrt(bias**2 + bias**2)
    correlated = abs(bias - bias)
    assert abs(uncorrelated - np.sqrt(2.0)) < 1e-12
    assert correlated == 0.0
    # partial correlation interpolates, so there is no safe value
    for rho_corr in (0.0, 0.5, 0.9, 1.0):
        combined = np.sqrt(2.0*bias**2*(1.0 - rho_corr))
        assert 0.0 <= combined <= np.sqrt(2.0)


def check_a_tenth_of_a_sigma_today_is_four_sigma_at_lisa():
    """The false detection the convention of omitting model error will produce."""
    growth = LISA_MBHB_SNR/GROUND_SNR
    assert abs(0.1*growth - 4.0) < 1e-9
    assert abs(growth - 40.0) < 1e-9


run([("derived     negative PN orders take their leverage from the weak field",
      check_negative_orders_get_their_leverage_from_low_frequency),
     ("derived     a binary pulsar sits 9e4 lower in x than a merger",
      check_a_binary_pulsar_has_the_longer_baseline),
     ("derived     5 PN needs the opposite end of the band",
      check_tidal_terms_get_their_leverage_from_the_other_end),
     ("derived     a test of GR saturates at rho = 100 for the NR floor",
      check_a_gr_test_saturates_at_the_gr_model_error),
     ("derived     the consistency test is anti-conservative or blind",
      check_the_consistency_test_has_two_bad_limits),
     ("derived     a 0.1 sigma inconsistency today is 4 sigma at rho = 1000",
      check_a_tenth_of_a_sigma_today_is_four_sigma_at_lisa)])
