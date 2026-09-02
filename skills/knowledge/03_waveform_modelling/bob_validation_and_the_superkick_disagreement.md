---
id: bob-validation-and-the-superkick-disagreement
title: Two papers disagree about whether BOB models the current quadrupole, and one says the other did not run BOB
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Kankani et al. (2025), arXiv:2510.25012; Ma et al. (2021), arXiv:2107.04890
source_equations: []
requires:
  - backwards-one-body
used_by: []
checks:
  - scripts/check_bob.py
---

## Purpose

[[backwards-one-body]] gives a model with no parameters fitted to numerical relativity.
**Such a model is either right or wrong; it cannot be tuned into agreement**, which makes
its validation record unusually informative. This file is that record, including a
disagreement in the literature that is live and that this repository has not adjudicated.

## What the validations found

| Study | Finding |
|---|---|
| Buskirk & Babiuc-Hamilton (2022) | "discrepancies in amplitude, but overall excellent accord in frequency" against numerical relativity and the older Implicit Rotating Source model |
| Ma et al. (2021) | BOB models the **mass** quadrupole of superkick systems accurately; for the **current** quadrupole it gives "a lower waveform match and a significant parameter-estimation bias" |
| Kankani et al. (2025) | BOB describes the **news** most accurately, reaching "accuracy comparable to highly-calibrated Effective-One-Body and NR surrogate models" |

**The amplitude-versus-frequency split in the first row is the pattern that recurs**, and
[[backwards-one-body]] explains why it should. The frequency comes from the remnant's
quasinormal mode and a conservation relation, both of which are strong constraints. The
amplitude comes from a transport equation whose exponent is exactly the thing `McW`
flagged as differing from the standard treatment.

## Which quantity the ansatz belongs to

`KBM` state that BOB "most accurately describes the gravitational wave news". That is a
sharper claim than it looks, because [[backwards-one-body]] shows **the exponent on
`Omega` in the frequency formula records which quantity carries the `sech`**: assigning
it to `psi_4` gives `Omega^4 = C + k tanh` and assigning it to the news gives
`Omega^2 = C + k tanh` **[verified]**. The two are different models, not two descriptions
of one.

`KBM` also identify **a flavour of BOB requiring only the remnant mass and spin** that
"matches the accuracy of models that fit a sum of many overtones". Set against
`skills/knowledge/04_black_holes/black_hole_spectroscopy.md`, which records that adding overtones
improves a ringdown fit generically without that constituting a detection, this is the
useful direction: a two-parameter physical model reaching the accuracy of a many-parameter
fit is evidence, where the many-parameter fit alone is not.

And because it is minimally tuned, `KBM` report BOB "retains a high level of accuracy in
regions of the parameter space sparsely covered by current NR catalogs". **That is exactly
the failure mode the other three families share**: a surrogate is undefined outside its
training set ([[surrogates-and-the-numerical-relativity-error-floor]]), a Phenom model has
no physical content there ([[phenomenological-construction]]), and an effective-one-body
model degrades towards an exact limit ([[seobnrv5-construction]]). A model with nothing
fitted has no calibration region to leave.

## The disagreement, stated as it stands

`MZS` analyze superkick binaries, equal mass with anti-parallel spins, and conclude that
BOB "in its present form" fails for the current quadrupole. `KBM` state the opposite:
they "show that BOB accurately models both the mass and current quadrupole waves for
superkick configurations, **contrary to a claim in the literature**, and explain why that
study was not actually implementing BOB as it has been defined."

**This repository has not adjudicated it.** What can be said:

- The two papers agree about the mass quadrupole and disagree about the current
  quadrupole.
- The later paper attributes the disagreement to an implementation difference, not to a
  difference in data or in the systems analyzed.
- [[backwards-one-body]] identifies two places where an implementation can differ while
  still being called BOB: the transport exponent, which changes the damping time by a
  factor of two **[verified]**, and which waveform quantity carries the `sech`, which
  changes the frequency formula's exponent **[verified]**.

**Those are candidate explanations, not the explanation.** A reader who needs to resolve
this should read `KBM` Sec. VI, where the argument is made, rather than rely on this
summary.

**The general lesson is worth extracting even so.** "BOB" names a physical picture that
admits several concrete realizations, which `KBM` themselves call "flavors", and a
negative result about one flavour is not a negative result about the picture. That is a
hazard specific to parameter-free models: with a calibrated model, the calibration pins
down the implementation, and here nothing does.

## Attaching it to an inspiral

`MME`'s `SEBOB` combines an effective-one-body inspiral with a BOB merger-ringdown, in two
variants: one keeping the numerical-relativity-calibrated next-to-quasicircular
corrections and attaching BOB after them, and a more ambitious one using BOB to inform the
corrections too, "thereby reducing reliance on NR fitting and enabling higher-order (`C^2`)
continuity by construction".

They report accuracies "comparable to the highly-calibrated `SEOBNRv5HM` model". **That is
the correct claim to make and it is modest**: the value is not a better waveform but the
same waveform with less fitting, which is what makes it an independent check rather than
another entry in the table.

**The `C^2` continuity is the concrete technical gain.**
[[phenomenological-construction]] records that piecewise models are joined with `C^1`
matching, so the second derivative jumps at the region boundaries and anything that
differentiates twice will show the joins. A construction that gets `C^2` by design rather
than by fitting removes that.

## Inputs and output

Input: an inspiral, a remnant, and a choice of flavour. Output: a merger-ringdown attached
to the inspiral. **The flavour must be stated.** `KBM` provide `gwBOB` for exactly this
reason, and a result quoted for "BOB" without saying which flavour is not reproducible.

## Assumptions and domain of validity

`KBM`'s validation is the `(2,2)` mode of quasi-circular non-precessing systems, plus the
superkick configurations. `MZS`'s superkick systems are equal-mass with anti-parallel
spins, a measure-zero slice chosen because it maximizes the recoil.
`MME`'s `SEBOB` is aligned-spin. None of these covers precession or eccentricity.

## Conventions

Mass quadrupole and current quadrupole are the even- and odd-parity `l = 2` pieces.
"Flavour" is `KBM`'s term for a concrete realization of the BOB equations. `KBM` denotes
Kankani et al.; `MZS` Ma et al.; `MME` Mahesh, McWilliams & Etienne; `BB`
Buskirk & Babiuc-Hamilton.

## Failure modes

1. **Quoting a BOB result without its flavour.** The realizations differ by factors of
   two in observable quantities.
2. **Citing the superkick result as settled.** Two papers disagree and the later one
   alleges an implementation error; this repository has not checked either.
3. **Reading "comparable accuracy to `SEOBNRv5HM`" as the point of `SEBOB`.** The point is
   the same accuracy with less fitting, which makes it a check rather than a competitor.
4. **Assuming the amplitude and the frequency are equally reliable.** Every validation
   finds the frequency better, and [[backwards-one-body]] says why.
5. **Treating a many-overtone ringdown fit as equivalent evidence to a two-parameter
   model.** Layer 04 records that adding overtones improves a fit generically.
6. **Extrapolating the sparse-coverage claim.** It follows from having nothing fitted, but
   the validations were done where simulations exist, so it is an argument rather than a
   measurement.
7. **Using superkick results to characterize generic binaries.** They are a measure-zero
   slice chosen to maximize an effect.

## Boundary of this source

`KBM` supply the systematic validation and the `gwBOB` package; `MZS` and `BB` supply
earlier assessments; `MME` supply the hybrid construction. **This file does not resolve the
superkick disagreement, and no source used here is neutral on it.** The candidate
explanations offered above come from [[backwards-one-body]]'s account of where flavours can
differ, not from either paper. None of these works covers precessing or eccentric systems,
and none quantifies how a remnant-property error propagates into the BOB waveform, which
is the input BOB depends on and does not supply.

## Source

Kankani, A. *et al.* (2025). "BOB the (Waveform) Builder: Optimizing Analytical Black-Hole
Binary Merger Waveforms." arXiv:2510.25012. **Open access.**

Ma, S. *et al.* (2021). "Universal features of gravitational waves emitted by superkick
binary black hole systems." arXiv:2107.04890. **Open access.**

Buskirk, D. and Babiuc-Hamilton, M. (2022). "Merging Black Holes: Assessing the
Performance of Two Analytic Gravitational Waves Models." arXiv:2205.14742.
**Open access.**

Mahesh, S., McWilliams, S. T. and Etienne, Z. (2025). "Spinning Effective-to-Backwards One
Body (SEBOB)." arXiv:2508.20418v2. **Open access.** See `references/sources.md`.
