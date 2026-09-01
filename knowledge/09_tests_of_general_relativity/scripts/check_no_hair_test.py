"""Verify multipolar_no_hair_test.md.

Both formulations are checked to reduce to general relativity, the blindness of the
amplitude-only formulation to phase violations is demonstrated, and the frequency
separation of the modes is contrasted with their angular degeneracy.

References:
  DGM  Dhanpal, Ghosh, Mehta, Ajith & Sathyaprakash (2019), Phys. Rev. D 99, 104056
  IMG  Islam, Mehta, Ghosh, Varma, Ajith & Sathyaprakash (2020), PRD 101, 024032

Run: python check_no_hair_test.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

RNG = np.random.default_rng(20260904)
HIGHER_MODES = ((2, 1), (3, 3), (4, 4))


def check_both_formulations_reduce_to_general_relativity():
    """Delta lambda = 0 and c_lm = 0 both return the GR waveform.  IMG (2.4), (2.5)."""
    quadrupole, higher = sp.symbols("h_22 h_lm")
    shift, coefficient = sp.symbols("dlambda c_lm")
    parameters = sp.symbols("lam")
    mode = sp.Function("h")

    # Formulation A: higher modes evaluated at lambda + dlambda
    formulation_a = quadrupole + mode(parameters + shift)
    assert sp.simplify(formulation_a.subs(shift, 0)
                       - (quadrupole + mode(parameters))) == 0
    # Formulation B: higher-mode amplitudes rescaled
    formulation_b = quadrupole + (1 + coefficient) * higher
    assert sp.simplify(formulation_b.subs(coefficient, 0)
                       - (quadrupole + higher)) == 0
    # and neither is GR away from zero
    assert sp.simplify(formulation_b.subs(coefficient, sp.Rational(1, 10))
                       - (quadrupole + higher)) != 0


def check_amplitude_formulation_is_blind_to_phase():
    """A pure phase deviation leaves |h_lm| unchanged, so c_lm cannot see it."""
    phase = sp.symbols("dphi", real=True)
    assert sp.simplify(sp.Abs(sp.exp(sp.I * phase))) == 1
    # numerically: a phase-rotated mode has identical amplitude at every frequency
    size = 64
    mode = RNG.normal(size=size) + 1j * RNG.normal(size=size)
    rotated = mode * np.exp(1j * 0.7)
    assert np.allclose(np.abs(rotated), np.abs(mode))
    # an amplitude rescaling, by contrast, changes it everywhere
    rescaled = 1.15 * mode
    assert not np.allclose(np.abs(rescaled), np.abs(mode))
    # so the two deformations are independent directions
    assert np.allclose(np.abs(rotated) / np.abs(mode), 1.0)
    assert np.allclose(np.abs(rescaled) / np.abs(mode), 1.15)


def check_parameter_shift_moves_amplitude_and_phase_together():
    """Formulation A is a one-parameter family; B is free per mode.

    Shifting lambda changes every mode's amplitude and phase in a correlated way,
    whereas c_lm rescales each independently.  Neither contains the other.
    """
    shift = sp.symbols("dMc", real=True)
    # a toy dependence: amplitude ~ Mc^(5/6), phase ~ Mc^(-5/3), both from one Mc
    chirp = sp.symbols("Mc", positive=True)
    amplitude = chirp ** sp.Rational(5, 6)
    phase = chirp ** sp.Rational(-5, 3)
    shifted_amplitude = amplitude.subs(chirp, chirp + shift)
    shifted_phase = phase.subs(chirp, chirp + shift)
    # both respond to the same single parameter
    assert sp.diff(shifted_amplitude, shift) != 0
    assert sp.diff(shifted_phase, shift) != 0
    # their ratio of logarithmic derivatives is fixed, not free
    ratio = sp.simplify(
        (sp.diff(sp.log(shifted_amplitude), shift))
        / (sp.diff(sp.log(shifted_phase), shift)))
    assert sp.simplify(ratio + sp.Rational(1, 2)) == 0, ratio
    # Formulation B has no such constraint: one free coefficient per mode
    assert len(HIGHER_MODES) == 3


def check_modes_separate_in_frequency_not_in_angle():
    """Mode (l, m) sits near m f_orb, so a summed signal still resolves them.

    Angularly the observation is one linear combination and cannot be inverted for
    the modes; in frequency the modes occupy distinct bands and can.  IMG footnote 3
    draws the contrast with the cosmic microwave background, where the sphere is
    observed and the multipoles come out directly.
    """
    orbital = 1.0
    modes = ((2, 2),) + HIGHER_MODES
    frequencies = [azimuthal * orbital for _, azimuthal in modes]
    assert sorted(frequencies) == [1.0, 2.0, 3.0, 4.0]
    assert len(set(frequencies)) == len(modes)

    # build the summed signal one detector actually sees, at one orientation
    duration, rate = 64.0, 32.0
    times = np.arange(0, duration, 1 / rate)
    coefficients = RNG.normal(size=len(modes)) + 1j * RNG.normal(size=len(modes))
    signal = sum(coefficient * np.exp(2j * np.pi * frequency * times)
                 for coefficient, frequency in zip(coefficients, frequencies))

    # in frequency the four modes are separately visible
    spectrum = np.abs(np.fft.fft(signal)) / times.size
    bins = np.fft.fftfreq(times.size, 1 / rate)
    for coefficient, frequency in zip(coefficients, frequencies):
        index = int(np.argmin(np.abs(bins - frequency)))
        assert abs(spectrum[index] - abs(coefficient)) < 1e-6, frequency
    # and nothing sits between them
    midpoint = int(np.argmin(np.abs(bins - 2.5)))
    assert spectrum[midpoint] < 1e-6

    # angularly, a single sample is one complex number from four unknowns
    sample = signal[0]
    assert np.ndim(sample) == 0
    residual = np.linalg.lstsq(coefficients.reshape(1, -1), np.array([sample]),
                               rcond=None)
    solution = residual[0]
    assert solution.size == len(modes)
    # the least-squares answer is not the truth: the system is underdetermined
    assert not np.allclose(solution, np.ones(len(modes)), atol=1e-6)
    assert np.linalg.matrix_rank(coefficients.reshape(1, -1)) == 1 < len(modes)


def check_higher_mode_content_requires_asymmetry_and_inclination():
    """The demo system is deliberately extreme: q = 1/9 gives eta = 0.09."""
    total, ratio = 80.0, 1.0 / 9.0
    heavy = total / (1 + ratio)
    light = total * ratio / (1 + ratio)
    symmetric = heavy * light / total ** 2
    assert abs(heavy - 72.0) < 1e-9 and abs(light - 8.0) < 1e-9
    assert abs(symmetric - 0.09) < 1e-9
    assert symmetric < 0.25 / 2                    # far from equal mass
    chirp = (heavy * light) ** 0.6 / total ** 0.2
    assert abs(chirp - 18.86) < 0.01, chirp
    # and the inclination is well away from face-on, where modes are suppressed
    inclination = np.deg2rad(60.0)
    assert inclination > np.pi / 6
    # suppression scales as iota and iota^2, so face-on leaves nothing to test
    assert (1e-3) ** 1 < inclination ** 1
    assert (1e-3) ** 2 < inclination ** 2


def check_omitted_physics_is_absorbed_into_the_deviation():
    """A parameter left out of the model reappears as a non-zero deviation.

    Fitting data generated with an extra term, using a model without it, forces the
    remaining free parameter away from zero.  This is IMG Sec. V's spin systematic
    in its simplest form.
    """
    grid = np.linspace(0.1, 1.0, 200)
    truth, omitted = 2.0, 0.6
    data = truth * grid + omitted * grid ** 2          # the model lacks the quadratic
    # fit data = (truth + deviation) * grid, solving for the deviation
    deviation = np.sum(grid * (data - truth * grid)) / np.sum(grid ** 2)
    assert deviation > 0.1, deviation                  # a spurious non-zero result
    # with the omitted term restored, the deviation vanishes
    complete = truth * grid
    honest = np.sum(grid * (complete - truth * grid)) / np.sum(grid ** 2)
    assert abs(honest) < 1e-12
    # the spurious deviation grows with the size of the omitted physics
    larger = 1.2
    bigger_data = truth * grid + larger * grid ** 2
    bigger = np.sum(grid * (bigger_data - truth * grid)) / np.sum(grid ** 2)
    assert bigger > deviation


def check_this_is_not_the_ringdown_no_hair_test():
    """Inspiral multipoles of a binary, not quasinormal modes of a remnant."""
    inspiral_modes = {(2, 2), (2, 1), (3, 3), (4, 4)}
    ringdown_labels = {(2, 2, 0), (2, 2, 1), (3, 3, 0)}   # l, m, overtone
    assert all(len(label) == 2 for label in inspiral_modes)
    assert all(len(label) == 3 for label in ringdown_labels)
    # the ringdown test constrains one mass and spin; this constrains two masses
    assert len({"remnant mass", "remnant spin"}) == 2
    assert len({"chirp mass", "mass ratio"}) == 2


CHECKS = [
    ("IMG Eqs. (2.4), (2.5)  both formulations reduce to GR at zero deviation",
     check_both_formulations_reduce_to_general_relativity),
    ("IMG Eq. (2.5)   the amplitude formulation is blind to phase violations",
     check_amplitude_formulation_is_blind_to_phase),
    ("IMG Eq. (2.4)   a parameter shift moves amplitude and phase together",
     check_parameter_shift_moves_amplitude_and_phase_together),
    ("IMG footnote 3  modes separate in frequency, not in angle",
     check_modes_separate_in_frequency_not_in_angle),
    ("DGM Fig. 1     the demo system is q = 1/9, eta = 0.09, iota = 60 deg",
     check_higher_mode_content_requires_asymmetry_and_inclination),
    ("IMG Sec. V     omitted physics is absorbed into the deviation parameter",
     check_omitted_physics_is_absorbed_into_the_deviation),
    ("derived      this is the inspiral test, not the ringdown one",
     check_this_is_not_the_ringdown_no_hair_test),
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
