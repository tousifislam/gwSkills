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

Every multipolar waveform model singles out the `(3,2)` mode for special treatment, and
the reason given is "mode mixing". **The phrase hides a quantitative statement that
decides whether the mode is worth modelling at all.** This file computes it, and settles
why no other modelled mode needs the same treatment.

## The mismatch of bases

Gravitational-wave data are decomposed in **spin-weighted spherical** harmonics. Kerr
quasi-normal modes are **spheroidal**, and the two bases coincide only for a
non-spinning hole. Every spheroidal ringdown mode therefore appears spread across several
spherical channels, with coefficients that depend on the remnant spin.

Computing the spherical content of the `n = 0` spheroidal harmonics with `qnm` 0.4.4
**[verified]**:

| spheroidal mode | spin | `l = 2` | `l = 3` | `l = 4` |
|---|---|---|---|---|
| `(2,2)` | `0` | `1.00000` | `0` | `0` |
| `(2,2)` | `0.69` | `0.99758` | **`0.06947`** | `0.00374` |
| `(3,2)` | `0` | `0` | `1.00000` | `0` |
| `(3,2)` | `0.69` | `0.09872` | `0.98988` | `0.10169` |
| `(3,3)` | `0.69` | `0` | `0.99611` | `0.08793` |
| `(4,4)` | `0.69` | `0` | `0` | `0.99555` |

**At zero spin the mixing is exactly zero.** It is a spin effect, and it grows
monotonically: the `l = 3` content of the `(2,2)` spheroidal is `0` at `a = 0`,
`0.0695` at `a = 0.69` and `0.1138` at `a = 0.9` **[verified]**.

**Mixing only occurs between modes of the same `m`.** That is why `(3,3)` and `(4,4)`
are clean: no other modelled mode shares their `m`. The pairs that share `m = 2` are
`(2,2)` and `(3,2)`, and `m = 1` is shared by `(2,1)` and `(3,1)`, which is not modelled.

## Why this ruins the `(3,2)` and nothing else

The leakage is symmetric in coefficient and wildly asymmetric in consequence, because the
two modes have very different amplitudes. The contamination in the spherical `l = 3`,
`m = 2` channel equals the genuine `(3,2)` signal when

```
A_22 / A_32  =  1 / 0.0695  =  14.4
```

**[verified]**. Measuring that ratio in the ringdown with `IMRPhenomXHM` through
`SimIMRPhenomXHMGenerateFDOneMode` in `lalsimulation` 6.2.0 **[verified]**:

| system | `A_22 / A_32` |
|---|---|
| `40 + 40`, non-spinning | `48.6` |
| `60 + 20`, non-spinning | `32.4` |
| `70 + 10`, non-spinning | `21.8` |
| `40 + 40`, `chi = 0.6` | `29.7` |

**Every case is above the crossover, by factors of `1.5` to `3.4`.** So the spherical
`(3,2)` ringdown channel carries **more leaked `(2,2)` than genuine `(3,2)`**. A model
that fits that channel without accounting for the mixing is fitting a ringdown frequency
that is mostly the `l = 2` one, and will report the wrong damping time and the wrong
amplitude.

**This also explains the sign of the difficulty.** The `(3,2)` is not hard because it is
weak; it is hard because it is weak *and shares its `m` with the loudest mode in the
waveform*. A `(4,3)` or `(5,5)` at comparable weakness is unaffected.

## The trace it leaves in software

`lalsimulation` 6.2.0 exposes `SimIMRPhenomXHMMultiBandOneMode` and a separate
`SimIMRPhenomXHMMultiBandOneModeMixing` **[verified]**. Two spheroidal contributions
means two ringdown frequencies, so two regions of high phase curvature, and the adapted
grid of [[multibanding-and-the-phase-curvature]] has to know about both.

`IMRPhenomTHM` **discusses `(3,2)` mixing and does not provide the mode**:
`SimInspiralChooseTDModes` returns `(2,2)`, `(2,1)`, `(3,3)`, `(4,4)`, `(5,5)` and their
conjugates, and no `(3,2)` **[verified]**. That is a defensible choice given the above,
and it is a difference in physics content between the two families, not a bug.

## The other mode the machinery leaves out

`RHB` model the `(2,0)` spherical harmonic, which no production model included. It has
two parts: the **memory**, a non-oscillatory offset fixed by the Bondi-Metzner-Sachs
balance laws, and a **ringdown**, which they note "can contribute significantly to the
signal-to-noise ratio" at high masses.

**The high-mass qualifier is structural, not incidental.** The memory accumulates over
the inspiral and is a low-frequency, slowly varying offset that ground-based detectors
are insensitive to. The ringdown part sits at the ringdown frequency, which for a heavy
system is in band. So the `(2,0)` becomes detectable exactly when the rest of the signal
is short, which is the regime where the mode content matters most.

The `(2,0)` is also **real** rather than complex, which is why the standard
amplitude-and-phase machinery does not apply to it;
[[equatorial-asymmetry-and-the-recoil]] carries the effective-one-body treatment of the
same problem and the Hilbert-transform construction that solves it. The model's validity
is `q <= 10` and `chi in [-1, 1]`.

## Inputs and output

Input: a remnant spin, and the ringdown amplitudes of the modes sharing an `m`. Output:
the spherical-harmonic decomposition. **Mixing coefficients depend on the remnant spin,
not on the progenitor**, so they are computed once the remnant is known.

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
   not **[verified]**.
6. **Reading a `(3,2)` measurement as a black-hole-spectroscopy result.** The
   spectroscopy tests of `skills/knowledge/04_black_holes/black_hole_spectroscopy.md` need
   independent frequencies, and this channel does not supply one without demixing.
7. **Expecting the `(2,0)` memory to be detectable at low mass.** It is the ringdown
   half of the `(2,0)` that enters the band, and only for heavy systems.

## Boundary of this source

`GCH` implement mode mixing for `(3,2)` and state that it is needed; `RHB` model the
`(2,0)`. **Neither computes the crossover amplitude ratio, and neither states that the
spherical `(3,2)` channel is dominated by leakage rather than signal**; both are derived
here from `qnm` coefficients and measured amplitudes. Neither treats overtone mixing, nor
the demixing procedure that would be needed to use the channel for spectroscopy.

## Source

García-Quirós, C. *et al.* (2020). "IMRPhenomXHM: A multi-mode frequency-domain model."
arXiv:2001.10914v2. **Open access.**

Rosselló-Sastre, M., Husa, S. and Bera, S. (2024). "A waveform model for the missing
quadrupole mode from black hole coalescence." arXiv:2405.17302v2. **Open access.**

Estellés, H. *et al.* (2020). arXiv:2012.11923v1, `IMRPhenomTHM`. **Open access.**
Mixing coefficients from `qnm` 0.4.4; amplitudes and routine names from `lalsimulation`
6.2.0. See `references/sources.md`.
