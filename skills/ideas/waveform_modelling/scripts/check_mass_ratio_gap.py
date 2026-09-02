"""Verify intermediate_mass_ratio_gap.md.

Both walls are built from scratch: the numerical-relativity cost from the orbit count
and the Courant condition, the self-force wall from the post-adiabatic remainder
against the accuracy requirement.  The point of the file is that the two do not meet,
so the two walls have to be computed independently or the conclusion is assumed.

  cost ~ (1+q)^3 / q     orbits to merger go as 1/eta, the time step as 1/(1+q)
  remainder ~ eps        the term post-adiabatic order neglects

References:
  LWG   LISA Consortium Waveform Working Group (2023), arXiv:2311.01300, Sec. 2.3, 4.1.5

Run: python check_mass_ratio_gap.py
Requires: numpy
"""

import numpy as np
from _harness import LISA_MBHB_SNR, GROUND_SNR, mismatch_target, dephasing, run

REQUIRED = dephasing(mismatch_target(LISA_MBHB_SNR))          # 1.41e-3 rad
GROUND_REQUIRED = dephasing(mismatch_target(GROUND_SNR))      # 5.66e-2 rad


def symmetric_ratio(q):
    return q/(1.0 + q)**2


def cost(q):
    """Orbits to merger scale as 1/eta; the Courant time step as 1/(1+q)."""
    return (1.0/symmetric_ratio(q))*(1.0 + q)


def check_the_cost_scaling_is_what_the_two_effects_give():
    """(1/eta)(1+q) is (1+q)^3/q, built rather than asserted."""
    for q in (1.0, 4.0, 10.0, 100.0, 1000.0):
        assert abs(cost(q) - (1.0 + q)**3/q) < 1e-6*cost(q)
    assert abs(cost(1.0) - 8.0) < 1e-9


def check_numerical_relativity_costs_thirteen_hundred_at_q_one_hundred():
    """Relative to equal mass, and 77 times going from q=10 to q=100."""
    relative = {q: cost(q)/cost(1.0) for q in (4.0, 10.0, 100.0, 1000.0)}
    assert abs(relative[4.0] - 3.9) < 0.05, relative[4.0]
    assert abs(relative[10.0] - 16.6) < 0.1, relative[10.0]
    assert abs(relative[100.0] - 1288.0) < 2.0, relative[100.0]
    assert abs(relative[1000.0] - 1.25e5) < 1e3, relative[1000.0]
    assert abs(cost(100.0)/cost(10.0) - 77.4) < 0.5


def check_the_self_force_wall_at_q_one_hundred():
    """The post-adiabatic remainder of 1e-2 rad exceeds the requirement by 7.1."""
    remainder = 1.0/100.0
    assert remainder > REQUIRED
    assert abs(remainder/REQUIRED - 7.07) < 0.05, remainder/REQUIRED
    # while at EMRI mass ratios it passes with room to spare
    assert (1.0/1e5) < REQUIRED
    assert abs(REQUIRED/(1.0/1e5) - 141.0) < 1.0
    # and at q = 1000 it passes only barely
    assert (1.0/1000.0) < REQUIRED
    assert REQUIRED/(1.0/1000.0) < 2.0


def check_neither_method_reaches_the_requirement_at_q_one_hundred():
    """The claim the file exists to make: the domains do not overlap."""
    q = 100.0
    self_force_fails = (1.0/q) > REQUIRED
    numerical_relativity_expensive = cost(q)/cost(1.0) > 1000.0
    assert self_force_fails and numerical_relativity_expensive


def check_the_gap_is_opened_by_the_requirement_not_the_mass_ratio():
    """At the ground-based requirement the self-force wall moves down to q ~ 18."""
    assert GROUND_REQUIRED > REQUIRED
    lisa_wall = 1.0/REQUIRED
    ground_wall = 1.0/GROUND_REQUIRED
    assert abs(lisa_wall - 707.0) < 5.0, lisa_wall
    assert abs(ground_wall - 17.7) < 0.5, ground_wall
    # the wall moves by the ratio of the two requirements, a factor of 40
    assert abs(lisa_wall/ground_wall - 40.0) < 0.5
    assert abs(LISA_MBHB_SNR/GROUND_SNR - 40.0) < 1e-9


run([("derived     (1/eta)(1+q) reproduces (1+q)^3/q",
      check_the_cost_scaling_is_what_the_two_effects_give),
     ("derived     q=100 costs 1288 times equal mass, and 77 times q=10",
      check_numerical_relativity_costs_thirteen_hundred_at_q_one_hundred),
     ("derived     the post-adiabatic remainder is 7.1 times too large at q=100",
      check_the_self_force_wall_at_q_one_hundred),
     ("derived     neither method reaches the requirement at q=100",
      check_neither_method_reaches_the_requirement_at_q_one_hundred),
     ("derived     the wall moves with the SNR, by exactly the SNR ratio",
      check_the_gap_is_opened_by_the_requirement_not_the_mass_ratio)])
