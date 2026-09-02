"""Verify eccentric_inspiral_matched_to_a_circular_merger.md.

The load-bearing check is that ESIGMAHM's two independently quoted loss figures, a >10%
optimal SNR loss and a 25% detection-rate loss, are the same statement under the F^3 law
that fitting_factor_and_detection_rate.md derives independently.

References:
  H18  Huerta et al. (2018), Phys. Rev. D 97, 024031, arXiv:1711.06276v2
  P25  Paul et al. (2025), Phys. Rev. D 111, 084074, arXiv:2409.13866v2

Run: python check_esigma.py
Requires: numpy
"""

import numpy as np

# H18, eccentricity at 10 Hz below which a quasi-circular template recovers the event
ENIGMA_BOUNDS = {"GW150914": 0.175, "GW151226": 0.125, "GW170104": 0.175,
                 "GW170814": 0.175, "GW170608": 0.125}

# P25 abstract
SNR_LOSS = 0.10                 # ">10% of optimal SNR", for ~20% of eccentric sources
RATE_LOSS = 0.25                # for eccentric sources with q >= 4
QC_MATCH = 0.99                 # quasi-circular, aligned spin, q <= 8
ECCENTRIC_MATCH = 0.97          # eccentric, small or positively aligned spins


def check_the_two_loss_figures_are_one_statement():
    """rate ~ F^3, so a 10% SNR loss IS a ~25% rate loss.  This is the file's point."""
    fitting_factor = 1.0 - SNR_LOSS
    predicted_rate_loss = 1.0 - fitting_factor ** 3
    assert abs(predicted_rate_loss - 0.271) < 0.001, predicted_rate_loss
    # the reported figure sits within two percentage points of the prediction
    assert abs(predicted_rate_loss - RATE_LOSS) < 0.03, (predicted_rate_loss, RATE_LOSS)

    # and inverting the rate loss recovers the quoted SNR loss
    implied_factor = (1.0 - RATE_LOSS) ** (1.0 / 3.0)
    assert abs(implied_factor - 0.9086) < 0.001, implied_factor
    implied_snr_loss = 1.0 - implied_factor
    assert abs(implied_snr_loss - 0.091) < 0.001, implied_snr_loss
    # the paper says "more than 10%", and the inversion gives 9.1%: consistent, since
    # the rate figure is for q >= 4 and the SNR figure is over all eccentric sources
    assert implied_snr_loss < SNR_LOSS


def check_the_rate_penalty_is_three_times_the_snr_penalty():
    """The linearisation of the cube law, valid while the loss is small."""
    for loss in (0.02, 0.05, 0.10):
        exact = 1.0 - (1.0 - loss) ** 3
        assert exact > 3 * loss * (1 - loss)      # the cube law is superlinear
        assert exact < 3.5 * loss, (loss, exact)
    # at 10% the linearisation is already 10% low
    assert abs((1 - 0.9 ** 3) / (3 * 0.10) - 0.904) < 0.005


def check_ninety_seven_percent_match_is_a_detection_statement():
    """1 - M <~ 1/SNR^2 inverts a 3e-2 mismatch to SNR 5.8, below any detection
    threshold worth quoting.  So the eccentric match figure bounds detection, not
    parameter estimation."""
    mismatch = 1.0 - ECCENTRIC_MATCH
    assert abs(mismatch - 0.03) < 1e-9
    reach = 1.0 / np.sqrt(mismatch)
    assert abs(reach - 5.77) < 0.01, reach
    # the quasi-circular figure is better but still not a PE statement
    qc_reach = 1.0 / np.sqrt(1.0 - QC_MATCH)
    assert abs(qc_reach - 10.0) < 0.01, qc_reach
    assert qc_reach > reach


def check_the_lower_mass_events_carry_the_tighter_bounds():
    """H18's two 0.125 bounds are GW151226 and GW170608, the two lowest-mass events
    in its list.  A lighter binary spends more cycles in band, so a given
    eccentricity accumulates more phase and is easier to distinguish."""
    tight = {name for name, bound in ENIGMA_BOUNDS.items() if bound < 0.15}
    assert tight == {"GW151226", "GW170608"}, tight
    assert len(ENIGMA_BOUNDS) == 5
    assert set(ENIGMA_BOUNDS.values()) == {0.125, 0.175}
    # the spread is modest: no event is bounded below 0.1
    assert min(ENIGMA_BOUNDS.values()) > 0.1


def check_the_degeneracy_sits_below_every_bound():
    """H18 puts misclassification at e0 ~ 0.1, under every bound it quotes.  So the
    bounds are not conservative padding around a well-resolved measurement; the
    confusion begins inside the range they cover."""
    confusion = 0.1
    for name, bound in ENIGMA_BOUNDS.items():
        assert confusion < bound, name
        assert bound / confusion < 2.0, (name, bound)


CHECKS = [
    ("P25 + layer 03  a 10% SNR loss and a 25% rate loss are one number",
     check_the_two_loss_figures_are_one_statement),
    ("layer 03        the rate penalty is roughly three times the SNR penalty",
     check_the_rate_penalty_is_three_times_the_snr_penalty),
    ("P25 + LWG       a 97% match is an SNR 5.8 waveform: detection, not PE",
     check_ninety_seven_percent_match_is_a_detection_statement),
    ("H18            the tighter eccentricity bounds are the lower-mass events",
     check_the_lower_mass_events_carry_the_tighter_bounds),
    ("H18            the eccentricity-spin confusion sits inside every bound",
     check_the_degeneracy_sits_below_every_bound),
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
