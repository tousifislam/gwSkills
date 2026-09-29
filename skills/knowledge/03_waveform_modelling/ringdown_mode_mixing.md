---
id: ringdown-mode-mixing
title: The spherical (3,2) ringdown channel is mostly leaked (2,2), and that is a spin effect
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: García-Quirós et al. (2020), arXiv:2001.10914; Rosselló-Sastre, Husa & Bera (2024), arXiv:2405.17302
source_equations: []
requires:
  - phenomenological-construction
used_by:
  - multibanding-and-the-phase-curvature
checks:
  - scripts/check_mixing.py
---

## Purpose

Spheroidal Kerr quasi-normal modes spread over spherical harmonics of the same `m`: at
`a = 0.69` the `(2,2)` spheroidal mode has `l = 3` content `0.0695`, so leaked `(2,2)`
equals the genuine `(3,2)` when `A_22 / A_32 = 14.4`. Measured ratios are `21.8` to `48.6`,
so the spherical `(3,2)` ringdown channel is dominated by leakage. No other modelled mode
shares its `m` with a louder one.

## The mismatch of bases

Gravitational-wave data are decomposed in spin-weighted spherical harmonics. Kerr
quasi-normal modes are spheroidal, and the two bases coincide only for a non-spinning
hole. Every spheroidal ringdown mode therefore appears spread across several spherical
channels, with coefficients that depend on the remnant spin.

Spherical content of the `n = 0` spheroidal harmonics, computed with `qnm` 0.4.4:

| spheroidal mode | spin | `l = 2` | `l = 3` | `l = 4` |
|---|---|---|---|---|
| `(2,2)` | `0` | `1.00000` | `0` | `0` |
| `(2,2)` | `0.69` | `0.99758` | `0.06947` | `0.00374` |
| `(3,2)` | `0` | `0` | `1.00000` | `0` |
| `(3,2)` | `0.69` | `0.09872` | `0.98988` | `0.10169` |
| `(3,3)` | `0.69` | `0` | `0.99611` | `0.08793` |
| `(4,4)` | `0.69` | `0` | `0` | `0.99555` |

At zero spin the mixing is exactly zero. It grows monotonically with spin: the `l = 3`
content of the `(2,2)` spheroidal is `0` at `a = 0`, `0.0695` at `a = 0.69` and `0.1138`
at `a = 0.9`.

Mixing only occurs between modes of the same `m`, so `(3,3)` and `(4,4)` are clean: no
other modelled mode shares their `m`. The pairs that share `m = 2` are `(2,2)` and
`(3,2)`, and `m = 1` is shared by `(2,1)` and `(3,1)`, which is not modelled.

## Why this ruins the `(3,2)` and nothing else

The leakage is symmetric in coefficient and asymmetric in consequence, because the two
modes have very different amplitudes. The contamination in the spherical `l = 3`, `m = 2`
channel equals the genuine `(3,2)` signal when

```
A_22 / A_32  =  1 / 0.0695  =  14.4
```

Measuring that ratio in the ringdown with `IMRPhenomXHM` through
`SimIMRPhenomXHMGenerateFDOneMode` in `lalsimulation` 6.2.0:

| system | `A_22 / A_32` |
|---|---|
| `40 + 40`, non-spinning | `48.6` |
| `60 + 20`, non-spinning | `32.4` |
| `70 + 10`, non-spinning | `21.8` |
| `40 + 40`, `chi = 0.6` | `29.7` |

Every case is above the crossover, by factors of `1.5` to `3.4`, so the spherical `(3,2)`
ringdown channel carries more leaked `(2,2)` than genuine `(3,2)`. A model that fits that
channel without accounting for the mixing fits a ringdown frequency that is mostly the
`l = 2` one, and will report the wrong damping time and the wrong amplitude.

The `(3,2)` is hard because it is weak *and shares its `m` with the loudest mode in the
waveform*. A `(4,3)` or `(5,5)` at comparable weakness is unaffected.

## The trace it leaves in software

`lalsimulation` 6.2.0 exposes `SimIMRPhenomXHMMultiBandOneMode` and a separate
`SimIMRPhenomXHMMultiBandOneModeMixing`. Two spheroidal contributions means two ringdown
frequencies, so two regions of high phase curvature, and the adapted grid of
[[multibanding-and-the-phase-curvature]] has to account for both.

`IMRPhenomTHM` discusses `(3,2)` mixing and does not provide the mode:
`SimInspiralChooseTDModes` returns `(2,2)`, `(2,1)`, `(3,3)`, `(4,4)`, `(5,5)` and their
conjugates, and no `(3,2)`. Given the leakage above this is a defensible choice, and a
difference in physics content between the two families rather than a bug.

Checked in `scripts/check_mixing.py`: `check_mixing_vanishes_for_a_non_spinning_remnant`,
`check_the_leak_grows_monotonically_with_spin`, `check_only_modes_sharing_m_can_mix`,
`check_the_crossover_amplitude_ratio`, `check_every_configuration_sits_above_the_crossover`,
`check_imrphenomthm_does_not_provide_the_32_mode`,
`check_lalsuite_has_a_separate_routine_for_the_mixing_case`.

## The other mode the machinery leaves out

`RHB` model the `(2,0)` spherical harmonic, which no production model included. It has
two parts: the memory, a non-oscillatory offset fixed by the Bondi-Metzner-Sachs
balance laws, and a ringdown, which they note "can contribute significantly to the
signal-to-noise ratio" at high masses.

The high-mass qualifier is structural. The memory accumulates over the inspiral and is a
low-frequency, slowly varying offset to which ground-based detectors are insensitive. The
ringdown part sits at the ringdown frequency, which for a heavy system is in band. The
`(2,0)` therefore becomes detectable when the rest of the signal is short, the regime
where mode content matters most.

The `(2,0)` is also real rather than complex, so the standard amplitude-and-phase
machinery does not apply to it; [[equatorial-asymmetry-and-the-recoil]] carries the
effective-one-body treatment of the same problem and the Hilbert-transform construction
that solves it. The model's validity is `q <= 10` and `chi in [-1, 1]`.

## Inputs and output

Input: a remnant spin, and the ringdown amplitudes of the modes sharing an `m`. Output:
the spherical-harmonic decomposition. Mixing coefficients depend on the remnant spin,
not on the progenitor, so they are computed once the remnant is known.

## Assumptions and domain of validity

The coefficients above are for the fundamental `n = 0` overtone; overtones mix too, with
different coefficients. The amplitude ratios were measured from one model at four
configurations and are illustrative of the ordering, not a survey. The crossover
condition compares magnitudes and ignores the relative phase, which can make the
interference constructive or destructive; the conclusion that the channel is dominated by
leakage does not depend on it.

## Conventions

`a` is the dimensionless remnant spin. Coefficients are `|C|` in the expansion of a
spheroidal harmonic on spherical harmonics of the same `m`, from `qnm`'s ordering
starting at `l = max(|m|, 2)`. `GCH` denotes García-Quirós, Colleoni, Husa et al.;
`RHB` Rosselló-Sastre, Husa & Bera.

## Failure modes

1. **Fitting the spherical `(3,2)` ringdown with a single quasi-normal frequency.** It
   is mostly the `l = 2` frequency, so the fit returns that.
2. **Assuming mixing matters at any spin.** It is exactly zero for a non-spinning
   remnant and reaches `0.11` only near `a = 0.9`. Real remnants sit near `0.69`, giving
   `0.0695`.
3. **Expecting mixing between modes of different `m`.** There is none; the azimuthal
   number is exact.
4. **Applying the crossover to `(3,3)` or `(4,4)`.** Nothing else modelled shares their
   `m`.
5. **Assuming `IMRPhenomTHM` provides `(3,2)` because its paper discusses it.** It does
   not.
6. **Reading a `(3,2)` measurement as a black-hole-spectroscopy result.** The
   spectroscopy tests of `skills/knowledge/04_black_holes/black_hole_spectroscopy.md` need
   independent frequencies, and this channel does not supply one without demixing.
7. **Expecting the `(2,0)` memory to be detectable at low mass.** Only the ringdown half
   of the `(2,0)` enters the band, and only for heavy systems.

## Boundary of this source

`GCH` implement mode mixing for `(3,2)` and state that it is needed; `RHB` model the
`(2,0)`. Neither computes the crossover amplitude ratio, and neither states that the
spherical `(3,2)` channel is dominated by leakage rather than signal; both are derived
here from `qnm` coefficients and measured amplitudes. Neither treats overtone mixing, nor
the demixing procedure that would be needed to use the channel for spectroscopy.

## Source

García-Quirós, C. *et al.* (2020). "IMRPhenomXHM: A multi-mode frequency-domain model."
arXiv:2001.10914v2. Open access.

Rosselló-Sastre, M., Husa, S. and Bera, S. (2024). "A waveform model for the missing
quadrupole mode from black hole coalescence." arXiv:2405.17302v2. Open access.

Estellés, H. *et al.* (2020). arXiv:2012.11923v1, `IMRPhenomTHM`. Open access.
Mixing coefficients from `qnm` 0.4.4; amplitudes and routine names from `lalsimulation`
6.2.0. See `references/sources.md`.
