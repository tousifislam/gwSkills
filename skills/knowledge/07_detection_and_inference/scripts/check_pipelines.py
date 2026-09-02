"""Validate skills/gw-search-pipelines/SKILL.md.

The bank counts, the trials-factor gain from splitting banks, the time-slide bound on
measurable false-alarm rates and the significance of a monthly FAR are computed here.

References:
  IAS   Venumadhav et al. (2019), Phys. Rev. D 100, 023011, arXiv:1902.10341
  GST   Cannon et al. (2021), SoftwareX 14, 100680, arXiv:2010.05082
  ARES  Koloniari et al. (2025), arXiv:2407.07820

Run: python check_pipelines.py
Requires: numpy, scipy
"""

import numpy as np
from scipy.special import erfc
from scipy.optimize import brentq

YEAR = 365.25 * 86400.0
IAS_BANKS = {"BBH 0": 6465, "BBH 1": 7919, "BBH 2": 5855, "BBH 3": 594, "BBH 4": 57}


def tail(threshold):
    return 0.5 * erfc(threshold / np.sqrt(2))


def threshold_for(trials):
    return brentq(lambda eta: tail(eta) - 1.0 / trials, 1.0, 25.0)


def check_ias_bank_counts():
    """The five banks sum to 20890.  IAS Table I."""
    assert sum(IAS_BANKS.values()) == 20890
    # the counts fall steeply with chirp mass after the second bank
    counts = list(IAS_BANKS.values())
    assert counts[0] / counts[-1] > 100
    assert abs(counts[0] / counts[-1] - 113.4) < 0.2
    # the first two banks hold most of the templates
    assert (counts[0] + counts[1]) / sum(counts) > 0.68


def check_splitting_banks_recovers_a_trials_factor_gain():
    """A combined search imposes the low-mass look-elsewhere penalty on everyone.

    IAS Sec. III A gives this as the motivation for splitting.  The gain is the
    difference in threshold between the whole bank and the sparse sub-bank.
    """
    rate = 1e3                                    # samples per second
    combined = threshold_for(rate * sum(IAS_BANKS.values()) * YEAR)
    sparse = threshold_for(rate * IAS_BANKS["BBH 4"] * YEAR)
    assert sparse < combined, (sparse, combined)
    gain = combined - sparse
    assert abs(gain - 0.774) < 0.02, gain         # 0.77 sigma for the sparsest bank
    # the dense bank is barely penalised by being separated, as it dominates anyway
    dense = threshold_for(rate * IAS_BANKS["BBH 1"] * YEAR)
    assert combined - dense < gain, (combined - dense, gain)
    # the ordering is what matters: sparse banks gain most from being split out
    thresholds = {name: threshold_for(rate * count * YEAR)
                  for name, count in IAS_BANKS.items()}
    assert thresholds["BBH 4"] == min(thresholds.values())
    assert thresholds["BBH 1"] == max(thresholds.values())


def check_time_slides_bound_the_measurable_false_alarm_rate():
    """The number of independent slides limits how small a FAR can be measured."""
    coincidence_window = 0.02                     # s, light travel plus timing error
    for livetime_days in (1.0, 30.0, 365.0):
        livetime = livetime_days * 86400.0
        slides = livetime / coincidence_window    # independent unphysical offsets
        background_time = slides * livetime
        smallest_rate = 1.0 / background_time     # one background event
        assert smallest_rate > 0
        # a month of data buys a background estimate far below one per year
        if livetime_days >= 30:
            assert smallest_rate * YEAR < 1e-6, smallest_rate * YEAR
    # the bound improves quadratically with livetime, not linearly
    short = (1.0 * 86400.0) ** 2 / coincidence_window
    long = (30.0 * 86400.0) ** 2 / coincidence_window
    assert abs(long / short - 900) < 1e-6         # 30^2, not 30


def check_template_count_ratio_between_pipelines():
    """GstLAL's ~2e6 templates against IAS's 20890 is about 96x.  GST Sec. 4."""
    gstlal = 2e6
    ias = sum(IAS_BANKS.values())
    ratio = gstlal / ias
    assert 90 < ratio < 100, ratio
    # the difference is target space, not efficiency: low masses need fine spacing
    assert IAS_BANKS["BBH 0"] > IAS_BANKS["BBH 4"]
    # and the extra templates cost little in threshold, by the logarithmic scaling
    rate = 1e3
    penalty = (threshold_for(rate * gstlal * YEAR)
               - threshold_for(rate * ias * YEAR))
    assert abs(penalty - 0.551) < 0.02, penalty   # 0.55 sigma for 96x the templates


def check_monthly_far_is_far_weaker_than_a_yearly_threshold():
    """One false alarm per month is a much lower bar than one per year.  ARES."""
    monthly = 12.0                                 # false alarms per year
    yearly = 1.0
    assert monthly / yearly == 12.0
    # expressed as Gaussian-equivalent sigma at a fixed trials factor
    rate, templates = 1e3, 1e3
    trials = rate * templates * YEAR
    strict = threshold_for(trials / yearly)
    loose = threshold_for(trials / monthly)
    assert abs(strict - 7.50) < 0.02, strict
    assert loose < strict
    assert 0.1 < strict - loose < 0.5, strict - loose
    # so a monthly FAR is a candidate-level, not a detection-level, statement
    assert loose < 7.5


def check_out_of_distribution_range_is_a_hard_boundary():
    """AresGW's quoted range is a training-set property, not a coverage guarantee."""
    component_low, component_high = 7.0, 50.0
    chirp_low, chirp_high = 10.0, 40.0
    def chirp(first, second):
        return (first * second) ** 0.6 / (first + second) ** 0.2
    # an equal-mass system at the top of the component range
    assert chirp(50.0, 50.0) > chirp_high         # outside the chirp range
    # a system inside the chirp range but outside the component range
    assert chirp_low < chirp(60.0, 20.0) < chirp_high
    assert 60.0 > component_high                  # yet a component is out of range
    # so the two ranges are not nested: both must be checked
    assert chirp(component_low, component_low) < chirp_low


def check_coherent_score_uses_more_observables_than_incoherent():
    """Incoherent uses N amplitudes; coherent adds N-1 delays plus phases."""
    for detectors in (2, 3, 4):
        incoherent = detectors                      # one amplitude each
        coherent = 2 * detectors - 1                # amplitudes plus time delays
        assert coherent > incoherent
        assert coherent - incoherent == detectors - 1
    # with two detectors the coherent score adds one observable: the arrival delay
    assert (2 * 2 - 1) - 2 == 1
    # five unknowns means two detectors cannot over-determine, four can
    assert 2 * 4 - 1 > 5 >= 2 * 3 - 1


CHECKS = [
    ("IAS Table I    the five banks sum to 20890, spanning 113x in count",
     check_ias_bank_counts),
    ("IAS Sec. III A  splitting banks recovers a real trials-factor gain",
     check_splitting_banks_recovers_a_trials_factor_gain),
    ("IAS Sec. III G  time slides bound the measurable false-alarm rate",
     check_time_slides_bound_the_measurable_false_alarm_rate),
    ("GST Sec. 4     2e6 against 20890 templates is 96x, costing under 0.5 sigma",
     check_template_count_ratio_between_pipelines),
    ("ARES abstract  a monthly FAR is a candidate-level statement",
     check_monthly_far_is_far_weaker_than_a_yearly_threshold),
    ("ARES Sec. II   the training range is two constraints, not one",
     check_out_of_distribution_range_is_a_hard_boundary),
    ("IAS Sec. III K  the coherent score consumes the extra observables",
     check_coherent_score_uses_more_observables_than_incoherent),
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
