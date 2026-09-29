---
id: surrogates-and-the-numerical-relativity-error-floor
title: A surrogate at the simulation error floor cannot be improved by modelling, only by simulating
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Blackman et al. (2015), arXiv:1502.07758; Varma et al. (2019), arXiv:1905.09300
source_equations: []
requires:
  - reduced-basis-and-the-greedy-algorithm
  - modelling-approach-domains
used_by:
  - the-dimensionality-wall-in-surrogate-training
  - hybridisation-and-the-length-of-a-simulation
  - the-parametric-fit-is-the-remaining-free-choice
  - surrogates-for-exotic-compact-objects
checks:
  - scripts/check_surrogates.py
---

## Purpose

Surrogates built with [[reduced-basis-and-the-greedy-algorithm]] and
[[empirical-interpolation-and-reduced-order-quadrature]] now reach the numerical-relativity
truncation error (`~1e-4`); at that floor only better simulations improve them.

Unlike effective-one-body and phenomenological models, surrogates do not approximate the
physics; they interpolate solutions of it.

## The claim every surrogate paper makes

`BFG` state it first, for the earliest numerical-relativity surrogate: the model
"predicts NR waveforms not used for the surrogate's training with errors nearly as small
as the numerical error of the NR code". `BFS` repeat it for the first 7-dimensional
model: "the largest NRSur7dq2 errors [are] comparable to the largest errors in the
numerical relativity simulations".

This is a claim about saturation. A model whose error equals its training data's error
has extracted everything the data contains, and no improvement in the interpolation can
help it; the next digit has to come from better simulations.

## Putting it against the actual simulation error

`skills/knowledge/10_numerical_relativity/catalogue_error_budgets.md` gives the SXS truncation
mismatch as `~1e-4`. Against the surrogate accuracies:

| Model | mismatch | against `1e-4` |
|---|---|---|
| `NRSur4d2s` (2017) | `~1e-3` | `10x` above |
| `NRHybSur3dq8` (2019) | `<~ 3e-4` | `3x` above |
| `NRSurE_q4NoSpin_22` (2025), median | `2e-5` | `5x` below |
| `NRSurE_q4NoSpin_22` (2025), max | `5e-4` | `5x` above |

The newest eccentric surrogate straddles the numerical-relativity error floor: its
median sits below the catalogue-wide truncation figure and its maximum above it. The
interpolation is not the limiting error.

Checked in `scripts/check_surrogates.py`: `check_the_best_surrogates_sit_at_the_simulation_error_floor`.

## Surrogate accuracy below the default match floor

`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md` establishes that
`pycbc.filter.match` has a discrete time-grid floor of `1.7e-3` at default settings.

```
median NRSurE mismatch   2e-5
default match floor      1.7e-3        85 times larger
sub-sample floor         2.3e-5        still above the median
```

A surrogate's quoted accuracy cannot be reproduced with a default `match` call, and for
the best models not even with sub-sample interpolation on. Validating a surrogate
against numerical relativity and getting `1.7e-3` measures the time grid; the same
problem affected the LISA accuracy requirement in [[waveform-accuracy-requirements]].

Checked in `scripts/check_surrogates.py`: `check_the_quoted_accuracies_cannot_be_measured_at_default_settings`.

## What surrogates are, and are not

| | |
|---|---|
| **are** | interpolants of solutions, with no physical approximation of their own |
| **are not** | valid outside the convex hull of their training set, in any degree |

An effective-one-body model outside its calibration region still solves a Hamiltonian;
a Phenom model outside its calibration region still has a post-Newtonian inspiral
([[phenomenological-construction]]). A surrogate outside its training region is a
polynomial fit evaluated at an unconstrained argument, and it fails abruptly. Every
model above states its training box, which is its domain.

The three approaches fail differently, which is the practical reason to run more than
one:

| | inside the calibration set | outside it |
|---|---|---|
| surrogate | best available, at the simulation floor | undefined |
| EOB | very good | degrades towards an exact limit |
| Phenom | very good | ansatz with no physical content |

## The surrogate of a model, not of a simulation

`GPF` build a surrogate of `SEOBNRv4PHM` rather than of numerical relativity. The median
mismatch against the underlying model is `< 1e-3`, which they note is "typically smaller
than the modeling error of `SEOBNRv4PHM` itself", and the surrogate is nearly two orders
of magnitude faster, turning parameter estimation that takes "weeks to months" into
something practical.

A surrogate is a compression, and what it compresses need not be a simulation. The error
it must beat is the error of whatever it interpolates.

## Inputs and output

Input: a training set of waveforms at parameter values chosen greedily, and a parameter
point. Output: a waveform. The training set defines the domain, and `gwsurrogate`
exposes it; a model asked for a point outside will either refuse or extrapolate, and
which it does is a per-model choice to check.

## Assumptions and domain of validity

The accuracy figures are cross-validation mismatches against held-out simulations from
the same catalogue, with the same systematics. They do not bound the error against a
different code, and the catalogue-wide `1e-4` truncation figure is a percentile summary
whose per-simulation values vary. Every number here is quoted with a specific noise
curve and mass range in its source.

## Conventions

Mismatch as elsewhere in this layer. `q = m1/m2 >= 1`. `BFG` denotes Blackman, Field,
Galley et al. (2015); `BFS` Blackman, Field, Scheel et al. (2017, 2018); `VFS` Varma,
Field, Scheel et al.; `GPF` Gadre, Pürrer, Field et al.

## Failure modes

1. **Validating a surrogate with a default `match` call.** The floor is `1.7e-3` and the
   models are one to two orders below it.
2. **Using a surrogate outside its training box.** There is no physics underneath to
   degrade towards, and no warning is raised.
3. **Reading "comparable to NR error" as a modest claim.** It means the model is
   saturated and further modelling effort cannot reduce the error.
4. **Comparing a surrogate's mismatch to an EOB model's without the catalogue.** The
   numbers are not comparable across catalogues.
5. **Assuming a surrogate of a model inherits that model's accuracy against nature.** It
   inherits the model's systematic error entirely and adds its own interpolation error.
6. **Treating the training-set boundary as soft.** It is the convex hull of a finite set
   of points, which is why the models state it precisely.
7. **Expecting a surrogate to extrapolate in a parameter it was not trained on at all.**
   Eccentricity, precession and spin each enter as a dimension, and
   [[the-dimensionality-wall-in-surrogate-training]] explains why they cannot all be added.

## Boundary of this source

These papers build the models and cross-validate them. None compares its accuracy
against a published catalogue error budget, and none notes that the best surrogates now
sit below the default mismatch measurement floor; both are done here by combining
layers 03, 07 and 10. The papers do not treat what a user should do at the training
boundary, nor the systematic error of the simulations themselves, which is in
`skills/knowledge/10_numerical_relativity/catalogue_error_budgets.md`.

## Source

Blackman, J., Field, S. E., Galley, C. R., Szilágyi, B., Scheel, M. A., Tiglio, M. and
Hemberger, D. A. (2015). *Phys. Rev. Lett.* **115**, 121102. arXiv:1502.07758.
Open access.

Varma, V., Field, S. E., Scheel, M. A., Blackman, J., Gerosa, D., Stein, L. C.,
Kidder, L. E. and Pfeiffer, H. P. (2019). "Surrogate models for precessing binary black
hole simulations with unequal masses." arXiv:1905.09300v3. Open access.

Blackman, J. *et al.* (2018). arXiv:1705.07089v3, `NRSur7dq2`. Gadre, B., Pürrer, M.,
Field, S. E., Ossokine, S. and Varma, V. (2024). arXiv:2203.00381v2. Nee, P. J.,
Ravichandran, A., Field, S. E., Islam, T. *et al.* (2025). arXiv:2510.00106v2.
All open access. See `references/sources.md`.
