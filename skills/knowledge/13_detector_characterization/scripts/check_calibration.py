"""Verify calibration_uncertainty_and_what_it_biases.md.

References:
  CALV   Virgo Collaboration (2022), Class. Quantum Grav. 39, 045006, arXiv:2107.03294v3
  CAL15  LIGO Scientific Collaboration (2017), Phys. Rev. D 95, 062003, arXiv:1602.03845v2

Run: python check_calibration.py
Requires: numpy
"""

import numpy as np

LIGO_AMPLITUDE, LIGO_PHASE_DEG = 0.10, 10.0
VIRGO_AMPLITUDE, VIRGO_PHASE_RAD, VIRGO_TIMING = 0.05, 0.035, 10e-6

SPEED_OF_LIGHT = 299792458.0
LIGO_BASELINE_M = 3002e3


def check_the_two_phase_figures_are_in_different_units():
    """35 mrad is 2 degrees, not 35 degrees.  Comparing the raw numbers inverts the
    conclusion about which instrument is better calibrated in phase."""
    virgo_deg = np.degrees(VIRGO_PHASE_RAD)
    assert abs(virgo_deg - 2.005) < 0.01, virgo_deg
    ligo_mrad = np.radians(LIGO_PHASE_DEG) * 1000
    assert abs(ligo_mrad - 174.5) < 0.5, ligo_mrad
    # Virgo O3 is the tighter of the two, by about five
    assert virgo_deg < LIGO_PHASE_DEG
    assert 4.0 < LIGO_PHASE_DEG / virgo_deg < 6.0


def check_amplitude_is_distance_one_to_one_and_cubes_into_volume():
    """h ~ 1/d, so a fractional amplitude error is a fractional distance error."""
    for amplitude, volume in ((0.05, 0.1576), (0.10, 0.3310)):
        assert abs(((1 + amplitude) ** 3 - 1) - volume) < 1e-3, amplitude
    # the volume error is about three times the amplitude error while it is small
    assert abs(((1.05 ** 3 - 1) / 0.05) - 3.15) < 0.02


def check_calibration_overtakes_statistics_at_a_computable_snr():
    """delta_d/d ~ 1/SNR, so calibration dominates above SNR = 1/amplitude."""
    for amplitude, snr in ((VIRGO_AMPLITUDE, 20.0), (LIGO_AMPLITUDE, 10.0)):
        assert abs(1.0 / amplitude - snr) < 1e-9
    # below the crossover statistics dominate, above it calibration does
    for snr in (5.0, 50.0):
        statistical = 1.0 / snr
        dominant = "calibration" if VIRGO_AMPLITUDE > statistical else "statistics"
        assert dominant == ("calibration" if snr > 20.0 else "statistics")


def check_timing_lands_on_arcminutes_not_degrees():
    """A 10 microsecond timing error against a 10 millisecond baseline."""
    travel = LIGO_BASELINE_M / SPEED_OF_LIGHT
    assert abs(travel - 0.01001) < 1e-4, travel
    fraction = VIRGO_TIMING / travel
    assert abs(fraction - 1.0e-3) < 2e-5, fraction
    degrees = np.degrees(fraction)
    assert abs(degrees - 0.0572) < 1e-3, degrees
    arcmin = degrees * 60
    assert abs(arcmin - 3.4) < 0.1, arcmin
    # far below any achieved sky area, so timing is not what limits localisation
    assert degrees ** 2 < 1.0


CHECKS = [
    ("CALV/CAL15  35 mrad is 2 degrees: the units differ and reverse the ranking",
     check_the_two_phase_figures_are_in_different_units),
    ("derived     amplitude is distance one to one, and cubes into volume",
     check_amplitude_is_distance_one_to_one_and_cubes_into_volume),
    ("derived     calibration overtakes statistics at SNR = 1/amplitude",
     check_calibration_overtakes_statistics_at_a_computable_snr),
    ("derived     10 us of timing is 3.4 arcmin, not a localisation limit",
     check_timing_lands_on_arcminutes_not_degrees),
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
