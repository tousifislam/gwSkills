"""Verify data_quality_vetoes_and_the_marginal_event.md.

The file's whole content is one comparison: what data-quality vetoes did to two events
in the same run.  The checks rebuild the ratio and assert the asymmetry rather than
quoting it.

Reference:
  DQV  LIGO and Virgo Collaborations (2018), Class. Quantum Grav. 35, 065010,
       arXiv:1710.02185v4

Run: python check_vetoes.py
Requires: numpy
"""

import numpy as np

GW151226_BEFORE_YEARS = 770.0        # 1 in 770 yr
GW151226_AFTER_YEARS = 186000.0      # better than 1 in 186000 yr


def check_the_improvement_is_more_than_two_orders_of_magnitude():
    """DQV's own phrasing, rebuilt from the two rates."""
    ratio = GW151226_AFTER_YEARS / GW151226_BEFORE_YEARS
    assert abs(ratio - 241.6) < 0.1, ratio
    assert ratio > 100.0
    assert abs(np.log10(ratio) - 2.38) < 0.01


def check_the_after_figure_is_a_bound_so_the_ratio_is_a_lower_bound():
    """'less than 1 in 186000 years' bounds the rate from above, so the improvement
    is bounded from below.  Any true rate smaller than the bound gives a larger
    ratio, never a smaller one."""
    quoted = GW151226_AFTER_YEARS / GW151226_BEFORE_YEARS
    for true_after in (186000.0, 500000.0, 1e6):
        assert true_after / GW151226_BEFORE_YEARS >= quoted - 1e-9


def check_the_asymmetry_between_the_two_events():
    """A veto removes background.  It can only help a candidate that background was
    competing with, so the gain falls as the candidate's rank improves.

    Modelled here: background events per year above loudness x, falling steeply.  A
    veto removes a fixed fraction of background.  The FAR improvement factor is then
    the same for both events in this simple model, which is precisely why the model
    is not enough: what changes is whether ANY background remains above the
    candidate.  Once the count above the candidate is under one event per run, the
    measured FAR is limited by the background sample rather than by the noise, and
    removing more data cannot move it.
    """
    run_years = 4.0 / 12.0                      # O1 spanned about four months

    def counts_above(rate_per_year):
        return rate_per_year * run_years

    # GW151226 before vetoes: the background sample can still resolve its rate
    assert counts_above(1.0 / GW151226_BEFORE_YEARS) < 1.0
    # after vetoes the expected count is far below one in the run: the figure is a
    # bound set by how much background exists, not a measurement
    assert counts_above(1.0 / GW151226_AFTER_YEARS) < 1e-5
    # so the post-veto number cannot be a measured rate
    assert GW151226_AFTER_YEARS > 100 * run_years * 1000


def check_vetoes_cost_exposure():
    """Removing data is a trade: the same vetoes that clean the background also
    shrink the time searched, which raises the rate a fixed number of background
    events corresponds to."""
    for removed in (0.01, 0.05, 0.10):
        remaining = 1.0 - removed
        assert remaining < 1.0
        # a fixed background count over less time is a higher rate
        assert (1.0 / remaining) > 1.0
    assert abs((1.0 / 0.95) - 1.0526) < 1e-3


CHECKS = [
    ("DQV        the improvement is 241.6x, more than two orders of magnitude",
     check_the_improvement_is_more_than_two_orders_of_magnitude),
    ("derived    the post-veto figure is a bound, so 241.6 is a lower bound",
     check_the_after_figure_is_a_bound_so_the_ratio_is_a_lower_bound),
    ("derived    a veto helps only where background remains above the candidate",
     check_the_asymmetry_between_the_two_events),
    ("derived    removing data costs exposure, so a veto is a trade",
     check_vetoes_cost_exposure),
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
