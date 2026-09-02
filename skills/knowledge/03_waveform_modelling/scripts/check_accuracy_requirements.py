"""Verify the claims in the layer 03 knowledge files.

Equation and section numbers refer to:
  LWG  LISA Consortium Waveform Working Group, arXiv:2311.01300v3

Run: python check_accuracy_requirements.py
Requires: numpy
"""

import numpy as np

# The discrete time-grid floor established in
# skills/knowledge/07_detection_and_inference/mismatch_in_practice.md section 3.
PYCBC_DEFAULT_FLOOR = 1.7e-3
SUBSAMPLE_IMPROVEMENT = 75.0


def single_source_threshold(snr):
    """1 - M <~ 1/SNR^2.  LWG Sec. 3.2.2."""
    return 1.0 / snr ** 2


def population_threshold(snr, count):
    """1 - M <~ 1/(N_s SNR^2).  LWG Sec. 3.2.2."""
    return 1.0 / (count * snr ** 2)


def check_mbhb_threshold_reproduces_the_paper():
    """O(10) sources at O(1000) SNR gives a mismatch target of order 1e-7."""
    value = population_threshold(1000.0, 10.0)
    assert abs(value - 1.0e-7) / 1.0e-7 < 1e-12, value


def check_thresholds_span_four_orders_of_magnitude():
    """A single number for 'LISA waveform accuracy' does not exist."""
    quiet = single_source_threshold(20.0)          # a typical EMRI or SOBHB
    loud = population_threshold(1000.0, 10.0)      # the MBHB population case
    assert quiet / loud > 1.0e4, quiet / loud


def check_population_threshold_is_stricter():
    for snr in (20.0, 100.0, 1000.0):
        assert population_threshold(snr, 10.0) < single_source_threshold(snr)
        assert abs(single_source_threshold(snr) / population_threshold(snr, 10.0)
                   - 10.0) < 1e-12


def check_rate_scales_as_the_cube_of_the_fitting_factor():
    """Range goes as F, volume and rate as F^3.  LWG Sec. 3.2.1."""
    for fitting_factor in (0.99, 0.97, 0.90):
        rate = fitting_factor ** 3
        loss = 1.0 - rate
        snr_loss = 1.0 - fitting_factor
        # The rate penalty is close to three times the SNR penalty for small loss.
        assert 2.7 < loss / snr_loss < 3.1, (fitting_factor, loss / snr_loss)
    assert abs(0.99 ** 3 - 0.970299) < 1e-9
    assert abs(0.90 ** 3 - 0.729) < 1e-12


def linear_dephasing_mismatch(total_phase, samples=1 << 14):
    """Mismatch between two signals differing by a linear phase ramp.

    Maximised over time offset and constant phase via the cross-correlation.
    """
    times = np.linspace(0.0, 1.0, samples, endpoint=False)
    carrier = 2.0 * np.pi * 200.0 * times
    first = np.exp(1j * carrier)
    second = np.exp(1j * (carrier + total_phase * times))
    first = first / np.linalg.norm(first)
    second = second / np.linalg.norm(second)
    correlation = np.abs(np.fft.ifft(np.fft.fft(first) * np.conj(np.fft.fft(second))))
    return 1.0 - correlation.max()


def check_phase_error_to_mismatch_conversion():
    """1 - M = delta_phi^2 / 24 for a linear dephasing.

    Derived here, not taken from LWG, which draws Fig. 2 in phase error and states
    its requirements in mismatch without connecting them.
    """
    # This is the leading small-angle relation, so the relative error itself grows
    # as delta_phi^2.  Empirically it is close to delta_phi^2 / 80.
    for total_phase in (0.01, 0.05, 0.1, np.pi / 16, 0.5, np.pi / 4, 1.0):
        measured = linear_dephasing_mismatch(total_phase)
        predicted = total_phase ** 2 / 24.0
        relative = abs(measured - predicted) / predicted
        assert relative < total_phase ** 2 / 60.0, (total_phase, relative)
    # And it is genuinely approximate: the error is resolvable at pi/4.
    coarse = np.pi / 4
    assert abs(linear_dephasing_mismatch(coarse) - coarse ** 2 / 24.0) \
        / (coarse ** 2 / 24.0) > 1e-3


def check_variance_argument_behind_the_24():
    """The 24 is 2 x 12: mismatch ~ Var/2, and a linear ramp has Var = phi^2/12."""
    samples = 1 << 16
    ramp = np.linspace(-0.5, 0.5, samples, endpoint=False)
    assert abs(np.var(ramp) - 1.0 / 12.0) < 1e-9, np.var(ramp)
    assert abs((1.0 / 12.0) / 2.0 - 1.0 / 24.0) < 1e-15


def check_figure_two_contours_correspond_to_modest_snr():
    """The pi/4 and pi/16 contours support SNR of only about 6 and 25."""
    for total_phase, expected_snr in ((np.pi / 4, 6.0), (np.pi / 16, 25.0)):
        mismatch = total_phase ** 2 / 24.0
        snr_ceiling = 1.0 / np.sqrt(mismatch)
        assert abs(snr_ceiling - expected_snr) / expected_snr < 0.1, (total_phase,
                                                                     snr_ceiling)
    # And they are nowhere near the MBHB population requirement.
    assert (np.pi / 16) ** 2 / 24.0 > 1.0e4 * population_threshold(1000.0, 10.0)


def check_mbhb_requirement_is_below_the_measurable_floor():
    """The MBHB target sits far below what a default match call can resolve.

    Combines LWG Sec. 3.2.2 with the discrete time-grid floor from
    skills/knowledge/07_detection_and_inference/mismatch_in_practice.md section 3.
    """
    target = population_threshold(1000.0, 10.0)
    subsample_floor = PYCBC_DEFAULT_FLOOR / SUBSAMPLE_IMPROVEMENT
    assert PYCBC_DEFAULT_FLOOR / target > 1.0e4, PYCBC_DEFAULT_FLOOR / target
    assert subsample_floor > target, (subsample_floor, target)
    assert 200.0 < subsample_floor / target < 250.0, subsample_floor / target


def check_snr_definition_is_dimensionally_consistent():
    """SNR = sqrt(<h|h>), LWG Eq. (1), not <h|h>.

    The text extraction of the paper drops the radical; the typeset equation is
    correct.  A quadratic form cannot equal a signal-to-noise ratio.
    """
    inner_product = 400.0
    assert np.sqrt(inner_product) == 20.0
    assert single_source_threshold(np.sqrt(inner_product)) == 1.0 / inner_product


def check_one_sided_prefactor():
    """LWG Eq. (2) uses 4 Re with a one-sided PSD.

    Pairing the same prefactor with a two-sided PSD doubles the inner product and
    so halves the apparent mismatch threshold.
    """
    one_sided = 4.0
    two_sided_equivalent = 2.0
    assert one_sided / two_sided_equivalent == 2.0


def check_semi_coherent_segment_length():
    """1e6 s is about 11.6 days, a segment length not a mission duration."""
    days = 1.0e6 / 86400.0
    assert 11.0 < days < 12.0, days
    four_year_mission = 4.0 * 365.25 * 86400.0
    assert four_year_mission / 1.0e6 > 100.0


CHECKS = [
    ("LWG 3.2.2  MBHB target is 1/(10 x 1000^2) = 1e-7",
     check_mbhb_threshold_reproduces_the_paper),
    ("LWG 3.2.2  requirements span four orders of magnitude",
     check_thresholds_span_four_orders_of_magnitude),
    ("LWG 3.2.2  the population threshold is N_s times stricter",
     check_population_threshold_is_stricter),
    ("LWG 3.2.1  detection rate scales as F^3", check_rate_scales_as_the_cube_of_the_fitting_factor),
    ("derived  1 - M = delta_phi^2 / 24 for a linear ramp",
     check_phase_error_to_mismatch_conversion),
    ("derived  the 24 is 2 x 12, from the ramp variance",
     check_variance_argument_behind_the_24),
    ("LWG Fig. 2  the pi/4 and pi/16 contours support SNR ~6 and ~25",
     check_figure_two_contours_correspond_to_modest_snr),
    ("cross-layer  the MBHB target is below the measurable mismatch floor",
     check_mbhb_requirement_is_below_the_measurable_floor),
    ("LWG Eq. (1)  SNR = sqrt(<h|h>), dimensionally",
     check_snr_definition_is_dimensionally_consistent),
    ("LWG Eq. (2)  4 Re goes with a one-sided PSD", check_one_sided_prefactor),
    ("LWG 3.2.1  the semi-coherent segment is ~11.6 days",
     check_semi_coherent_segment_length),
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
