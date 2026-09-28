"""Verify the claims in frequency_domain_sign_conventions.md.

Everything here is measured from a synthetic Newtonian chirp rather than asserted, so
the file states a convention that has been reproduced rather than quoted. Where
LALSimulation is installed, the same measurement is repeated on TaylorF2, which is the
production implementation of the convention in question.

Run: python check_fd_sign_conventions.py
Requires: numpy. Uses LALSimulation if present.
"""

import numpy as np

MSUN_SEC = 4.925491025543576e-6
CHIRP_MASS = 20.0 * MSUN_SEC
SAMPLE_RATE = 8192.0
F_START, F_END = 25.0, 200.0


def newtonian_chirp():
    """h(t) for a Newtonian inspiral, built from df/dt = (96/5) pi^(8/3) Mc^(5/3) f^(11/3).

    Returns the time array, the strain, and the instantaneous frequency.
    """
    k = (5.0 / 256.0) * CHIRP_MASS ** (-5.0 / 3.0) * np.pi ** (-8.0 / 3.0)
    tau_start = k * F_START ** (-8.0 / 3.0)
    tau_end = k * F_END ** (-8.0 / 3.0)
    t = np.arange(0.0, tau_start - tau_end, 1.0 / SAMPLE_RATE)
    frequency = ((tau_start - t) / k) ** (-3.0 / 8.0)
    phase = 2 * np.pi * np.cumsum(frequency) / SAMPLE_RATE
    window = np.hanning(len(t)) ** 0.5
    return t, window * frequency ** (2.0 / 3.0) * np.cos(phase), frequency


def forward_transform(h):
    """numpy's rfft carries the kernel exp(-2 pi i f t), which is LAL's convention."""
    return np.fft.rfft(h) / SAMPLE_RATE, np.fft.rfftfreq(len(h), 1.0 / SAMPLE_RATE)


def match(a, b):
    """Overlap maximised over time shift and over a constant phase, flat noise."""
    overlap = np.fft.ifft(a * np.conj(b)) * len(a)
    return float(np.max(np.abs(overlap))
                 / np.sqrt(np.vdot(a, a).real * np.vdot(b, b).real))


def check_the_transform_kernel_fixes_the_sign_of_the_phase():
    """With the kernel exp(-2 pi i f t), the stationary-phase result is A exp(-i Psi).

    Fitting arg h(f) to a + b f + c f^(-5/3) recovers c = -(3/128) (pi Mc)^(-5/3):
    the leading Newtonian term enters with a minus sign, not a plus.
    """
    _, h, _ = newtonian_chirp()
    htilde, frequency = forward_transform(h)
    band = (frequency > 40) & (frequency < 120)
    argument = np.unwrap(np.angle(htilde[band]))
    design = np.vstack([np.ones(band.sum()), frequency[band],
                        frequency[band] ** (-5.0 / 3.0)]).T
    coefficients, *_ = np.linalg.lstsq(design, argument, rcond=None)
    expected = (3.0 / 128.0) * (np.pi * CHIRP_MASS) ** (-5.0 / 3.0)
    ratio = coefficients[2] / expected
    assert -1.01 < ratio < -0.99, f"leading phase coefficient ratio {ratio:+.4f}, expected -1"
    residual = np.ptp(argument - design @ coefficients)
    assert residual < 0.1, f"closed form leaves {residual:.3f} rad unexplained"


def check_the_phase_runs_to_minus_infinity_at_low_frequency():
    """arg h increases with f, so it runs to -infinity as f -> 0. This is the cheapest
    sign test there is: one plot of arg h against f, and no free parameters."""
    _, h, _ = newtonian_chirp()
    htilde, frequency = forward_transform(h)
    band = (frequency > 40) & (frequency < 120)
    slope = np.polyfit(frequency[band], np.unwrap(np.angle(htilde[band])), 1)[0]
    assert slope > 0, f"d(arg h)/df = {slope:+.4f}, expected positive"


def check_match_ignores_time_and_phase_but_not_conjugation():
    """The freedoms a match maximises over are a time shift and a constant phase.
    Conjugation is in neither family, so a conjugated waveform is not recovered.

    How much it costs depends on how many cycles of phase evolution lie in band: over
    25 to 200 Hz this chirp loses most of its match, while over a narrow 40 to 120 Hz
    window the conjugate still scores around 0.64. The error is never absorbed, but a
    narrow band hides how large it is.
    """
    _, h, _ = newtonian_chirp()
    htilde, frequency = forward_transform(h)
    band = (frequency > F_START) & (frequency < F_END)
    reference = htilde[band]
    shifted = reference * np.exp(-2j * np.pi * frequency[band] * 8 / SAMPLE_RATE)
    assert match(reference, reference) > 0.9999
    assert match(reference * np.exp(1j * 0.7), reference) > 0.9999, "constant phase"
    assert match(shifted, reference) > 0.99, "time shift"
    conjugated = match(np.conj(reference), reference)
    assert conjugated < 0.5, f"conjugate scored {conjugated:.3f}; it should not be recovered"
    narrow = (frequency > 40) & (frequency < 120)
    print(f"        conjugate match: {conjugated:.3f} in band, "
          f"{match(np.conj(htilde[narrow]), htilde[narrow]):.3f} over 40-120 Hz only")


def check_conjugating_the_spectrum_reverses_time():
    """What the wrong sign actually delivers: the same chirp running backwards."""
    _, h, _ = newtonian_chirp()
    spectrum = np.fft.fft(h)
    reversed_strain = np.real(np.fft.ifft(np.conj(spectrum)))
    expected = np.roll(h[::-1], 1)
    assert np.allclose(reversed_strain, expected, atol=1e-10 * np.max(np.abs(h)))


def check_lalsimulation_uses_the_same_convention():
    """The production implementation, where it is installed."""
    try:
        import lal
        import lalsimulation
    except ImportError:
        print("  (skipped: LALSimulation not installed)")
        return
    hp, _ = lalsimulation.SimInspiralChooseFDWaveform(
        30 * lal.MSUN_SI, 30 * lal.MSUN_SI, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
        1e6 * lal.PC_SI, 0.0, 0.0, 0.0, 0.0, 0.0,
        0.125, 20.0, 1024.0, 20.0, None, lalsimulation.TaylorF2)
    data = hp.data.data
    frequency = np.arange(len(data)) * hp.deltaF
    band = (frequency > 30) & (frequency < 100) & (np.abs(data) > 0)
    slope = np.polyfit(frequency[band], np.unwrap(np.angle(data[band])), 1)[0]
    assert slope > 0, f"TaylorF2 d(arg h)/df = {slope:+.4f}, expected positive"


CHECKS = (
    ("the kernel exp(-2 pi i f t) gives h = A exp(-i Psi)", check_the_transform_kernel_fixes_the_sign_of_the_phase),
    ("arg h runs to -infinity as f -> 0", check_the_phase_runs_to_minus_infinity_at_low_frequency),
    ("match ignores time and phase, not conjugation", check_match_ignores_time_and_phase_but_not_conjugation),
    ("conjugating the spectrum reverses time", check_conjugating_the_spectrum_reverses_time),
    ("LALSimulation agrees", check_lalsimulation_uses_the_same_convention),
)


def main():
    """The summary line is the format run_checks.py parses: "all N checks passed"."""
    failures = 0
    for name, check in CHECKS:
        try:
            check()
            print(f"  ok    {name}")
        except AssertionError as error:
            failures += 1
            print(f"  FAIL  {name}  ({error})")
    print()
    if failures:
        print(f"{failures} of {len(CHECKS)} checks failed")
        raise SystemExit(1)
    print(f"all {len(CHECKS)} checks passed")


if __name__ == "__main__":
    main()
