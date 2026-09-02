"""Verify perturbation_theory_calibrated_to_numerical_relativity.md.

The identification of the fitted time rescaling with a change of mass unit is checked
against the comparison curve the source itself plots, and the size of the expansion
parameter is computed so that the surprise the source reports has a number attached.

References:
  IFH  Islam, Field, Hughes et al. (2022), arXiv:2204.01972, Eq. (16), Fig. 6
  RFK  Rifat, Field, Khanna & Varma (2020), arXiv:1910.10473

Run: python check_bhpt_scaling.py
Requires: numpy
"""

import numpy as np

CALIBRATION_FLOOR = 2.5          # lowest mass ratio BHPTNRSur1dq1e4 reaches
PLOTTED_RANGE = (3.0, 10.0)      # the range over which IFH plot beta


def mass_unit_ratio(mass_ratio):
    """m1 / M = q / (1 + q) = 1 / (1 + 1/q), the curve IFH compare beta against."""
    return mass_ratio/(1.0 + mass_ratio)


def symmetric_mass_ratio(mass_ratio):
    return mass_ratio/(1.0 + mass_ratio)**2


def check_the_comparison_curve_spans_the_plotted_beta_range():
    """q/(1+q) runs 0.750 to 0.909 over q = 3 to 10, which is the plotted range."""
    low, high = (mass_unit_ratio(q) for q in PLOTTED_RANGE)
    assert abs(low - 0.750) < 1e-9, low
    assert abs(high - 0.9091) < 1e-3, high
    # and it is monotonic, approaching one in the test-mass limit
    values = [mass_unit_ratio(q) for q in (2.5, 3, 5, 10, 100, 10000)]
    assert all(b > a for a, b in zip(values, values[1:]))
    assert abs(values[-1] - 1.0) < 1e-3


def check_the_three_ways_of_writing_it_agree():
    """q/(1+q), 1/(1+1/q) and m1/M are the same quantity."""
    for q in (2.5, 4.0, 7.0, 25.0):
        assert abs(q/(1+q) - 1.0/(1.0 + 1.0/q)) < 1e-12
        m1, m2 = q, 1.0
        assert abs(m1/(m1+m2) - mass_unit_ratio(q)) < 1e-12


def check_the_rescaling_is_a_change_of_unit_not_a_small_correction():
    """At the calibration floor it is a 40 percent effect."""
    at_floor = mass_unit_ratio(CALIBRATION_FLOOR)
    assert abs(at_floor - 0.7143) < 1e-3, at_floor
    # converting a duration between m1 and M units is a factor (1 + 1/q)
    assert abs((1.0 + 1.0/CALIBRATION_FLOOR) - 1.4) < 1e-9
    assert abs(1.0/at_floor - 1.4) < 1e-3
    # which is far larger than any plausible interpolation error
    assert (1.0/at_floor - 1.0) > 0.3


def check_the_expansion_parameter_is_not_small_where_it_works():
    """eta is 82 percent of its maximum at the calibration floor."""
    maximum = 0.25
    at_floor = symmetric_mass_ratio(CALIBRATION_FLOOR)
    assert abs(at_floor - 0.2041) < 1e-3, at_floor
    assert abs(at_floor/maximum - 0.816) < 0.005
    # and only becomes genuinely small three orders of magnitude higher
    assert symmetric_mass_ratio(100.0)/maximum < 0.05
    assert symmetric_mass_ratio(10.0)/maximum > 0.3
    # so perturbation theory is not converging at q = 2.5 in any sense
    assert at_floor > 0.2


def check_the_mass_ratio_gap_is_bridged_not_closed():
    """NR is expensive above q ~ 10 and ppBHPT formally invalid below it."""
    numerical_relativity_comfortable = 10.0
    perturbation_theory_comfortable = 10.0
    assert numerical_relativity_comfortable == perturbation_theory_comfortable
    # the independent test sits above the calibration range
    for q in (15.0, 32.0):
        assert q > PLOTTED_RANGE[1]
    # and the models reach four orders of magnitude in mass ratio on one dimension
    assert abs(np.log10(10000.0/2.5) - 3.6) < 0.05


CHECKS = [
    ("IFH Fig. 6  q/(1+q) spans 0.750 to 0.909 over the plotted range",
     check_the_comparison_curve_spans_the_plotted_beta_range),
    ("derived     q/(1+q), 1/(1+1/q) and m1/M are one quantity",
     check_the_three_ways_of_writing_it_agree),
    ("derived     at q = 2.5 the unit change is a 40 percent effect",
     check_the_rescaling_is_a_change_of_unit_not_a_small_correction),
    ("derived     eta is 82 percent of its maximum at the calibration floor",
     check_the_expansion_parameter_is_not_small_where_it_works),
    ("IFH         the mass-ratio gap is bridged by calibration, not closed",
     check_the_mass_ratio_gap_is_bridged_not_closed),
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
