---
id: eccentric-surrogates-and-the-radial-phase
title: Changing what you parameterise by bought fifty times the accuracy, without more simulations
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Nee et al. (2025), arXiv:2510.00106; Islam et al. (2021), arXiv:2101.11798
source_equations: []
requires:
  - surrogates-and-the-numerical-relativity-error-floor
  - eccentric-eob-and-generic-orbits
used_by:
  - eccentric-inspiral-matched-to-a-circular-merger
checks:
  - scripts/check_surrogates.py
---

## Purpose

[[eccentric-eob-and-generic-orbits]] and [[eccentric-phenom-models]] both hit the same
wall near eccentricity `0.4`, from different resummations, which suggested the limit was
in the analytic input. **The surrogate line does not use analytic input, and it hit a
different wall for a different reason.** This file is what that reason was and how it was
removed, which is the most instructive result in the surrogate literature about how these
models actually work.

## Where it started

`IVL` built the first surrogate trained directly on eccentric simulations,
`NRSur2dq1Ecc`: `47` non-spinning equal-mass waveforms, eccentricities to `0.2` at
`5500M` before merger, modes `(2,2)`, `(3,2)`, `(4,4)`, mismatches `~1e-3`, with a
companion remnant model recovering final mass to `~5e-4 M` and spin to `~2e-3`.

Two things about it are worth keeping. **It does not require the binary to circularize
before merger**, which every model in [[eccentric-phenom-models]] does assume. And it
recovers ringdown mode mixing "without any special ad-hoc modeling steps", which is the
general surrogate property stated in its sharpest form: [[ringdown-mode-mixing]] shows
mode mixing is a real feature of the data, and a model that interpolates the data gets it
without being told.

Its limitation was accuracy. `1e-3` is an order of magnitude above the simulation error
floor of `~1e-4` ([[surrogates-and-the-numerical-relativity-error-floor]]), so unlike the
quasi-circular surrogates it was **not** saturated: something in the construction, not
the data, was limiting it.

## What was actually wrong

`NRF` identify it: eccentric waveforms **do not compress**. The reduced-basis machinery
of [[reduced-basis-and-the-greedy-algorithm]] works because the waveform family is smooth
in parameter, and eccentricity-induced dephasing destroys that smoothness when the
waveform is parameterized by time.

Their fix is a change of independent variable, not a change of method:

| | |
|---|---|
| **inspiral** | parameterized in the **radial phase** rather than in time, factoring out the eccentric dephasing |
| **merger-ringdown** | a second surrogate, in the time domain |
| **plus** | exploiting the approximate periodicity with radial oscillations |

## What it bought

`NRSurE_q4NoSpin_22`, `(2,2)` mode, non-spinning:

| | `NRSur2dq1Ecc` (2021) | `NRSurE_q4NoSpin_22` (2025) |
|---|---|---|
| median mismatch | | **`2e-5`** |
| maximum mismatch | `~1e-3` | `5e-4` |

**A factor of `50` in the median and `2` in the maximum** **[verified]**, from
reparameterizing rather than from more simulations. And the median now sits **five times
below** the SXS truncation mismatch of `1e-4`, so the model has crossed into the regime
where [[surrogates-and-the-numerical-relativity-error-floor]] applies: further gains
require better simulations.

**The lesson generalizes past eccentricity.** Reduced-basis compression is a statement
about smoothness in the chosen coordinates, and the choice is a modelling decision that
is usually made implicitly. `references/sources.md` records "high-dimensional surrogates"
as an open problem; this is evidence that part of that problem is representational rather
than a hard limit on data.

## The rest of the line

`IRN` add higher modes to the quadrupolar eccentric surrogate using **universal
eccentric modulation functions**, providing `gwNRHME_NRSur_q4` and an eccentricity
evolution model, released through `gwModels` and `gwsurrogate`. `RNM` supply
`NRSurE_q4NoSpin_Remnant` and `NRSurE_q4NoSpin_Dynamics`, extending the remnant model to
`q <= 4` and eccentricity `e < 0.23` at `1000M` before merger, and adding the recoil kick
and the inspiral evolution of eccentricity and mean anomaly.

`RNM` are explicit about a convention that this layer has flagged twice already:
eccentricity is time dependent, so they define `t = 0` at the peak of the
quadrature sum of the modes and write `e_{-1000M}` for the value there.
**Every eccentricity in this file is subscripted by a reference time, and the numbers are
not comparable without it**: `0.2` at `5500M` before merger and `0.23` at `1000M` are
different statements about different systems.
`skills/knowledge/02_binary_dynamics/quasi_keplerian_eccentricities.md` carries the separate
problem that the definitions themselves disagree.

## Inputs and output

Input: mass ratio, eccentricity and mean anomaly at a stated reference time. Output:
modes, or remnant properties. **The reference time is part of the input, not a
convention that can be normalized away**, and the models state it in their parameter
names for that reason.

## Assumptions and domain of validity

Non-spinning throughout, `q <= 4`, and the eccentricity ranges above. The `2e-5` median
is for the `(2,2)` mode; higher modes are the later papers and are not quoted at that
level. Eccentric simulations are harder and scarcer than quasi-circular ones, so the
training sets are small: `47` for the first model, and the eccentric dimension is added on
top of the mass-ratio one, which
[[the-dimensionality-wall-in-surrogate-training]] shows is why spin is absent.

## Conventions

Eccentricity subscripted by reference time, `e_{-1000M}`. `t = 0` at the peak of the
mode quadrature sum. `IVL` denotes Islam, Varma, Lodman et al.; `NRF` Nee, Ravichandran,
Field, Islam et al.; `IRN` Islam, Ravichandran, Nee et al.; `RNM` Ravichandran, Nee,
Mitman et al.

## Failure modes

1. **Comparing eccentricities without their reference times.** `0.2` at `5500M` and
   `0.23` at `1000M` describe different systems.
2. **Assuming the eccentric surrogates share the analytic models' circularization
   assumption.** They do not, which is their main structural advantage over
   [[eccentric-phenom-models]].
3. **Expecting an eccentric surrogate with spin.** The dimension budget is spent on
   eccentricity and mass ratio.
4. **Attributing the accuracy gain to more simulations.** It came from a change of
   independent variable.
5. **Reading `2e-5` as measurable with a default `match` call.** It is `85` times below
   the default floor and below the sub-sample floor too.
6. **Applying the `2e-5` median to higher modes.** It is the `(2,2)` figure.
7. **Assuming reduced-basis compression is automatic.** It depends on smoothness in the
   chosen parameterization, which is the whole content of this file.

## Boundary of this source

`NRF` present the decomposition and the resulting accuracy; `IVL`, `IRN` and `RNM` build
the surrounding models. **None of them quotes the improvement factor over the earlier
model, and none states that the median has crossed below the published simulation
truncation error**; both are computed here. The papers do not address whether the
radial-phase parameterization helps the analytic families, which is the obvious question
their result raises for [[eccentric-eob-and-generic-orbits]].

## Source

Nee, P. J., Ravichandran, A., Field, S. E., Islam, T., Pfeiffer, H. P., Varma, V.
*et al.* (2025). "Eccentric binary black holes: A new framework for numerical relativity
waveform surrogates." arXiv:2510.00106v2. **Open access.**

Islam, T., Varma, V., Lodman, J., Field, S. E., Khanna, G., Scheel, M. A.,
Pfeiffer, H. P., Gerosa, D. and Kidder, L. E. (2021). "Eccentric binary black hole
surrogate models for the gravitational waveform and remnant properties."
arXiv:2101.11798v2. **Open access.**

Islam, T., Ravichandran, A., Nee, P. J., Field, S. E., Varma, V., Pfeiffer, H. P.
*et al.* (2026). arXiv:2604.17868v1. Ravichandran, A., Nee, P. J., Mitman, K.,
Islam, T., Field, S. E., Varma, V. *et al.* (2026). arXiv:2605.00124v2.
**Both open access.** See `references/sources.md`.
