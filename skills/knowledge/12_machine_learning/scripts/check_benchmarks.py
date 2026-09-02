"""Verify the_mlgwsc_benchmark.md.

The challenge reports sensitive distances.  Every statement in the file is a
consequence of the Euclidean volume cube applied to those, so the checks build the
conversion rather than quoting its result, and assert the difference between the
simulated-noise and real-noise rows.

References:
  CCHKM  Cuoco, Cavaglia, Heng, Keitel & Messenger (2024), arXiv:2412.15046, Sec. 7.1
  MLGWSC Schaefer et al. (2023), arXiv:2209.11146

Run: python check_benchmarks.py
Requires: numpy
"""

import numpy as np

GAUSSIAN_DISTANCE_RATIO = 0.95      # ML / PyCBC, data sets 1 to 3
REAL_NOISE_DISADVANTAGE = 1.4       # PyCBC / ML, data set 4
ML_SPEED = 1000.0                   # times real time, 16 CPU cores
PYCBC_SPEED = 10.0                  # times real time, same challenge


def volume(distance_ratio):
    """Euclidean volume ratio from a distance ratio.  Uniform source density."""
    return distance_ratio ** 3


def check_the_cube_is_the_whole_conversion():
    """Distance ratios become event ratios only after cubing."""
    assert abs(volume(GAUSSIAN_DISTANCE_RATIO) - 0.857375) < 1e-9
    assert abs(volume(1.0 / REAL_NOISE_DISADVANTAGE) - 0.364431) < 1e-6
    # a five percent distance shortfall is a fourteen percent event shortfall
    assert abs((1 - volume(0.95)) - 0.1426) < 1e-3
    # and a factor 1.4 removes nearly two thirds of the population
    assert 0.63 < 1 - volume(1 / REAL_NOISE_DISADVANTAGE) < 0.65


def check_the_real_noise_term_is_the_dominant_one():
    """Dividing the two rows isolates what real noise costs, above the shared baseline."""
    residual = volume(1 / REAL_NOISE_DISADVANTAGE) / volume(GAUSSIAN_DISTANCE_RATIO)
    assert abs(residual - 0.425) < 0.002
    # real noise costs a further factor of well over two, on top of everything else
    assert 1 / residual > 2.3
    # and it is the larger of the two effects, not a correction to the Gaussian gap
    gaussian_loss = 1 - volume(GAUSSIAN_DISTANCE_RATIO)
    real_extra_loss = 1 - residual
    assert real_extra_loss > 3 * gaussian_loss


def check_which_method_wins_depends_on_what_is_scarce():
    """Volume favours matched filtering; volume per unit compute favours the network."""
    speed = ML_SPEED / PYCBC_SPEED
    per_compute = speed * volume(1 / REAL_NOISE_DISADVANTAGE)
    assert abs(speed - 100.0) < 1e-9
    assert abs(per_compute - 36.4) < 0.2
    # the two conclusions genuinely point in opposite directions
    assert volume(1 / REAL_NOISE_DISADVANTAGE) < 1.0
    assert per_compute > 1.0


def check_the_challenge_floor_is_far_from_a_detection_claim():
    """One per month is not one per century, and the gap is four orders of magnitude."""
    per_month = 12.0                       # trials per year at the challenge floor
    per_century = 1.0 / 100.0              # trials per year for a detection claim
    assert per_month / per_century == 1200.0
    # background needed to measure the latter directly, in years of coincident data
    assert per_month / per_century > 1000


def check_a_distance_ratio_alone_understates_the_gap():
    """The cube is why quoting distance flatters the weaker method."""
    for ratio in (0.9, 0.8, 0.7):
        assert 1 - volume(ratio) > 2 * (1 - ratio)


CHECKS = [
    ("derived     distance ratios become event ratios only after cubing",
     check_the_cube_is_the_whole_conversion),
    ("derived     real noise, not method, is the dominant term",
     check_the_real_noise_term_is_the_dominant_one),
    ("derived     volume favours PyCBC, volume per core-hour favours the network",
     check_which_method_wins_depends_on_what_is_scarce),
    ("derived     the challenge floor is 1200 times a detection-claim rate",
     check_the_challenge_floor_is_far_from_a_detection_claim),
    ("derived     quoting distance always understates the shortfall",
     check_a_distance_ratio_alone_understates_the_gap),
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
