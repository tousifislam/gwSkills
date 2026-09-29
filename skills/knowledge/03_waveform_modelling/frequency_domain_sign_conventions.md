---
id: frequency-domain-sign-conventions
title: The Fourier kernel fixes the sign of the frequency-domain phase, and a match cannot undo the wrong choice
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: measured against LALSimulation TaylorF2 and a Newtonian chirp; conventions as in Sathyaprakash and Dhurandhar (1991), Cutler and Flanagan, arXiv:gr-qc/9402014, and Maggiore, *Gravitational Waves* Vol. 1, Sec. 7.3
source_equations: []
requires:
  - stationary-phase-and-the-time-domain-families
  - spherical-harmonic-modes
used_by: []
checks:
  - scripts/check_fd_sign_conventions.py
---

## Purpose

Two conventions decide whether a frequency-domain waveform is right or is its own
complex conjugate: the sign in the Fourier kernel, and the pairing `h+ - i hx` against
`h+ + i hx`, which [[spherical-harmonic-modes]] settles. The kernel sign is settled here.
A conjugated waveform is the same chirp running backwards, and a match cannot recover it,
because it maximises over a time shift and a constant phase and conjugation is in neither
family.

## The kernel, and what it fixes

The forward transform used by LAL, PyCBC and `numpy.fft` is

```
htilde(f) = INT h(t) exp(-2 pi i f t) dt
```

With that kernel, the stationary-phase approximation for an inspiral gives

```
htilde(f) = A(f) exp(-i Psi(f)),    Psi(f) = 2 pi f t_c - phi_c - pi/4
                                             + (3/128) (pi Mc f)^(-5/3) + ...
```

The phase enters with a minus sign, and `Psi` is the positive, falling-with-frequency
quantity printed in every TaylorF2 expression. Fitting `arg htilde(f)` from a numerically
transformed Newtonian chirp to `a + b f + c f^(-5/3)` returns
`c = -(3/128) (pi Mc)^(-5/3)` to within 0.05 percent, with 0.02 rad left unexplained
across the band.

The opposite kernel, `exp(+2 pi i f t)`, is also in use, notably in parts of the
post-Newtonian literature. It conjugates everything, and any expression carried across
from such a source must be conjugated with it.

## The one-line test

`arg htilde(f)` increases with frequency, so it runs to minus infinity as `f -> 0`. This
holds on a synthetic Newtonian chirp and on LALSimulation's TaylorF2, which returns a
positive slope `d(arg h)/df` over 30 to 100 Hz for a 30 + 30 solar mass binary.

The test needs one plot and no free parameters. The leading term,
`(3/128)(pi Mc f)^(-5/3)`, falls steeply with frequency, so `-Psi` rises steeply. An
implementation whose low-frequency phase runs to `+infinity` has the other convention.

## What the wrong choice delivers

Conjugating the spectrum reverses time: `ifft(conj(fft(h)))` returns `h(-t)` to machine
precision. A conjugated inspiral is a signal whose frequency falls from merger back to the
low-frequency cutoff.

A match does not repair it. Its freedoms are a time shift and a constant phase, and both
leave the match at 1 when applied to a correct waveform. On the same chirp over 25 to
200 Hz: self-match 1.000, constant phase 1.000, time shift 1.000, conjugate 0.303.

A narrow band understates the error. The same conjugate scores 0.642 over 40 to 120 Hz
alone, because less phase evolution lies in band. A convention check on a short frequency
interval, or on a single case, can make a fatal error look modest.

Checked in `scripts/check_fd_sign_conventions.py`:
`check_the_transform_kernel_fixes_the_sign_of_the_phase`,
`check_the_phase_runs_to_minus_infinity_at_low_frequency`,
`check_match_ignores_time_and_phase_but_not_conjugation`,
`check_conjugating_the_spectrum_reverses_time`,
`check_lalsimulation_uses_the_same_convention`.

## Inputs and output

Input: a time-domain strain or a stationary-phase expression, and the Fourier convention
of the source it came from. Output: the frequency-domain array, and a sign test that says
whether it matches the convention of the pipeline that will consume it.

## Assumptions and domain of validity

The stationary-phase form assumes the amplitude varies slowly against the phase, which
[[stationary-phase-and-the-time-domain-families]] bounds and which fails for heavy
binaries before the signal enters the band. The sign statement follows from the kernel
alone, and the `arg h` test applies to any chirping signal.

## Conventions

- `Mc` is the detector-frame chirp mass in seconds, `Mc = M eta^(3/5)`.
- `Psi` is the phase as printed in TaylorF2, positive and falling with frequency.
- `h+ - i hx` with weight `-2` harmonics, as in [[spherical-harmonic-modes]]. The
  opposite pairing conjugates every mode, an independent route to the same failure.

## Failure modes

1. **Taking a phase expression from a paper using `exp(+2 pi i f t)` and dropping it into
   a LAL-convention pipeline.** Every waveform is conjugated while amplitudes and plots look normal.
2. **Writing `exp(+i Psi)` for `exp(-i Psi)`.** The same outcome, from one character.
3. **Testing the convention with a match on a narrow band** and reading 0.6 rather than
   0.3 as a modelling error; it is a sign.
4. **Assuming the match's maximisations will absorb it.** They absorb a time shift and a
   constant phase only.
5. **Checking `|h(f)|` and stopping.** The amplitude is identical under conjugation; only
   the phase carries the error.
6. **Combining the two conventions** so they cancel; the result breaks when either is revisited.
7. **Verifying against a reference generated by the same code.** A self-consistent
   convention error needs an external test, and `arg h -> -infinity` is the cheapest one.

## Boundary of this source

The sign statement and the tests are measured here, and the closed form quoted is the
Newtonian term only. The higher post-Newtonian phase coefficients, the amplitude
normalisation, and the mode conventions of individual numerical relativity catalogues are
not covered: the first belongs to the TaylorF2 literature, the last to
[[spherical-harmonic-modes]] and remains partly unsettled between catalogues.

## Source

Measured against LALSimulation's `SimInspiralChooseFDWaveform` with the `TaylorF2`
approximant, and against a Newtonian chirp transformed numerically, by
`scripts/check_fd_sign_conventions.py`. The stationary-phase expression and the
convention are standard: Sathyaprakash and Dhurandhar (1991); Cutler and Flanagan,
arXiv:gr-qc/9402014, Sec. II; Maggiore, *Gravitational Waves* Vol. 1, Sec. 7.3. The
`h+ - i hx` pairing is Blanchet, arXiv:1310.1528, Eq. (185), as recorded in
[[spherical-harmonic-modes]].
