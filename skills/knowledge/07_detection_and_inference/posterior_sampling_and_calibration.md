---
id: posterior-sampling-and-calibration
title: How to know a posterior is right, and the one factor that limits model selection
layer: 07_detection_and_inference
version: 0.1.0
maturity: provisional
primary_source: arXiv:1409.7215
source_equations: []
requires:
  - bayesian-parameter-estimation-and-the-fisher-matrix
used_by:
  - degeneracy-removing-coordinates-and-folding
checks:
  - scripts/check_sampling.py
---

## Purpose

A posterior from `bayesian_parameter_estimation_and_the_fisher_matrix.md` is in practice a set
of samples from a stochastic algorithm in 15 dimensions. Their reliability is assessed by
agreement between independent samplers and by P-P calibration, and Bayes factors below about
`e` are not trustworthy with the samplers of `Veitch`.

## The parameter space

A quasi-circular binary black hole has 15 parameters: two masses, two spin
vectors, distance, inclination, sky position (two), polarization, coalescence time
and phase. `LALInference` samples all 15 for generic spins, and `Veitch` demonstrates
consistency across three independent samplers on the same data.

Agreement between independent samplers is the practical convergence test, because
none of them has a usable internal error estimate. A single sampler's output carries
no evidence that it converged.

## Two families, and what each gives you

| | mechanism | evidence |
|---|---|---|
| **MCMC** | Metropolis-Hastings, parallel tempering across a temperature ladder | only via thermodynamic integration in post-processing |
| **Nested sampling** | evolve live points inward through likelihood contours | directly, as a by-product |

Nested sampling computes the evidence `Z` natively; MCMC does not. If model
selection is the goal, that difference decides the algorithm.

`Bilby` (Ashton et al.) wraps both behind one interface and adds hierarchical
population modelling, covered in `hierarchical_population_inference.md`.
`EvdM` names it, and it is mapped in `skills/software/bilby/`.

## The calibration test, and what it actually proves

`Veitch` validates posteriors as follows. Draw a large set of
signals from the prior, analyse each, and record for every parameter the credible
level at which the true value falls. For calibrated posteriors those levels are
uniformly distributed: the truth lands inside the 10% credible interval 10% of the
time. Plotting the cumulative distribution gives the **P-P plot**, and it should be
diagonal.

All three `LALInference` samplers pass, with a Kolmogorov-Smirnov test, on all
parameters. Simulation reproduces this: analysing signals drawn from the prior
gives a diagonal P-P plot within sampling error.

The test has a hypothesis. `Veitch` states it:
calibration holds *"in the ideal case that our noise and waveform model matches the
signal and noise in the data, and our prior distribution matches the set of signals
in the simulations."*

When the signals are drawn from a distribution
different from the analysis prior, the P-P plot departs from the diagonal by far
more than sampling error. A P-P plot tests the sampler against its own prior. It
cannot detect a prior that disagrees with nature, and it says nothing about
waveform systematics, because both the injection and the recovery use the same model.
A passing P-P plot validates the code, not the answer.

## Evidence is far less reliable than the posterior

`Veitch` reports a systematic disagreement between evidence estimators even when
their posteriors agree well: `BAMBI` returns higher evidence than nested sampling
by about a factor of `e`.

A Bayes factor smaller than about `e` therefore cannot be trusted to distinguish two models with these
tools. As a threshold in log-evidence this is `1`, which on the Jeffreys scale is
the whole of the "not worth more than a bare mention" band and part of the next one.
A run adequate for parameter estimation may be useless for model selection.

Checked in `scripts/check_sampling.py`: `check_pp_plot_is_diagonal_with_a_matched_prior`,
`check_pp_plot_fails_with_a_mismatched_prior`, `check_calibration_is_blind_to_waveform_error`,
`check_evidence_floor_from_the_reported_discrepancy`.

## Cost

Profiling shows waveform generation dominates, specifically evaluating the phase
at each frequency, with the likelihood inner product cheap once the template exists.
Reduced-order models, surrogate waveforms, relative binning and heterodyning all attack
this bottleneck, and none of them touches the sampler. Cost depends on the waveform family
and the dimensionality, so aligned-spin analyses are far cheaper than generic-spin ones.

## Assumptions and domain of validity

1. **Stationary Gaussian noise**, inherited from `matched_filtering_optimality.md`.
2. **The waveform model is exact.** Calibration tests inject and recover with the
   same model, so they are blind to systematics by construction.
3. **The prior used for injections equals the analysis prior.** This is the
   hypothesis of the calibration test.
4. **`e` is a reported discrepancy for the tools of that paper**, not a theorem.
   Modern samplers may do better; evidence still converges more slowly than the posterior.
5. **Sampler agreement is necessary, not sufficient.** Two samplers can share a
   failure mode, as `degeneracy_removing_coordinates_and_folding.md` shows for
   multimodality.

## Failure modes

1. **Trusting a single sampler run.** There is no internal convergence guarantee;
   compare independent algorithms.
2. **Reading a passing P-P plot as validating the waveform.** Injection and recovery share the model.
3. **Reading a passing P-P plot as validating the prior against nature.** It tests
   self-consistency only.
4. **Quoting a Bayes factor of 2 as evidence for a model.** That is below the
   reported systematic floor.
5. **Using an MCMC run for model selection** without thermodynamic integration.
6. **Optimizing the sampler when the waveform dominates the cost.**
7. **Assuming 15 dimensions is merely slow.** It is also where multimodality hides;
   see `degeneracy_removing_coordinates_and_folding.md`.

## Boundary of this source

`Veitch` documents the algorithms, the validation and the cost, and `Ashton` documents
an interface and a population example. Neither derives the samplers' convergence
properties, treats waveform systematics, addresses non-Gaussian noise, or analyses
why multimodality arises. The evidence discrepancy is reported and not explained.

## Source

Veitch, J. *et al.* (2015). "Robust parameter estimation for compact binaries with
ground-based gravitational-wave observations using the LALInference software
library." *Phys. Rev. D* **91**, 042003. arXiv:1409.7215. Open access.

Ashton, G. *et al.* (2019). "Bilby: A user-friendly Bayesian inference library for
gravitational-wave astronomy." *ApJS* **241**, 27. arXiv:1811.02042. Open access.
