---
id: amortized-inference-and-the-training-prior
title: The training distribution is the prior, and importance sampling buys it back at the cost of being likelihood-free
layer: 12_machine_learning
version: 0.1.0
maturity: provisional
primary_source: Cuoco, Cavaglia, Heng, Keitel & Messenger (2024), arXiv:2412.15046
source_equations: []
requires:
  - neural-posterior-estimation-and-js-divergence
  - bayesian-parameter-estimation-and-the-fisher-matrix
used_by: []
checks:
  - scripts/check_neural_posteriors.py
---

## Purpose

Amortized inference trains once and evaluates in a second, which is the entire reason
to want it. **What is paid for that is usually described as "the network must be
retrained if assumptions change", which understates the situation: the training
distribution is not an initialization, it is the prior and the noise model, and it is
frozen into the weights.** This file states what is frozen, quantifies how fast
importance sampling stops being able to correct it, and names the property that is
given up when the correction is applied.

## What is frozen at training time

A neural posterior estimator is trained on pairs `(theta, d)` with `theta` drawn from a
prior and `d` simulated under a noise model. At evaluation it returns
`q(theta | d)`, an approximation to the posterior **under exactly those two choices**.
Frozen into the weights:

| Frozen | Consequence of changing it |
|---|---|
| the parameter prior | retrain, or reweight and pay the cost below |
| the noise power spectral density | retrain; a network trained on O3 noise is not an O4 network |
| the detector network and its duty cycle | retrain |
| the waveform model | retrain, and the systematic is now untestable by model swapping |
| the segment length and sample rate | fixed by the architecture |

`CCHKM` Sec. 8.2 states the first two for Vitamin. The point generalizes: **anything
that entered the simulator entered the prior.**

## Importance sampling, and how fast it fails

The correction is standard. Draw `N` samples from the network's proposal `q`, weight by
`w = p / q` against the target `p`, and the weighted samples represent `p`. The cost is
the effective sample size

```
ESS  =  ( Sum w )^2 / Sum w^2
```

For a unit-variance Gaussian target displaced by `d` standard deviations from a
unit-variance proposal, `w = exp(d s - d^2 / 2)` with `s ~ N(0, 1)`, and
`E[w] = 1`, `E[w^2] = exp(d^2)`, so

```
ESS / N  =  exp( - d^2 )
```

**[verified]** analytically and by simulation:

| Proposal displaced by | `ESS / N` | Draws needed for `1000` effective |
|---|---|---|
| `0.5 sigma` | `0.78` | `1.3e3` |
| `1.0 sigma` | `0.37` | `2.7e3` |
| `2.0 sigma` | `0.018` | `5.5e4` |
| `3.0 sigma` | `1.2e-4` | `8.1e6` |

**The failure is Gaussian in the displacement, not linear.** A proposal that is right to
within half a width costs nothing. One that is off by three widths costs four orders of
magnitude. This is why the reported divergences matter: a flow at `0.09 sigma`
(`neural_posterior_estimation_and_js_divergence.md`) is a proposal that importance
sampling can fix essentially for free, and one at `3 sigma` is not.

**In one direction the diagnostic itself fails.** The empirical `ESS` estimated from
the same samples is `16` times too optimistic at `d = 3` **[verified]**, because once
the weights are dominated by a handful of draws, the estimator of their spread is
dominated by the same handful. A small measured `ESS` is trustworthy; a moderate one
computed from a heavy-tailed weight set is not.

## The trade that is actually being made

`CCHKM` Sec. 8.2 records that importance sampling reduces the likelihood evaluations
from `O(1e6)` for nested sampling to `O(1e3)`, a factor of `1000`, at a cost of minutes.
That is a genuine and large gain. **But it requires an explicit likelihood, therefore an
explicit noise model**, and the review states the consequence plainly: the method "can no
longer be classified as likelihood-free inference."

**This closes a circle.** Simulation-based inference was adopted because realistic
detector noise is hard to write down. The importance-sampled version restores accuracy
by writing it down again, which means the resulting posterior is once more conditioned
on Gaussian noise and inherits the failure mode that made glitch mitigation necessary in
the first place. What survives is the speed, not the freedom from a noise model.

## Inputs and output

Input: a trained flow, a data segment, and, for the corrected version, an explicit
likelihood. Output: posterior samples, plus a weight per sample and an `ESS` that must
be reported. **An amortized posterior quoted without an `ESS` or an equivalent
calibration statement is an unvalidated posterior.**

## Assumptions and domain of validity

The `exp(-d^2)` law is for unit-variance Gaussians differing in location. Real prior
changes also change widths and boundaries, and a proposal narrower than the target is
far worse than the law suggests, since the weights then have unbounded variance. The
law is a floor on the damage, not an estimate of it.

## Conventions

`q` is the proposal, `p` the target, `d` a displacement in units of the posterior
standard deviation. `ESS` is Kish's effective sample size.

## Failure modes

1. **Evaluating outside the training space.** The network returns a confident posterior
   for a signal whose parameters were never sampled. There is no internal signal that
   this has happened; the flow is a smooth function and extrapolates silently.
2. **Reweighting to a wider prior.** Weights acquire unbounded variance when the target
   has support the proposal does not. The `ESS` can look acceptable while the answer is
   controlled by one draw.
3. **Trusting a moderate `ESS`.** See above: overestimated by `16` times at `3 sigma`
   displacement. Check the maximum single weight as a fraction of the total.
4. **Changing the power spectral density between training and deployment.** The noise
   model is part of the prior. A network trained on one observing run's noise is not
   calibrated on another's, and this will not show up as an obviously wrong posterior.
5. **Reporting speed without training cost.** Amortization is only a gain above a
   break-even number of events. Below it, nested sampling is cheaper end to end.
6. **Calling the importance-sampled version likelihood-free.** It is not, and the
   review says so.
7. **Assuming glitches are handled.** The likelihood-free version could in principle
   learn a glitch distribution, but only if glitches were in the training data. The
   importance-sampled version assumes Gaussian noise explicitly, so a glitch overlapping
   the signal biases it exactly as it biases nested sampling.
8. **Treating a per-event divergence as a validation of the network.** It validates one
   evaluation. Coverage across the prior needs a percentile-percentile test over many
   events; see `skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md`.

## Boundary of this source

`CCHKM` states the retraining requirement, the likelihood-evaluation counts, and the
loss of the likelihood-free property. **It gives no quantitative statement of how far a
proposal may drift before importance sampling fails**, does not mention the effective
sample size, and does not discuss the bias of the `ESS` estimator. Those are derived
here. The review also does not treat the break-even event count for amortization, nor
what a network should do when it detects out-of-distribution input.

## Source

Cuoco, E., Cavaglia, M., Heng, I. S., Keitel, D. and Messenger, C. (2024).
"Applications of machine learning in gravitational wave research with current
interferometric detectors." arXiv:2412.15046v1. Sec. 3.6 and Sec. 8.2, reporting
Gabbard et al. (2022) and Dax et al. (2021, 2023). **Open access.** See
`references/sources.md`.
