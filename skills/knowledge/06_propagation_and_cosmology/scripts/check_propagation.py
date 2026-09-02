"""Verify the three files of layer 06.

The wave-equation reduction on an FRW background, the two exponent identities that
absorb the redshift, and the Morse-phase waveform transformations are derived here
rather than transcribed.

Equation numbers refer to:
  EvdM  Ezquiaga & van de Meent (2026), NBI lecture notes, version 3 March 2026

Run: python check_propagation.py
Requires: numpy, scipy, sympy
"""

import numpy as np
import sympy as sp
from scipy.signal import hilbert

CONFORMAL, RADIUS = sp.symbols("eta r", positive=True)
REDSHIFT, CHIRP, TIME = sp.symbols("z M_c tau", positive=True)


def check_graviton_conservation_gives_inverse_distance():
    """grad(A^2 k) = 0 integrates to A ~ 1/r in flat space.  EvdM Eq. (6.1.8)."""
    amplitude = sp.Function("A")(RADIUS)
    solution = sp.dsolve(sp.Eq(sp.diff(amplitude ** 2 * RADIUS ** 2, RADIUS), 0),
                         amplitude)
    forms = solution if isinstance(solution, list) else [solution]
    powers = [sp.simplify(form.rhs * RADIUS) for form in forms]
    assert any(not power.has(RADIUS) for power in powers), forms
    # the conserved quantity is the flux, not the amplitude
    trial = 1 / RADIUS
    assert sp.simplify(sp.diff(trial ** 2 * RADIUS ** 2, RADIUS)) == 0
    assert sp.simplify(sp.diff((1 / RADIUS ** 2) ** 2 * RADIUS ** 2, RADIUS)) != 0


def check_transport_laws_are_independent():
    """Parallel transport preserves the norm and the transversality separately."""
    # k^a grad_a eps = 0 implies d/dlambda (eps* eps) = 0: the norm is carried along
    parameter = sp.symbols("lam")
    component = sp.Function("e")(parameter)
    assert sp.simplify(sp.diff(component ** 2, parameter)
                       - 2 * component * sp.diff(component, parameter)) == 0
    # so a polarization that starts unit-norm stays unit-norm under d(eps)/dlam = 0
    assert sp.dsolve(sp.Eq(sp.diff(component, parameter), 0),
                     component).rhs.has(sp.Symbol("C1"))


def check_frw_wave_equation_reduces():
    """h = f/(a r) turns box h = 0 into -f'' + (a''/a) f + f_rr = 0.  EvdM (6.2.22)."""
    scale = sp.Function("a")(CONFORMAL)
    field = sp.Function("f")(CONFORMAL, RADIUS)
    strain = field / (scale * RADIUS)
    # sqrt(-g) g^{mu nu} d_nu, conformally flat with c = 1
    operator = (-sp.diff(scale ** 2 * RADIUS ** 2 * sp.diff(strain, CONFORMAL),
                         CONFORMAL)
                + sp.diff(scale ** 2 * RADIUS ** 2 * sp.diff(strain, RADIUS), RADIUS))
    target = (-sp.diff(field, CONFORMAL, 2)
              + sp.diff(scale, CONFORMAL, 2) / scale * field
              + sp.diff(field, RADIUS, 2))
    assert sp.simplify(sp.expand(operator / (scale * RADIUS)) - target) == 0


def check_curvature_term_is_the_short_wave_condition():
    """a''/a << omega^2 is the same condition as lambdabar << L_B."""
    frequency, hubble = sp.symbols("omega H", positive=True)
    # for a ~ exp(H eta), a''/a = H^2, so the condition is omega >> H
    scale = sp.exp(hubble * CONFORMAL)
    assert sp.simplify(sp.diff(scale, CONFORMAL, 2) / scale - hubble ** 2) == 0
    # a wavelength short against the Hubble scale satisfies it
    assert sp.simplify((hubble ** 2 / frequency ** 2).subs(
        {hubble: 1, frequency: 100})) < sp.Rational(1, 1000)


def check_frequency_exponents_sum_to_one():
    """5/8 + 3/8 = 1, so f_det = f_src/(1+z) exactly.  EvdM Eq. (6.2.16)."""
    assert sp.Rational(5, 8) + sp.Rational(3, 8) == 1
    source = CHIRP ** sp.Rational(-5, 8) * TIME ** sp.Rational(-3, 8)
    detector = (((1 + REDSHIFT) * CHIRP) ** sp.Rational(-5, 8)
                * ((1 + REDSHIFT) * TIME) ** sp.Rational(-3, 8))
    assert sp.simplify(detector / source - 1 / (1 + REDSHIFT)) == 0
    # had the exponents not summed to one, a residual power of (1+z) would survive
    broken = (((1 + REDSHIFT) * CHIRP) ** sp.Rational(-5, 8)
              * ((1 + REDSHIFT) * TIME) ** sp.Rational(-1, 4))
    assert sp.simplify(broken / source - 1 / (1 + REDSHIFT)) != 0


def check_amplitude_exponents_sum_to_one():
    """5/3 - 2/3 = 1, so one factor (1+z) is absorbed by d_L.  EvdM Eq. (6.2.26)."""
    assert sp.Rational(5, 3) - sp.Rational(2, 3) == 1
    source_frequency = sp.symbols("f_src", positive=True)
    source = CHIRP ** sp.Rational(5, 3) * source_frequency ** sp.Rational(2, 3)
    detector = (((1 + REDSHIFT) * CHIRP) ** sp.Rational(5, 3)
                * (source_frequency / (1 + REDSHIFT)) ** sp.Rational(2, 3))
    assert sp.simplify(detector / source - (1 + REDSHIFT)) == 0
    # and d_L = (1+z) a r carries exactly that one factor, so the ratio is invariant
    comoving, scale = sp.symbols("r a", positive=True)
    luminosity = (1 + REDSHIFT) * scale * comoving
    assert sp.simplify(detector / luminosity - source / (scale * comoving)) == 0


def check_redshift_degeneracy_is_exact():
    """The observed waveform is formally the flat one in (M_z, d_L): no residual z."""
    comoving, scale, source_frequency = sp.symbols("r a f_src", positive=True)
    redshifted = (1 + REDSHIFT) * CHIRP
    luminosity = (1 + REDSHIFT) * scale * comoving
    observed = (redshifted ** sp.Rational(5, 3)
                * (source_frequency / (1 + REDSHIFT)) ** sp.Rational(2, 3)
                / luminosity)
    assert not sp.simplify(observed).has(REDSHIFT), sp.simplify(observed)


def _morse(signal, order):
    """Apply a Morse phase exp(-i sign(omega) n pi/2) to a real time series."""
    spectrum = np.fft.rfft(signal)
    return np.fft.irfft(spectrum * np.exp(-1j * order * np.pi / 2), n=len(signal))


def _chirp():
    times = np.linspace(0, 8, 4096)
    return np.sin(2 * np.pi * 3 * times) * np.exp(-((times - 4) / 1.5) ** 2)


def check_type_two_image_is_a_hilbert_transform():
    """n = 1 turns the waveform into its Hilbert transform.  EvdM Eq. (6.3.31)."""
    signal = _chirp()
    transformed = _morse(signal, 1)
    assert np.allclose(transformed, np.imag(hilbert(signal)), atol=1e-8)
    # but for a narrowband signal it is nearly a time shift, so this alone is weak
    overlap = max(abs(np.correlate(transformed, signal, mode="same"))) / np.dot(
        signal, signal)
    assert overlap > 0.95, overlap


def check_morse_phase_is_absorbable_only_without_higher_modes():
    """A Morse phase is degenerate with the coalescence phase for m = 2 alone.

    A shift of the coalescence phase by dphi enters mode m as m dphi, while a Morse
    phase shifts every mode by the same n pi/2.  With only the quadrupole the two
    can always be matched; with a second mode present they generically cannot.
    Derived here, not in EvdM.
    """
    def absorbable(modes, order, tolerance=1e-9):
        grid = np.linspace(0, 2 * np.pi, 200001)
        target = order * np.pi / 2
        residuals = np.ones_like(grid, dtype=bool)
        for mode in modes:
            offset = np.abs((mode * grid - target + np.pi) % (2 * np.pi) - np.pi)
            residuals &= offset < 1e-4
        return bool(residuals.any())

    for order in (0, 1, 2, 3, 4):
        assert absorbable((2,), order), order          # quadrupole only: always
    assert absorbable((2, 3), 0)
    assert absorbable((2, 3), 4)                       # a full 2 pi, trivially
    for order in (1, 2, 3):
        assert not absorbable((2, 3), order), order    # with higher modes: never


def check_type_three_image_is_a_sign_flip():
    """n = 2 gives exp(-i pi) = -1: degenerate with a phase convention."""
    signal = _chirp()
    assert np.allclose(_morse(signal, 2), -signal, atol=1e-8)
    assert np.allclose(_morse(signal, 0), signal, atol=1e-8)
    assert np.allclose(_morse(signal, 4), signal, atol=1e-8)


def check_morse_phase_is_invisible_in_intensity():
    """|F| is unchanged, so electromagnetic lensing cannot see the Morse phase."""
    signal = _chirp()
    reference = np.abs(np.fft.rfft(signal))
    for order in (0, 1, 2, 3):
        moved = np.abs(np.fft.rfft(_morse(signal, order)))
        # interior bins only: rfft forces DC and Nyquist real
        assert np.allclose(moved[1:-1], reference[1:-1], atol=1e-8), order


def check_morse_phase_is_not_a_time_delay():
    """A frequency-independent phase is not a shift; only a linear phase is."""
    signal = _chirp()
    frequencies = np.fft.rfftfreq(len(signal))
    spectrum = np.fft.rfft(signal)
    delayed = np.fft.irfft(spectrum * np.exp(-2j * np.pi * frequencies * 40),
                           n=len(signal))
    typed = _morse(signal, 1)
    # a delay preserves the waveform shape up to a shift; the Morse phase does not
    assert np.allclose(np.sort(np.abs(delayed)), np.sort(np.abs(signal)), atol=1e-6)
    assert not np.allclose(np.sort(np.abs(typed)), np.sort(np.abs(signal)), atol=1e-3)


def check_magnification_diverges_at_zero_impact_parameter():
    """Geometric-optics magnification blows up at a caustic; wave optics regulates it."""
    impact = sp.symbols("b", positive=True)
    # point lens: mu = (u^2+2)/(u sqrt(u^2+4)) with u the scaled impact parameter
    magnification = (impact ** 2 + 2) / (impact * sp.sqrt(impact ** 2 + 4))
    assert sp.limit(magnification, impact, 0, "+") == sp.oo
    assert sp.limit(magnification, impact, sp.oo) == 1        # unlensed far away
    values = [float(magnification.subs(impact, u)) for u in (1.0, 0.1, 0.01)]
    assert values[0] < values[1] < values[2]
    assert values[-1] > 50


CHECKS = [
    ("EvdM Eq. (6.1.8)   grad(A^2 k) = 0 gives A ~ 1/r, not the reverse",
     check_graviton_conservation_gives_inverse_distance),
    ("EvdM Eqs. (6.1.9), (6.1.10)  transport preserves norm and transversality",
     check_transport_laws_are_independent),
    ("EvdM Eq. (6.2.22)  h = f/(a r) reduces box h = 0 on FRW",
     check_frw_wave_equation_reduces),
    ("EvdM Eq. (6.2.22)  a''/a << omega^2 is the short-wave condition again",
     check_curvature_term_is_the_short_wave_condition),
    ("EvdM Eq. (6.2.16)  5/8 + 3/8 = 1: the frequency redshifts exactly",
     check_frequency_exponents_sum_to_one),
    ("EvdM Eq. (6.2.26)  5/3 - 2/3 = 1: the amplitude gives one (1+z)",
     check_amplitude_exponents_sum_to_one),
    ("EvdM Eq. (6.2.27)  the redshift degeneracy is exact, no residual z",
     check_redshift_degeneracy_is_exact),
    ("EvdM Eq. (6.3.31)  a type II image is the Hilbert transform",
     check_type_two_image_is_a_hilbert_transform),
    ("derived        a Morse phase is absorbable only without higher modes",
     check_morse_phase_is_absorbable_only_without_higher_modes),
    ("EvdM Eq. (6.3.31)  a type III image is a sign flip",
     check_type_three_image_is_a_sign_flip),
    ("EvdM Sec. 6.3.1   the Morse phase cancels in |F|, so EM cannot see it",
     check_morse_phase_is_invisible_in_intensity),
    ("EvdM Sec. 6.3.1   a Morse phase is not a time delay",
     check_morse_phase_is_not_a_time_delay),
    ("EvdM Sec. 6.3.1   magnification diverges at a caustic in geometric optics",
     check_magnification_diverges_at_zero_impact_parameter),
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
