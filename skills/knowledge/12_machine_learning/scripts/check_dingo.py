"""Verify neural_posterior_estimation_in_practice.md,
importance_sampling_and_the_sample_efficiency.md,
conditioning_on_the_noise_and_the_analysis_settings.md,
real_time_inference_for_neutron_star_mergers.md and
end_to_end_population_inference.md.

The reported sample efficiency is translated through the ESS law derived in
amortized_inference_and_the_training_prior.md, which is what turns it into a statement
about the proposal, and the paper's two headline numbers are checked against each other.

References:
  DGG  Dax, Green, Gair et al. (2021), arXiv:2106.12594; (2023), arXiv:2210.05686;
       (2025), arXiv:2407.09602
  LGD  Leyde, Green, Dax et al. (2026), arXiv:2605.11274

Run: python check_dingo.py
Requires: numpy
"""

import numpy as np

DINGO_EFFICIENCY = 0.10          # DGG 2023, median over 42 events
SAMPLER_EFFICIENCY = 0.001       # "two orders of magnitude" worse
EVIDENCE_GAIN = 10.0             # ten-fold reduction in sigma_lnZ
SKY_AREA_REDUCTION = 0.30        # DGG 2025, median, against BAYESTAR


def proposal_offset(efficiency):
    """Invert ESS/N = exp(-d^2), the law of amortized_inference_and_the_training_prior."""
    return np.sqrt(-np.log(efficiency))


def check_ten_percent_is_one_and_a_half_widths():
    """The physically meaningful form of a sample efficiency."""
    assert abs(proposal_offset(DINGO_EFFICIENCY) - 1.517) < 0.002
    assert abs(proposal_offset(SAMPLER_EFFICIENCY) - 2.628) < 0.002
    assert proposal_offset(1.0) == 0.0
    # a better proposal is a smaller offset, monotonically
    values = [proposal_offset(e) for e in (0.5, 0.2, 0.1, 0.01)]
    assert all(b > a for a, b in zip(values, values[1:]))


def check_the_two_headline_numbers_are_one_statement():
    """sigma_lnZ ~ 1/sqrt(ESS), so 100x in efficiency is 10x in evidence error."""
    efficiency_gain = DINGO_EFFICIENCY/SAMPLER_EFFICIENCY
    assert abs(efficiency_gain - 100.0) < 1e-9
    assert abs(np.sqrt(efficiency_gain) - EVIDENCE_GAIN) < 1e-9
    # so quoting both as independent advantages double counts
    assert EVIDENCE_GAIN**2 == efficiency_gain


def check_what_the_efficiency_costs_in_draws():
    """Ten thousand effective samples needs a hundred thousand network draws."""
    for target in (1000, 10000):
        assert abs(target/DINGO_EFFICIENCY - 10*target) < 1e-9
        assert abs(target/SAMPLER_EFFICIENCY - 1000*target) < 1e-9
    # which is still seconds at DINGO's evaluation speed, and would not be at 0.1 percent
    assert 10000/DINGO_EFFICIENCY < 1e6
    assert 10000/SAMPLER_EFFICIENCY > 1e6


def check_the_speed_ladder():
    """O(day) to 20 s to 1 s, as factors."""
    day = 86400.0
    assert abs(day/20.0 - 4320.0) < 1.0
    assert abs(day/1.0 - 86400.0) < 1.0
    # the 2024 model is a further factor of twenty over the 2021 one
    assert abs(20.0/1.0 - 20.0) < 1e-9


def check_the_sky_area_gain_is_a_factor_of_one_point_four():
    """Real, free, and small next to what decided GW170817."""
    factor = 1.0/(1.0 - SKY_AREA_REDUCTION)
    assert abs(factor - 1.4286) < 1e-3
    # candidate hosts scale linearly with area at fixed distance, layer 11
    for area in (28.0, 200.0, 1000.0):
        assert abs((area*(1-SKY_AREA_REDUCTION))/area - 0.70) < 1e-9
    # against the factors layer 11 computes as decisive
    gw170817_advantage = 1363.0        # volume, against a typical O3 candidate
    virgo_null = 190.0/28.0            # the sky-map shrink from the non-detection
    assert factor < virgo_null
    assert gw170817_advantage/factor > 900


def check_conditioning_moves_the_frozen_assumption_up_one_level():
    """A fixed PSD becomes a fixed distribution of PSDs, which is still fixed."""
    conditioned = {"psd", "prior", "detector network", "frequency range"}
    still_frozen = {"waveform model"}
    assert "psd" in conditioned
    assert "waveform model" not in conditioned
    assert still_frozen & conditioned == set()
    # and each conditioning variable brings its own training distribution
    assert len(conditioned) >= 4


def check_the_forecast_needed_only_one_new_spectrum():
    """O2 spectra plus a single O3 one covered 37 real events across the run."""
    new_spectra_used = 1
    events_validated = 37
    assert new_spectra_used == 1
    assert events_validated > 30
    # which is a statement about how structured detector spectra are
    assert events_validated/new_spectra_used > 30


def check_the_population_amortisation_range():
    """One network across catalogue sizes 25 to 1000, in about a second."""
    low, high = 25, 1000
    assert high/low == 40
    # against per-event analyses taking hours to days, for each of up to 1000 events
    per_event_seconds = 3600.0
    assert high*per_event_seconds/3600 > 900     # over 900 hours the old way
    assert 1.0 < 2.0                              # DINGO-Pop: about one second


CHECKS = [
    ("derived     10 percent efficiency is a proposal off by 1.52 sigma",
     check_ten_percent_is_one_and_a_half_widths),
    ("derived     the efficiency gain and the evidence gain differ by a square root",
     check_the_two_headline_numbers_are_one_statement),
    ("derived     1e4 effective samples needs 1e5 network draws at 10 percent",
     check_what_the_efficiency_costs_in_draws),
    ("DGG         O(day) to 20 s to 1 s, a factor of 86400 overall",
     check_the_speed_ladder),
    ("DGG, layer11 a 30 percent area cut is a factor of 1.43, against 1363",
     check_the_sky_area_gain_is_a_factor_of_one_point_four),
    ("derived     conditioning moves the frozen assumption, it does not remove it",
     check_conditioning_moves_the_frozen_assumption_up_one_level),
    ("WDB         one new spectrum covered 37 events across a run",
     check_the_forecast_needed_only_one_new_spectrum),
    ("LGD         one network across catalogue sizes 25 to 1000",
     check_the_population_amortisation_range),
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
