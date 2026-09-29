---
id: surrogates-for-exotic-compact-objects
title: A surrogate does not know its source is a black hole, which is the opportunity and the trap
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: arXiv:2404.01395
source_equations: []
requires:
  - reduced-basis-and-the-greedy-algorithm
  - the-parametric-fit-is-the-remaining-free-choice
  - surrogates-and-the-numerical-relativity-error-floor
  - waveform-accuracy-requirements
used_by: []
checks:
  - scripts/check_eco_surrogates.py
---

## Purpose

The surrogate method needs only smooth parameter dependence and a training set
(`reduced_basis_and_the_greedy_algorithm.md`); the Einstein equations enter through the
simulations. `L24` apply it to head-on equal-mass Proca star mergers and reach mismatches
below `1e-3`, adequate to `SNR 32`, but a good fit does not discriminate a horizonless
source from a black hole.

## The case study

`L24` builds surrogates for head-on mergers of equal-mass Proca stars, computed through
the Newman-Penrose scalar `psi_4`. Proca stars are self-gravitating configurations of a
massive vector field: horizonless, and one of the exotic compact object candidates that
`skills/ideas/fundamental_physics/exotic_compact_objects.md` records.

Two model families are built:

| Family | Construction |
|---|---|
| **Two-stage** | Dimensional reduction to a reduced feature space, then interpolation in the physical parameters |
| **Monolithic** | A single neural network from parameter to waveform |

The two-stage family is the reduced-basis architecture: reduce, then interpolate the
coefficients, which is steps 1 to 3 of
`empirical_interpolation_and_reduced_order_quadrature.md`. The monolithic family collapses
those steps into one network and loses the separation that makes the error budget
readable. `the_parametric_fit_is_the_remaining_free_choice.md` identifies the fit as the
uncontrolled step; a monolithic network makes the whole model that step.

Reported mismatches are below `1e-3` against the original numerical waveforms.

## Where `1e-3` sits

Against the accuracy criteria in `waveform_accuracy_requirements.md`:

| against | value | `1e-3` is |
|---|---|---|
| `1 - M <~ 1/SNR^2` | | adequate to `SNR 32` |
| typical source, `SNR 20` | `2.5e-3` | passes, by `2.5` |
| loud source, `SNR 100` | `1.0e-4` | fails, by `10` |
| BBH NR truncation floor | `1.0e-4` | `10x` above it |

The model is usable for the events these objects would plausibly be seen in, and not
for a loud one. `L24` demonstrate full Bayesian inference recovering injected numerical
relativity signals in zero noise, and an analysis of GW190521, with agreement against
existing results that used full numerical relativity.

GW190521 is short and loud, and is the event for which a horizonless-source
interpretation has been argued in the literature. A model good only to `1e-3` can
address it because there are few cycles in band.

Checked in `scripts/check_eco_surrogates.py`: `check_a_thousandth_is_an_snr_thirty_two_waveform`, `check_it_sits_above_the_black_hole_truncation_floor`.

## The unequal-mass extension and the dimension count

`L24` report the equal-mass case as done and discuss unequal masses as an extension with
particular challenges. This is the dimensionality limit that applies throughout this
layer.

A head-on, equal-mass, one-parameter family is the easiest target:
`the_dimensionality_wall_in_surrogate_training.md` gives `N^(1/d)` points per dimension,
so a training set of order a hundred gives a hundred points along the single axis.
Adding a mass ratio makes it two dimensions and drops the same budget to ten per axis;
adding orbital motion and spin takes it to the seven that leaves `2.85`.

A head-on collision has no inspiral, so it carries none of the cycles that make a
ground-based detection informative. The models here show that the method transfers;
they are not a template bank.

Checked in `scripts/check_eco_surrogates.py`: `check_the_equal_mass_head_on_restriction_is_worth_the_whole_budget`.

## A good fit does not identify the source

A surrogate reproduces its training set; it does not certify what the training set was.
A Proca star surrogate that fits a signal well says the signal is consistent with the
waveforms it was trained on, and so does a black hole surrogate. Neither, by fitting
well, excludes the other, and `L24`'s own analysis *agrees* with the numerical
relativity analysis of the same event.

Two model families both achieving `1e-3` on the same event is a statement about the
information in the data, not about which source is real. Discrimination requires model
selection with calibrated priors over both hypotheses; the accuracy figures above are an
input to that.

Checked in `scripts/check_eco_surrogates.py`: `check_a_good_fit_from_either_model_does_not_discriminate`.

## Assumptions and domain of validity

1. **Equal mass and head-on.** Both are strong restrictions, and `L24` say the unequal-mass
   extension is unfinished.
2. **The waveform is `psi_4`**, not strain. Two time integrations separate them, and each
   introduces integration constants; see
   `skills/knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md`.
3. **`1e-3` is a mismatch against the source simulations**, so it excludes every error in
   those simulations. The total is at best the sum, as
   `surrogates_and_the_numerical_relativity_error_floor.md` derives for the black hole case.
4. **The Proca star simulations have no counterpart to the SXS error budget** recorded
   for binary black holes, so the added floor is unquantified here.
5. **The monolithic neural network family has no error bound.** Its accuracy is
   measured, not controlled.
6. **The GW190521 agreement is with one prior published analysis**, not with a survey.

## Failure modes

1. **Reading a good exotic-compact-object fit as evidence against a black hole.** It
   shows the data are consistent with the model, which both models achieve.
2. **Quoting `1e-3` as sufficient without an SNR.** It is adequate to `SNR 32`.
3. **Comparing the surrogate mismatch to a black hole model's mismatch** without noting the
   two are measured against different, unequally validated simulation sets.
4. **Carrying a head-on result to an inspiralling system.** There is no inspiral in the
   training data.
5. **Treating the monolithic and two-stage models as interchangeable.** Only the two-stage
   one decomposes into a controlled representation plus an uncontrolled fit.
6. **Assuming the method transfers to unequal masses at the same cost.** `L24` say
   otherwise, and the dimension counting explains why.
7. **Forgetting that `psi_4` is not strain** when comparing against a strain-domain model.
8. **Assuming the exotic model's training set covers its own parameter box as well as a
   black hole catalogue covers its own.** Neither claim is established here.

## Boundary of this source

Taken from `L24`: the two model architectures, the reported mismatch, and the inference
demonstration. Not used: the Proca star physics itself, the dimensional reduction
algorithm's specifics, the neural network architectures, and the detailed GW190521
posteriors.

## Source

Luna, R., Llorens-Monteagudo, M., Lorenzo-Medina, A., Calderon Bustillo, J.,
Sanchis-Gual, N. *et al.* (2024). "Numerical relativity surrogate models for exotic compact
objects: the case of head-on mergers of equal-mass Proca stars." *Physical Review D* **110**,
024004. arXiv:2404.01395v2. Open access preprint.

Accuracy criteria are from `waveform_accuracy_requirements.md`, sourced there to
arXiv:2311.01300. The dimension counting is
`the_dimensionality_wall_in_surrogate_training.md`.

Software: `skills/software/gwsurrogate/` and `skills/software/BHPTNRSurrogate/` build
black hole surrogates by the two-stage architecture described here. No package under
`skills/software/` carries an exotic compact object surrogate.
