---
id: end-to-end-population-inference
title: Skipping the per-event posterior removes the Monte Carlo noise that the denominator introduces
layer: 12_machine_learning
version: 0.1.0
maturity: provisional
primary_source: Leyde et al. (2026), arXiv:2605.11274
source_equations: []
requires:
  - hierarchical-population-inference
  - neural-posterior-estimation-in-practice
used_by: []
checks:
  - scripts/check_dingo.py
---

## Purpose

`skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md` is titled "The
denominator is the whole problem", and the problem it names is that population inference
combines per-event posteriors through integrals estimated by Monte Carlo, so the estimator
carries sampling noise that grows with catalogue size. **`DINGO-Pop` removes the per-event
step entirely.** This file is what that changes and what it does not.

## The structural move

Traditional hierarchical inference is two stages: infer each event's parameters, then
combine. `LGD` collapse them. Each event's strain is **embedded into low-dimensional
tokens**, the tokens are combined by a transformer trained on **simulated catalogues
subject to selection effects**, and the output is a population posterior.

Three consequences, and they are of different kinds:

| | |
|---|---|
| **1** | population inference **without per-event Monte Carlo sampling noise** |
| **2** | amortization across variable catalogue sizes with one network, `25` to `1000` events |
| **3** | end-to-end inference in **about one second** |

**The first is the structural one.** The Monte Carlo noise in hierarchical inference does
not come from a lack of computing time; it comes from representing each event's posterior
by a finite sample set and then integrating against it. A method that never forms the
per-event posterior never incurs it.

## Selection effects move rather than vanish

The denominator that layer 07 identifies is the selection function: the probability that a
system with given parameters would have been detected. **`DINGO-Pop` does not solve it, it
relocates it.** The network is trained on simulated catalogues "subject to selection
effects", so the selection function is baked into the training distribution.

**That is exactly the pattern of [[amortized-inference-and-the-training-prior]]**: what
was an explicit integral becomes an implicit property of the simulator. It is now exact
under the simulator and untestable against anything else, where before it was approximate
and inspectable. Which is preferable depends on whether the simulator's selection model is
better than the Monte Carlo estimate of it, and `LGD` do not answer that.

## What the speed makes possible

`LGD` are direct about the application: avoiding per-event analyses "that can take hours to
days" enables "new classes of large-scale injection studies", and they use it to examine
how spectral-siren Hubble constant uncertainties scale with catalogue size.

**That is the right use of amortization.** A single population analysis was not the
bottleneck; a study requiring thousands of simulated catalogues, each needing per-event
inference, was impossible. `skills/knowledge/06_propagation_and_cosmology/references/sources.md`
records `H_0` estimators as still needed, and `skills/knowledge/11_multimessenger/` records that
the distance-inclination degeneracy dominates their error budget; a method that can run
the forecast at scale is what turns those into quantitative questions.

## Calibration is the claim to check

`LGD` report "well-calibrated posteriors consistent with traditional methods". For a
population method that is the load-bearing claim, and
`skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md` gives the
test: a percentile-percentile test over many simulated catalogues, which is precisely what
the speed makes affordable. **The method's own speed is what makes its validation
possible**, which is a pleasant circularity and also means the validation is only as good
as the simulator both stages share.

## Inputs and output

Input: strain data for every event in a catalogue. Output: a population posterior.
**There is no per-event posterior**, so nothing intermediate can be inspected, reused for
a different population model, or combined with an external catalogue. That is the price of
collapsing the two stages, and it is not small: per-event posteriors are the data product
the field actually shares.

## Assumptions and domain of validity

Catalogue sizes `25` to `1000`, and the population and selection models the training
catalogues were drawn from. A different population model is a different network, which is
the same constraint as everywhere in this layer. The comparison against traditional
methods is on simulated data.

## Conventions

Population parameters are hyperparameters in the sense of layer 07. `LGD` denotes Leyde,
Green, Dax et al.

## Failure modes

1. **Reading this as solving the selection function.** It relocates it into the simulator,
   where it is exact and untestable rather than approximate and inspectable.
2. **Expecting per-event posteriors as a by-product.** There are none, and they are what
   the field shares.
3. **Applying the network to a different population model.** It was trained on one.
4. **Assuming a catalogue outside `25` to `1000` events works.** The amortization range is
   stated.
5. **Treating "consistent with traditional methods" as validation against truth.** Both
   use the same simulator for selection.
6. **Ignoring that the Monte Carlo noise removed was a real limitation.** Layer 07 records
   it as the whole problem, and this does remove that part of it.
7. **Assuming the `H_0` forecast is a measurement.** It is an injection study, which is
   what the speed enables and what it is presented as.

## Boundary of this source

`LGD` build the framework and validate it against traditional methods on simulations.
**They do not observe that the selection function has been relocated rather than solved,
nor that the same speed is what makes the calibration test affordable**; both are set out
here. The paper does not treat real catalogues, the loss of shareable per-event posteriors,
or how the network behaves when the true population lies outside the training
distribution.

## Source

Leyde, K., Green, S. R., Dax, M., Mould, M., Fabbri, C. M. and Gair, J. (2026).
"End-to-End Population Inference from Gravitational-Wave Strain using Transformers."
arXiv:2605.11274v1. **Open access.** See `references/sources.md`.
