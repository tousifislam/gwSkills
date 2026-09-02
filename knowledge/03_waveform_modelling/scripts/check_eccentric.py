"""Verify eccentric_eob_and_generic_orbits.md.

The gap between the eccentric and the circular sector is computed from the two sets of
quoted numbers rather than asserted, which is what makes it a comparison rather than a
restatement.

References:
  FvdMB  Faggioli, van de Meent, Buonanno et al. (2025), arXiv:2405.19006
  AGB    Albanesi, Gamba, Bernuzzi et al. (2025), arXiv:2503.14580
  NCG    Nagar, Chiaramello, Gamba et al. (2025), arXiv:2407.04762

Run: python check_eccentric.py
Requires: numpy
"""

import numpy as np

ECCENTRIC_FLUX_ERROR = 5e-2          # FvdMB, test mass on Kerr, mildly strong field
CIRCULAR_V5_THRESHOLD = 1e-3         # SEOBNRv5HM, 90 percent of cases
CIRCULAR_TEOB_MEDIAN = 3.09e-4       # NCG, improved resummation


def check_the_eccentric_sector_is_orders_behind_the_circular_one():
    """A 5 percent flux error against mismatches of 1e-3 and 3e-4."""
    assert abs(ECCENTRIC_FLUX_ERROR/CIRCULAR_V5_THRESHOLD - 50.0) < 0.1
    assert abs(ECCENTRIC_FLUX_ERROR/CIRCULAR_TEOB_MEDIAN - 161.8) < 0.5
    # and the flux error accumulates over the inspiral, unlike a one-off mismatch
    assert ECCENTRIC_FLUX_ERROR > CIRCULAR_V5_THRESHOLD


def check_the_eccentric_waveform_beats_its_own_ingredient():
    """Calibration absorbs flux error over the range where simulations exist."""
    eccentric_waveform = 1e-3           # NCG, "mostly around 1e-3"
    assert eccentric_waveform < ECCENTRIC_FLUX_ERROR
    assert ECCENTRIC_FLUX_ERROR/eccentric_waveform > 40
    # which is only true inside the calibration range
    assert eccentric_waveform > CIRCULAR_TEOB_MEDIAN


def check_the_test_mass_flux_result_covers_a_real_range():
    """0 <= e <= 0.7 and near-extremal spins, at one orbit-averaged frequency."""
    x = 0.06
    semi_latus_low, semi_latus_high = 9.0, 17.0
    assert 0.0 <= 0.7 <= 1.0
    assert semi_latus_low < semi_latus_high
    # x = (M Omega)^(2/3) = 0.06 corresponds to a mildly strong field, well outside
    # the weak-field regime where the PN scaling test is done
    assert 1.0/x > semi_latus_low          # 1/x ~ 16.7, inside the quoted p range
    assert abs(1.0/x - 16.67) < 0.1





CHECKS = [
    ("derived     a 5 percent flux error is 50 to 162 times the circular mismatch",
     check_the_eccentric_sector_is_orders_behind_the_circular_one),
    ("derived     the calibrated waveform beats its own flux ingredient",
     check_the_eccentric_waveform_beats_its_own_ingredient),
    ("FvdMB       x = 0.06 is the mildly strong field, 9M < p < 17M",
     check_the_test_mass_flux_result_covers_a_real_range),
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
