"""Verify surrogates_for_exotic_compact_objects.md.

Places the reported 1e-3 mismatch against the criteria the repository already carries,
and counts what the equal-mass head-on restriction is worth in training density.

Reference:
  L24  Luna et al. (2024), Phys. Rev. D 110, 024004, arXiv:2404.01395v2

Run: python check_eco_surrogates.py
Requires: numpy
"""

import numpy as np

REPORTED_MISMATCH = 1.0e-3      # L24, "below 10^-3"
NR_TRUNCATION_FLOOR = 1.0e-4    # layer 03, for binary black holes


def requirement(signal_to_noise, sources=1):
    """LWG Sec. 3.2.2, via waveform_accuracy_requirements.md."""
    return 1.0 / (sources * signal_to_noise ** 2)


def check_a_thousandth_is_an_snr_thirty_two_waveform():
    reach = 1.0 / np.sqrt(REPORTED_MISMATCH)
    assert abs(reach - 31.62) < 0.01, reach
    # passes for a typical source, fails for a loud one
    assert REPORTED_MISMATCH < requirement(20)
    assert REPORTED_MISMATCH > requirement(100)
    assert abs(requirement(20) / REPORTED_MISMATCH - 2.5) < 1e-9
    assert abs(REPORTED_MISMATCH / requirement(100) - 10.0) < 1e-9


def check_it_sits_above_the_black_hole_truncation_floor():
    """Ten times above, so the model's own error dominates any BBH-style floor.  The
    Proca simulations have no published counterpart to that floor, which is the point
    the file makes: the number being added is unquantified, not zero."""
    assert REPORTED_MISMATCH > NR_TRUNCATION_FLOOR
    assert abs(REPORTED_MISMATCH / NR_TRUNCATION_FLOOR - 10.0) < 1e-9


def check_the_equal_mass_head_on_restriction_is_worth_the_whole_budget():
    """N^(1/d): one dimension is the friendliest case there is, and every physical
    generalisation costs a root."""
    training = 100.0
    density = {d: training ** (1.0 / d) for d in (1, 2, 3, 7)}
    assert abs(density[1] - 100.0) < 1e-9
    assert abs(density[2] - 10.0) < 1e-9
    assert abs(density[3] - 4.64) < 0.01
    assert abs(density[7] - 1.93) < 0.01
    # adding a mass ratio alone costs a factor of ten in per-axis density
    assert abs(density[1] / density[2] - 10.0) < 1e-9
    # and the seven-dimensional case falls below two points per axis at this size,
    # which is why NRSur7dq4 needed 1528 rather than 100
    assert density[7] < 2.0
    assert abs(1528 ** (1.0 / 7.0) - 2.85) < 0.01


def check_a_good_fit_from_either_model_does_not_discriminate():
    """Two hypotheses both reaching the data's information limit are not separated by
    their fit quality.  Sprung as arithmetic: at SNR 20 the distinguishable mismatch
    is 2.5e-3, and both models sit below it, so both are indistinguishable from the
    data and therefore from each other on this statistic alone."""
    resolvable = requirement(20)
    black_hole_model = 1.0e-4       # a released BBH surrogate's typical figure
    exotic_model = REPORTED_MISMATCH
    assert black_hole_model < resolvable
    assert exotic_model < resolvable
    # the difference between the two models is itself below what the data resolves
    assert abs(exotic_model - black_hole_model) < resolvable


CHECKS = [
    ("LWG           1e-3 is adequate to SNR 32, and no further",
     check_a_thousandth_is_an_snr_thirty_two_waveform),
    ("layer 03      it sits ten times above the BBH truncation floor",
     check_it_sits_above_the_black_hole_truncation_floor),
    ("derived       equal-mass head-on is one dimension: the friendliest case",
     check_the_equal_mass_head_on_restriction_is_worth_the_whole_budget),
    ("derived       a good fit from either model does not discriminate",
     check_a_good_fit_from_either_model_does_not_discriminate),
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
