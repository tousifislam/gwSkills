---
id: hybridisation-and-the-length-of-a-simulation
title: Below fifty solar masses most of an NR surrogate is not numerical relativity
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Varma et al. (2019), arXiv:1812.07865; Yoo et al. (2023), arXiv:2306.03148
source_equations: []
requires:
  - surrogates-and-the-numerical-relativity-error-floor
used_by: []
checks:
  - scripts/check_surrogates.py
---

## Purpose

A numerical-relativity surrogate inherits its training data's accuracy
([[surrogates-and-the-numerical-relativity-error-floor]]) and also its **duration**.
Simulations are about twenty orbits long and detector bands are much longer than that,
so every surrogate used at stellar masses is a hybrid. **This file computes where the
handover sits, and what fraction of the waveform is on each side of it.**

## The arithmetic

`VFS` state the constraint plainly: numerical-relativity surrogates "are limited by the
training waveforms' length, which is typically about 20 orbits before merger."

Orbits from `20 Hz` to merger for an equal-mass binary **[verified]**:

| `M_total` | orbits from `20 Hz` | is `20` enough? |
|---|---|---|
| `2.25 M_sun` | `3637` | **no, by a factor of `182`** |
| `10` | `303` | no |
| `20` | `95` | no |
| `40` | `30` | no |
| **`51`** | **`20`** | **the crossover** |
| `60` | `15` | yes |
| `100` | `6.5` | yes |
| `200` | `2.1` | yes |

**Numerical relativity alone covers the band from `20 Hz` only above about
`51 M_sun`** **[verified]**. Below that the simulation is a fragment, and at `40 M_sun`
it is already a third short.

**At `NRHybSur3dq8`'s stated lower limit of `2.25 M_sun`, numerical relativity supplies
`20` of `3637` orbits: `0.55 %` of the waveform** **[verified]**. The other `99.45 %` is
post-Newtonian and effective-one-body, hybridized on.

## What that means for how the model should be read

**`NRHybSur3dq8` is an NR surrogate at high mass and a PN/EOB surrogate at low mass**, and
the crossover is near `51 M_sun`. That is not a criticism: the inspiral is
where the analytic methods are reliable and the merger is where they are not, so the
split is placed correctly. But it changes what an accuracy claim means.

The model's `<~ 3e-4` mismatch is against **its own hybrids**, not against numerical
relativity, because no numerical-relativity waveform of that length exists to compare
with. **The hybridization error is therefore not inside the quoted number**, and it is
the dominant error at low mass where the NR fraction is under a percent.

This is the same structure as [[eob-waveform-models]]'s distinction between calibration
and validation, arriving through duration instead of parameter space.

## Where the joint sits, and why it matters

Hybridization matches the NR waveform to an analytic one over a window before merger. The
error has two sources, and they pull in opposite directions:

| Move the window | analytic error | NR error |
|---|---|---|
| earlier (lower frequency) | **falls**, the PN series converges better | **rises**, junk radiation and drift are worse early |

`skills/knowledge/10_numerical_relativity/initial_data_and_junk_radiation.md` establishes that
junk radiation is a theorem rather than a numerical defect, so the early part of every
simulation must be discarded and the window cannot be pushed arbitrarily early. **The
usable matching region is bounded on both sides**, and it is narrow for exactly the short
simulations that most need hybridizing.

## The extraction method matters too

`YMV` make a separate point about what the training data *is*. Most simulations use
**extrapolation** to reach null infinity, which they describe as "an incomplete waveform
extraction technique" that "fails to capture important physics, such as gravitational
memory effects". **Cauchy-characteristic evolution** evolves the equations to future null
infinity properly, and `NRHybSur3dq8_CCE` is the surrogate built on it.

**So a surrogate can be limited by three separate properties of its training set**: the
accuracy of the simulations
(`skills/knowledge/10_numerical_relativity/catalogue_error_budgets.md`), their length (this
file), and the extraction scheme. Only the first is what "NR error" usually means.

The memory modes are the concrete casualty: they are `m = 0` and non-oscillatory, and
extrapolation loses them. [[equatorial-asymmetry-and-the-recoil]] and
[[ringdown-mode-mixing]] carry the two other places in this layer where `m = 0` modes
were omitted by machinery rather than by choice.

## Inputs and output

Input: a numerical-relativity waveform, an analytic inspiral, and a matching window.
Output: a hybrid of arbitrary length. **The hybrid's length is a modelling choice and its
accuracy is not uniform along it**, so a mismatch quoted over a mass range averages over
regions with very different NR content.

## Assumptions and domain of validity

The orbit counts are Newtonian and are lower bounds; post-Newtonian corrections lengthen
the inspiral. They assume equal masses, and asymmetric systems have a smaller chirp mass
at fixed total mass and therefore more orbits, which makes the conclusion stronger. The
`51 M_sun` crossover is for `20 Hz`; a third-generation detector at `5 Hz` moves it far
higher, and `skills/knowledge/12_machine_learning/signal_duration_and_the_analysis_window.md`
gives the `f^(-8/3)` scaling that governs it.

## Conventions

Orbits are half the gravitational-wave cycles. Total masses are detector-frame. `VFS`
denotes Varma, Field, Scheel et al.; `YMV` Yoo, Mitman, Varma et al.

## Failure modes

1. **Reading a hybrid surrogate's mismatch as an NR comparison.** It is a comparison
   against hybrids, and at low mass those are almost entirely analytic.
2. **Assuming NR content is uniform across the model's mass range.** It runs from
   `0.55 %` at `2.25 M_sun` to everything above `60`.
3. **Ignoring the hybridization error.** It is outside the quoted mismatch and dominates
   where the NR fraction is small.
4. **Pushing the matching window earlier to improve PN convergence.** Junk radiation
   bounds it from that side.
5. **Assuming all simulations extract the waveform the same way.** Extrapolation and
   Cauchy-characteristic evolution differ, and the difference is exactly the memory.
6. **Expecting memory modes from an extrapolated training set.** They are not in the
   data, so no interpolation recovers them.
7. **Applying the `51 M_sun` crossover to a low-frequency detector.** It scales steeply
   with `f_low`.

## Boundary of this source

`VFS` state the twenty-orbit limitation and build the hybrid model; `YMV` build the
Cauchy-characteristic version. **Neither computes how many orbits are in band at a given
mass, and neither states what fraction of the model's waveform is numerical relativity**;
both are derived here. Neither paper quantifies the hybridization error separately from
the surrogate error, which is the gap this file names and cannot close.

## Source

Varma, V., Field, S. E., Scheel, M. A., Blackman, J., Kidder, L. E. and Pfeiffer, H. P.
(2019). "Surrogate model of hybridized numerical relativity binary black hole waveforms."
arXiv:1812.07865v3. **Open access.**

Yoo, J., Mitman, K., Varma, V., Boyle, M., Field, S. E. *et al.* (2023). "Numerical
relativity surrogate model with memory effects and post-Newtonian hybridization."
arXiv:2306.03148v2. **Open access.** See `references/sources.md`.
