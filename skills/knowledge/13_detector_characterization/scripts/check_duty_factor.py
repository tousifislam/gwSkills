"""Verify duty_factor_and_coincident_observing_time.md.

Reference:
  O3P  Buikema et al., Phys. Rev. D 102, 062003 (2020), arXiv:2008.01301

Run: python check_duty_factor.py
"""


def check_hanford_livingston_coincident_fraction():
    """O3 duty factors 0.746 and 0.770 imply 57.4 percent coincidence."""
    hanford = 0.746
    livingston = 0.770
    coincident = hanford * livingston
    assert abs(coincident - 0.57442) < 1e-5, coincident
    assert abs(min(hanford, livingston) - coincident - 0.17158) < 1e-5


def check_full_network_fraction_compounds_fast():
    """For independent 75 percent duty factors, all-on time is 0.75^N."""
    expected = {2: 0.5625, 3: 0.421875, 4: 0.31640625, 5: 0.2373046875}
    for detectors, fraction in expected.items():
        assert abs(0.75 ** detectors - fraction) < 1e-12
    assert expected[5] < 0.25
    assert expected[5] < expected[4] < expected[3] < expected[2]


def check_range_difference_cubes_into_volume_difference():
    """134/111 in range is about 1.21, or 1.76 in Euclidean volume."""
    range_ratio = 134.0 / 111.0
    volume_ratio = range_ratio ** 3
    assert abs(range_ratio - 1.2072) < 5e-4, range_ratio
    assert abs(volume_ratio - 1.759) < 0.002, volume_ratio


def check_the_independent_product_is_an_estimate_not_a_bound():
    """The knowledge file says to treat 57.4 percent as an estimate rather than a
    bound, because downtime is not perfectly independent.  Checked by bracketing:
    the product sits strictly between the two correlated extremes, so correlation
    can move the true value either way.
    """
    hanford, livingston = 0.746, 0.770
    independent = hanford * livingston
    # perfectly correlated uptime is the best case for coincidence
    best = min(hanford, livingston)
    # perfectly anti-correlated uptime, so downtime never overlaps, is the worst
    worst = max(0.0, hanford + livingston - 1.0)
    assert worst < independent < best, (worst, independent, best)
    assert abs(worst - 0.516) < 5e-4, worst
    assert abs(best - 0.746) < 1e-9, best
    # the bracket is wide enough that the product cannot be quoted as a limit
    assert (best - worst) > 0.2


CHECKS = [
    ("O3P Table I  H1/L1 duty factors imply 57.4 percent coincidence",
     check_hanford_livingston_coincident_fraction),
    ("derived      full-network observing time compounds as duty^N",
     check_full_network_fraction_compounds_fast),
    ("O3P Table I  range differences cube into volume differences",
     check_range_difference_cubes_into_volume_difference),
    ("derived      the product is an estimate: correlation brackets it either way",
     check_the_independent_product_is_an_estimate_not_a_bound),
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
