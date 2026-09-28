"""Verify mismatch_in_practice.md/SKILL.md.

All checks need PyCBC, since the subject is how production filtering code actually
behaves, including where its numerical floors are.

Equation numbers refer to:
  CA  Creighton and Anderson, Gravitational-Wave Physics and Astronomy,
      Wiley-VCH (2011)

Run: python check_matched_filtering.py
Requires: numpy, pycbc
"""

import numpy as np

try:
    from pycbc.waveform import get_fd_waveform
    from pycbc.filter import match, overlap, overlap_cplx, sigma
    from pycbc.psd import aLIGOZeroDetHighPower
except ImportError:
    raise SystemExit("PyCBC not installed; skipping matched filtering checks.")


DELTA_F = 1.0 / 32
F_LOW = 20.0
F_FINAL = 1024.0
F_NYQUIST = 2048.0
FLEN = int(F_NYQUIST / DELTA_F) + 1
SAMPLE_COUNT = 2 * (FLEN - 1)
DELTA_T = 1.0 / (SAMPLE_COUNT * DELTA_F)

PSD = aLIGOZeroDetHighPower(FLEN, DELTA_F, F_LOW)


def waveform(mass1, mass2, spin1z=0.0, spin2z=0.0, distance=400.0, f_lower=F_LOW):
    h_plus, _ = get_fd_waveform(
        approximant="IMRPhenomD", mass1=mass1, mass2=mass2,
        spin1z=spin1z, spin2z=spin2z, distance=distance,
        delta_f=DELTA_F, f_lower=f_lower, f_final=F_FINAL,
    )
    h_plus.resize(FLEN)
    return h_plus


REFERENCE = waveform(30.0, 20.0)


def check_self_match_and_amplitude_invariance():
    """Sections 1 and 2: match(h,h) = 1, and match is blind to amplitude."""
    value, _ = match(REFERENCE, REFERENCE, psd=PSD, low_frequency_cutoff=F_LOW)
    assert abs(value - 1.0) < 1e-12
    scaled, _ = match(REFERENCE, 3.7 * REFERENCE, psd=PSD, low_frequency_cutoff=F_LOW)
    assert abs(scaled - 1.0) < 1e-12


def check_overlap_versus_match():
    """Section 1: overlap sees a constant phase, match maximizes it away."""
    phase = 0.9
    rotated = REFERENCE * np.exp(1j * phase)

    plain = overlap(REFERENCE, rotated, psd=PSD, low_frequency_cutoff=F_LOW)
    assert abs(plain - np.cos(phase)) < 1e-8

    maximized, _ = match(REFERENCE, rotated, psd=PSD, low_frequency_cutoff=F_LOW)
    assert abs(maximized - 1.0) < 1e-12

    complex_overlap = overlap_cplx(REFERENCE, rotated, psd=PSD,
                                   low_frequency_cutoff=F_LOW, normalized=True)
    assert abs(abs(complex_overlap) - 1.0) < 1e-8
    assert abs(np.angle(complex_overlap) - phase) < 1e-8


def check_sigma_scales_as_inverse_distance():
    """Section 2: sigma * distance is constant."""
    products = []
    for distance in [100.0, 400.0, 1600.0]:
        value = sigma(waveform(30.0, 20.0, distance=distance),
                      psd=PSD, low_frequency_cutoff=F_LOW)
        products.append(value * distance)
    assert (max(products) - min(products)) / np.mean(products) < 1e-6


def _time_shifted(template, shift_seconds):
    frequencies = template.sample_frequencies.numpy()
    return template * np.exp(-2j * np.pi * frequencies * shift_seconds)


def check_discrete_time_grid_floor():
    """Section 3: default match only aligns on the sample grid.

    An on-grid shift is recovered exactly.  A half-sample shift leaves a floor of
    order 1e-3, which sub-sample interpolation reduces by roughly two orders.
    """
    on_grid = _time_shifted(REFERENCE, 53 * DELTA_T)
    value, _ = match(REFERENCE, on_grid, psd=PSD, low_frequency_cutoff=F_LOW,
                     subsample_interpolation=False)
    assert 1.0 - value < 1e-9

    half_sample = _time_shifted(REFERENCE, 53.5 * DELTA_T)
    without, _ = match(REFERENCE, half_sample, psd=PSD, low_frequency_cutoff=F_LOW,
                       subsample_interpolation=False)
    with_interp, _ = match(REFERENCE, half_sample, psd=PSD, low_frequency_cutoff=F_LOW,
                           subsample_interpolation=True)

    # the floor is real and around 1e-3
    assert 5e-4 < (1.0 - without) < 5e-3
    # interpolation improves it by at least an order of magnitude
    assert (1.0 - with_interp) < (1.0 - without) / 10.0
    # and lands well below the 1e-3 level where accuracy claims are made
    assert (1.0 - with_interp) < 1e-4


def check_flow_dominates():
    """Section 4: mismatch falls steeply and monotonically with rising f_low."""
    other = waveform(30.5, 20.0)
    mismatches = {}
    for cutoff in [20.0, 30.0, 50.0, 80.0]:
        value, _ = match(REFERENCE, other, psd=PSD, low_frequency_cutoff=cutoff)
        mismatches[cutoff] = 1.0 - value

    cutoffs = sorted(mismatches)
    for lower, higher in zip(cutoffs, cutoffs[1:]):
        assert mismatches[lower] > mismatches[higher]
    # the spread across a routine range of choices is more than an order of magnitude
    assert mismatches[20.0] / mismatches[80.0] > 10.0


def check_fhigh_insensitive_above_merger():
    """Section 4: for a 50 Msun system, f_high above 400 Hz does not matter."""
    other = waveform(30.5, 20.0)
    values = []
    for cutoff in [400.0, 600.0, 1024.0, 2048.0]:
        value, _ = match(REFERENCE, other, psd=PSD,
                         low_frequency_cutoff=F_LOW, high_frequency_cutoff=cutoff)
        values.append(1.0 - value)
    assert max(values) - min(values) < 1e-5


def check_psd_cutoff_above_match_cutoff_gives_nan():
    """Section 5: a PSD that is zero in band produces nan, not a small number."""
    a = waveform(30.0, 20.0, f_lower=15.0)
    b = waveform(30.5, 20.0, f_lower=15.0)

    too_high = aLIGOZeroDetHighPower(FLEN, DELTA_F, 20.0)
    assert too_high[int(15.0 / DELTA_F)] == 0.0
    with np.errstate(divide="ignore", invalid="ignore"):
        bad, _ = match(a, b, psd=too_high, low_frequency_cutoff=15.0)
    assert np.isnan(bad)

    low_enough = aLIGOZeroDetHighPower(FLEN, DELTA_F, 10.0)
    assert low_enough[int(15.0 / DELTA_F)] > 0.0
    good, _ = match(a, b, psd=low_enough, low_frequency_cutoff=15.0)
    assert np.isfinite(good)
    assert 0.0 < 1.0 - good < 1.0


def check_rate_loss_identity():
    """Section 6: rate loss is 1 - match^3, and match is the recovered SNR fraction."""
    for delta_mass in [0.1, 0.5, 1.0, 2.0]:
        other = waveform(30.0 + delta_mass, 20.0)
        value, _ = match(REFERENCE, other, psd=PSD, low_frequency_cutoff=F_LOW)
        mismatch = 1.0 - value
        rate_loss = 1.0 - value ** 3
        assert abs(mismatch - (1.0 - value)) < 1e-15
        assert rate_loss > mismatch
        # for small mismatch the rate loss approaches three times the mismatch
        if mismatch < 0.01:
            assert abs(rate_loss / mismatch - 3.0) < 0.05

    # the conventional bank threshold
    assert abs((1.0 - 0.97 ** 3) - 0.0873) < 1e-3


def check_real_part_comparison_leaks_constant_phase():
    """Alignment section: match absorbs a constant rotation of the complex waveform
    exactly, but not of its real part, which retains a mismatch of order 1e-3."""
    from pycbc.types import TimeSeries
    from pycbc.waveform import get_td_waveform

    phases = np.linspace(0.0, 2.0 * np.pi, 12, endpoint=False)

    # Complex frequency-domain comparison: the rotation is absorbed completely.
    for phase in phases:
        value, _ = match(REFERENCE, REFERENCE * np.exp(1j * phase),
                         psd=PSD, low_frequency_cutoff=F_LOW)
        assert abs(value - 1.0) < 1e-10, (phase, value)

    # Real-part comparison: it is not.
    h_plus, h_cross = get_td_waveform(
        approximant="IMRPhenomTHM", mass1=30.0, mass2=20.0,
        delta_t=1.0 / 4096, f_lower=F_LOW, distance=400.0,
    )
    strain = np.array(h_plus.data) + 1j * np.array(h_cross.data)
    delta_t = h_plus.delta_t

    def real_part_mismatch(rotated, reference):
        first = TimeSeries(np.real(rotated), delta_t=delta_t)
        second = TimeSeries(np.real(reference), delta_t=delta_t)
        length = 1
        while length < max(len(first), len(second)):
            length *= 2
        first.resize(length)
        second.resize(length)
        fd_first = first.to_frequencyseries()
        fd_second = second.to_frequencyseries()
        psd = aLIGOZeroDetHighPower(len(fd_first), fd_first.delta_f, F_LOW)
        value, _ = match(fd_first, fd_second, psd=psd,
                         low_frequency_cutoff=F_LOW, high_frequency_cutoff=F_FINAL,
                         subsample_interpolation=True)
        return 1.0 - value

    residues = [real_part_mismatch(strain * np.exp(1j * phase), strain) for phase in phases]

    assert abs(residues[0]) < 1e-10, residues[0]
    assert 2e-4 < np.mean(residues) < 8e-4, np.mean(residues)
    assert 5e-4 < np.max(residues) < 2e-3, np.max(residues)
    assert abs(phases[int(np.argmax(residues))] - np.pi / 2.0) < 0.6


CHECKS = [
    ("section 1  match(h,h)=1 and amplitude invariance", check_self_match_and_amplitude_invariance),
    ("section 1  overlap = cos(phase), match maximizes it", check_overlap_versus_match),
    ("alignment  real-part comparison leaks constant phase at 1e-3", check_real_part_comparison_leaks_constant_phase),
    ("section 2  sigma scales as 1/distance", check_sigma_scales_as_inverse_distance),
    ("section 3  discrete time-grid floor, on/off grid", check_discrete_time_grid_floor),
    ("section 4  f_low dominates, monotonic, >10x spread", check_flow_dominates),
    ("section 4  f_high insensitive above merger", check_fhigh_insensitive_above_merger),
    ("section 5  PSD cutoff above match cutoff gives nan", check_psd_cutoff_above_match_cutoff_gives_nan),
    ("section 6  rate loss = 1 - match^3", check_rate_loss_identity),
]


def main():
    print(f"sample rate {1.0 / DELTA_T:.0f} Hz, dt = {DELTA_T:.3e} s\n")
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
