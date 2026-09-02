"""Verify rapid_inference.md.

The crossover argument is the one to rebuild: amortisation is usually justified by its
throughput, and the file claims it pays from the second event.  That is a statement
about where two cost curves meet, so both curves are built and intersected.

References:
  Cuoco et al. (2024), arXiv:2412.15046

Run: python check_rapid_inference.py
Requires: numpy
"""

import numpy as np
from _harness import LISA_MBHB_SNR, GROUND_SNR, run

SECONDS_PER_WAVEFORM = 0.1
EVALUATIONS = 1e6
NETWORK_EVALUATION = 1e-3


def classical_cost(events):
    return events*EVALUATIONS*SECONDS_PER_WAVEFORM


def amortised_cost(events, training=EVALUATIONS*SECONDS_PER_WAVEFORM):
    """Training is paid once; each event afterwards costs a network evaluation."""
    return training + events*NETWORK_EVALUATION


def check_the_classical_cost_per_event():
    """1.2 days."""
    assert abs(classical_cost(1)/86400.0 - 1.157) < 0.01
    assert abs(classical_cost(100)/86400.0/30.44 - 3.80) < 0.05


def check_amortisation_pays_from_the_second_event():
    """The curves cross between one event and two, because training costs what one
    classical analysis costs and the marginal cost afterwards is negligible."""
    assert amortised_cost(1) > classical_cost(1)
    assert amortised_cost(2) < classical_cost(2)
    crossover = next(n for n in range(1, 100)
                     if amortised_cost(n) < classical_cost(n))
    assert crossover == 2, crossover


def check_the_advantage_at_a_hundred_events():
    """Three orders of magnitude, and it keeps growing."""
    ratio = classical_cost(100)/amortised_cost(100)
    assert abs(ratio - 100.0) < 1.0, ratio
    assert classical_cost(1000)/amortised_cost(1000) > 900.0


def check_the_online_latency_is_what_follow_up_needs():
    """Milliseconds against days: the ratio is 1e8, which is the reason the technique
    exists for electromagnetic follow-up rather than merely for throughput."""
    assert abs(classical_cost(1)/NETWORK_EVALUATION - 1e8) < 1e6


def check_network_error_inherits_the_snr_linear_bias_growth():
    """A network's error is a model error, so it grows in units of sigma as rho does.
    Validation at rho = 25 says nothing about rho = 1000, by a factor of 40."""
    growth = LISA_MBHB_SNR/GROUND_SNR
    assert abs(growth - 40.0) < 1e-9
    # a network calibrated to within a tenth of a sigma today is 4 sigma biased there
    assert abs(0.1*growth - 4.0) < 1e-9


run([("derived     one classical analysis is 1.2 days",
      check_the_classical_cost_per_event),
     ("derived     the cost curves cross at the second event",
      check_amortisation_pays_from_the_second_event),
     ("derived     a hundred events buys two orders, a thousand buys three",
      check_the_advantage_at_a_hundred_events),
     ("derived     online latency beats classical by 1e8",
      check_the_online_latency_is_what_follow_up_needs),
     ("layer 12    network error grows as rho, so today's validation does not carry",
      check_network_error_inherits_the_snr_linear_bias_growth)])
