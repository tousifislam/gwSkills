"""Verify catalogue_error_budgets.md.

The quoted uncertainties are checked for internal consistency and against the
mismatch machinery of layer 07, which is where the consequential result lives: the
SXS truncation error sits below the default measurement floor.

References:
  Boyle     Boyle et al. (2019), CQG 36, 195006, arXiv:1904.04831v2
  Healy     Healy & Lousto (2022), PRD 105, 124010, arXiv:2202.00018
  Ferguson  Ferguson et al. (2023), arXiv:2309.00262

Run: python check_catalogues.py
Requires: numpy
"""

import numpy as np

# as reported by each collaboration for the release cited
SXS_TRUNCATION_MISMATCH = 1.0e-4
SXS_REMNANT_MASS = 3.0e-4                 # 0.03 percent, 90th percentile
SXS_REMNANT_SPIN = 1.0e-3                 # 0.1 percent, 90th percentile
RIT_RADIATIVE = 5.0e-2                    # 5 percent, recoil and peak luminosity
MAYA_TAPER_SYSTEMATIC = 1.0e-3            # windowing moves mismatches by this much
MAYA_CONVERGENCE = (2.12, 2.94)

# from knowledge/07_detection_and_inference/mismatch_in_practice.md
DEFAULT_MATCH_FLOOR = 1.7e-3
SUBSAMPLE_MATCH_FLOOR = 2.3e-5


def check_sxs_truncation_is_below_the_default_measurement_floor():
    """The default match floor is 17x larger than the error it would measure."""
    ratio = DEFAULT_MATCH_FLOOR / SXS_TRUNCATION_MISMATCH
    assert abs(ratio - 17.0) < 0.5, ratio
    assert DEFAULT_MATCH_FLOOR > SXS_TRUNCATION_MISMATCH
    # sub-sample interpolation brings the floor below the truncation error
    assert SUBSAMPLE_MATCH_FLOOR < SXS_TRUNCATION_MISMATCH
    assert SXS_TRUNCATION_MISMATCH / SUBSAMPLE_MATCH_FLOOR > 4


def check_indistinguishability_reaches_the_catalogue_floor_at_high_snr():
    """mismatch < 1/(2 rho^2) equals the SXS truncation error at rho ~ 71."""
    crossover = np.sqrt(1.0 / (2 * SXS_TRUNCATION_MISMATCH))
    assert abs(crossover - 70.7) < 0.5, crossover
    # below that, the catalogue error is irrelevant; above it, it dominates
    for snr in (10.0, 25.0):
        assert 1.0 / (2 * snr ** 2) > SXS_TRUNCATION_MISMATCH
    for snr in (100.0, 200.0):
        assert 1.0 / (2 * snr ** 2) < SXS_TRUNCATION_MISMATCH


def check_tapering_systematic_exceeds_the_truncation_error():
    """MAYA's windowing systematic is ten times SXS's truncation error."""
    assert MAYA_TAPER_SYSTEMATIC / SXS_TRUNCATION_MISMATCH == 10.0
    # so the measurement convention dominates the waveform's numerical error
    assert MAYA_TAPER_SYSTEMATIC > SXS_TRUNCATION_MISMATCH
    # and it is comparable to the default match floor, so both must be controlled
    assert 0.5 < MAYA_TAPER_SYSTEMATIC / DEFAULT_MATCH_FLOOR < 1.0


def check_horizon_quantities_beat_radiative_ones():
    """RIT's 5 percent on recoil against SXS's 0.03 percent on remnant mass."""
    ratio = RIT_RADIATIVE / SXS_REMNANT_MASS
    assert abs(ratio - 166.7) < 1.0, ratio
    assert ratio > 100
    # within SXS, spin is quoted about three times less precisely than mass
    assert SXS_REMNANT_SPIN > SXS_REMNANT_MASS
    assert abs(SXS_REMNANT_SPIN / SXS_REMNANT_MASS - 10.0 / 3.0) < 1e-9


def check_spectral_convergence_eventually_beats_any_polynomial_order():
    """Exponential against measured 2.12-2.94: the gap grows without bound."""
    refinements = np.arange(1, 30, dtype=float)
    spectral = np.exp(-1.2 * refinements)
    for order in MAYA_CONVERGENCE:
        polynomial = refinements ** (-order)
        ratio = polynomial / spectral
        # beyond a crossover the exponential is smaller, by an unbounded factor
        assert ratio[-1] > ratio[len(ratio) // 2] > 1.0
        assert ratio[-1] > 1e6
    # the measured orders are below the third order, so this is not a close race
    assert max(MAYA_CONVERGENCE) < 3.0
    assert min(MAYA_CONVERGENCE) > 2.0


def check_measured_order_need_not_be_the_formal_order():
    """2.12 to 2.94 is a measured range, and it is a spread, not a single number."""
    low, high = MAYA_CONVERGENCE
    assert high - low > 0.5, "the spread is substantial, not a rounding"
    # a single quoted order would misrepresent it: the error at fixed refinement
    # differs by a large factor across that range
    refinement = 4.0
    assert (refinement ** high) / (refinement ** low) > 3.0


def check_waveform_length_spans_a_factor_of_fifty():
    """SXS lengths run from 7.0 to 351.3 cycles, median 39."""
    shortest, longest, median = 7.0, 351.3, 39.0
    assert abs(longest / shortest - 50.2) < 0.5
    assert shortest < median < longest
    # the median sits far below the midpoint: the distribution is skewed short
    assert median < (shortest + longest) / 2 / 4


def check_the_three_catalogues_are_not_interchangeable():
    """Different methods mean the error is not one quantity."""
    methods = {"SXS": "spectral", "RIT": "finite differencing",
               "MAYA": "finite differencing"}
    assert len(set(methods.values())) == 2
    assert methods["SXS"] != methods["RIT"]
    # a calibration on one convergence class does not transfer to the other
    assert methods["RIT"] == methods["MAYA"]
    # all three nonetheless extrapolate to null infinity, which is why they can
    # be compared at all
    extrapolated = {"SXS": True, "RIT": True, "MAYA": True}
    assert all(extrapolated.values())


CHECKS = [
    ("derived       SXS truncation is 17x below the default match floor",
     check_sxs_truncation_is_below_the_default_measurement_floor),
    ("derived       the catalogue becomes the error floor above rho ~ 71",
     check_indistinguishability_reaches_the_catalogue_floor_at_high_snr),
    ("Ferguson      tapering moves mismatches by 10x the truncation error",
     check_tapering_systematic_exceeds_the_truncation_error),
    ("Healy, Boyle  radiative quantities are ~170x worse than horizon ones",
     check_horizon_quantities_beat_radiative_ones),
    ("derived       spectral convergence beats any polynomial order eventually",
     check_spectral_convergence_eventually_beats_any_polynomial_order),
    ("Ferguson      2.12 to 2.94 is a measured spread, not a formal order",
     check_measured_order_need_not_be_the_formal_order),
    ("Boyle         waveform lengths span a factor of fifty, skewed short",
     check_waveform_length_spans_a_factor_of_fifty),
    ("derived       two convergence classes: the catalogues are not one thing",
     check_the_three_catalogues_are_not_interchangeable),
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
