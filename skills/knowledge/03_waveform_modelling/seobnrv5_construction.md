---
id: seobnrv5-construction
title: The dominant mode is accurate to a thousandth in ninety percent of cases, and the full mode set in half
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Pompili et al. (2026), arXiv:2303.18039; Khalil et al. (2023), arXiv:2303.18143
source_equations: []
requires:
  - eob-waveform-models
used_by:
  - self-force-information-in-eob
checks:
  - scripts/check_seobnrv5.py
---

## Purpose

[[eob-waveform-models]] names `SEOBNRv5PHM` and quotes its precessing validation
numbers. This file is the model underneath: what `SEOBNRv5HM` is assembled from, how
accurate each piece is, and **the one number in the accuracy table that tells you where
the remaining error lives**, which is not where the effort has gone.

## What went into it

`PBEK` list four changes from `SEOBNRv4HM`:

| | |
|---|---|
| **analytics** | high-order post-Newtonian results with improved resummations |
| **modes** | adds `(3,2)` and `(4,3)` to `(2,2)`, `(3,3)`, `(2,1)`, `(4,4)`, `(5,5)` |
| **calibration** | `442` numerical-relativity simulations plus `13` black-hole perturbation-theory waveforms, at larger mass ratios and spins |
| **self-force** | second-order gravitational self-force in the non-spinning modes and the radiation-reaction force |

The fourth is the subject of [[self-force-information-in-eob]]. The third is the
conventional part. **The second is what the accuracy table turns out to be about.**

## The accuracy table, and the number that matters

Maximum unfaithfulness over total mass `10` to `300 M_sun`, fraction of cases below
each threshold:

| | below `1e-2` | below `1e-3` |
|---|---|---|
| `(2,2)` only, `v5HM` | | **`90 %`** |
| `(2,2)` only, `v4HM` | | `38 %` |
| all modes to `l = 5`, `v5HM` | `98 %` | **`49 %`** |
| all modes to `l = 5`, `v4HM` | `88 %` | `5 %` |

**Read the two `v5HM` rows against each other.** The dominant mode meets `1e-3` in
`90 %` of cases; the full mode set meets it in `49 %`. As failure rates that is `10 %`
against `51 %`, **a factor of `5.1`** **[verified]**. **The higher modes, not the
quadrupole, are what stands between the model and the strict threshold.**

That is the opposite of where a reader would assume the difficulty lies, and it has a
practical consequence. A `(2,2)`-only analysis of a near-equal-mass, near-face-on system
is operating in the `90 %` column. A higher-mode analysis of an asymmetric or inclined
system is operating in the `49 %` column, and
`skills/knowledge/07_detection_and_inference/higher_mode_searches.md` is where the systems that
need higher modes are characterized.

## The generational gain, honestly stated

Comparing `v5HM` to `v4HM` as failure rates **[verified]**:

| | `v4HM` fails | `v5HM` fails | improvement |
|---|---|---|---|
| `(2,2)` at `1e-3` | `62 %` | `10 %` | `6.2` |
| all modes at `1e-3` | `95 %` | `51 %` | `1.9` |
| all modes at `1e-2` | `12 %` | `2 %` | `6.0` |

**The generational gain at the strict threshold with all modes is a factor of `1.9`, not
the factor of ten the raw percentages suggest** (`5 %` to `49 %`). Failure rates are the
honest way round whenever a percentage is close to either end of its range, and the same
arithmetic applies to every model comparison in this layer.

Translating through `1 - M <~ 1/rho^2` from [[waveform-accuracy-requirements]]: `1e-3`
is usable to `rho = 32`, `1e-2` to `rho = 10` **[verified]**. So **for half of the
parameter space with higher modes included, `SEOBNRv5HM` is systematics-limited above
`rho ~ 32`.**

## Speed, and why it is a physics statement

`PBEK` report `pySEOBNR` evaluating **`10` to `50` times faster than `SEOBNRv4HM`**.
That is not a convenience. Nested sampling needs `O(1e6)` likelihood evaluations
(`skills/knowledge/12_machine_learning/amortized_inference_and_the_training_prior.md`). At a
tenth of a second per waveform that budget is `28` hours, so a factor of `30` is the
difference between a day and an hour per event **[verified]**, and it is what
made the model a practical starting point for the precessing and eccentric extensions
rather than a demonstration.

## The precessing Hamiltonian has an exact limit

`KBE` derive the dynamics under `SEOBNRv5PHM`. Two properties are worth holding onto:

**The EOB Hamiltonian reduces to the exact Kerr Hamiltonian in the test-mass limit**,
with full 4PN precessing-spin information, and is valid for generic compact objects
rather than black holes alone. That exactness is the same design principle
[[effective-one-body-foundations]] identifies as the reason the map works at all: the
formalism is constructed to be right in a limit where the answer is known, and
calibration then handles the interpolation.

**The production model uses a cheaper Hamiltonian than the exact one**, retaining
partial precessional effects with orbit-averaged in-plane spins for circular orbits.
So the exact Hamiltonian is the theoretical anchor and not the thing being evaluated,
which is a distinction worth keeping when reasoning about what the model can represent.

## Inputs and output

Input: masses, spin vectors, and a starting frequency. Output: inspiral-merger-ringdown
modes. **Unfaithfulness figures are maxima over a mass range, quoted as fractions of a
catalogue**, so they describe a distribution over parameter space and say nothing about
any particular system.

## Assumptions and domain of validity

The accuracy figures are against the `442`-simulation calibration catalogue and its
validation set, over `10` to `300 M_sun` with an Advanced LIGO noise curve. They do not
transfer to other mass ranges, other noise curves, eccentric systems, or the
higher-signal-to-noise regime of next-generation detectors, and
[[waveform-accuracy-requirements]] records that the strictest stated requirement is four
to five orders of magnitude below anything here.

## Conventions

Unfaithfulness is `1` minus the noise-weighted match maximized over time, phase and
polarization. `PBEK` denotes Pompili, Buonanno, Estellés, Khalil et al.; `KBE` denotes
Khalil, Buonanno, Estellés et al.

## Failure modes

1. **Quoting the `(2,2)` accuracy for a higher-mode analysis.** `90 %` against `49 %`
   at `1e-3`, a factor of `5.1` in failure rate.
2. **Reading `5 %` to `49 %` as a factor of ten improvement.** In failure rate it is
   `1.9`. Percentages near either end of the range mislead in the flattering direction.
3. **Assuming the precessing model evaluates the exact Kerr-limit Hamiltonian.** It
   evaluates a cheaper partially-precessing one; the exact Hamiltonian is the anchor.
4. **Treating `SEOBNRv5PHM` as calibrated to precessing simulations.** It is validated
   against them, not tuned to them; [[eob-waveform-models]] carries this.
5. **Extrapolating past the calibration range in mass ratio or spin.** The catalogue
   defines the domain, and the worst residuals in every EOB model in this layer sit at
   near-extremal spin.
6. **Assuming the recoil is right because the unfaithfulness is.** It is not; see
   [[equatorial-asymmetry-and-the-recoil]].
7. **Comparing these fractions to `TEOBResumS`'s.** Different catalogues, mass ranges
   and noise curves, and the comparison is a category error.

## Boundary of this source

`PBEK` present the model, the calibration and the accuracy assessment; `KBE` present the
analytic dynamics. **Neither converts the accuracy fractions into failure rates, and
neither observes that the higher modes rather than the quadrupole set the strict-threshold
performance.** Both are derived here. `PBEK` cover quasi-circular spin-aligned systems;
eccentricity is [[eccentric-eob-and-generic-orbits]], the self-force ingredient is
[[self-force-information-in-eob]], and neither paper treats the merger-ringdown
attachment beyond describing it.

## Source

Pompili, L., Buonanno, A., Estellés, H., Khalil, M., van de Meent, M., Mihaylov, D. P.,
Ossokine, S., Pürrer, M., Ramos-Buades, A. *et al.* (2026). "Laying the foundation of
the effective-one-body waveform models SEOBNRv5: improved accuracy and efficiency for
spinning non-precessing binary black holes." arXiv:2303.18039v2. **Open access.**

Khalil, M., Buonanno, A., Estellés, H., Mihaylov, D. P., Ossokine, S., Pompili, L. and
Ramos-Buades, A. (2023). "Theoretical groundwork supporting the precessing-spin two-body
dynamics of the effective-one-body waveform models SEOBNRv5." arXiv:2303.18143v2.
**Open access.** See `references/sources.md`.
