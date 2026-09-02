---
id: faster-high-accuracy-waveforms
title: Accuracy and speed are the same budget, and LISA needs three more orders of magnitude of each
domain: waveform_modelling
version: 0.1.0
status: open
maturity: established-open-problem
origin_type: white-paper
statement_strength: community-consensus
question: Can a model be made a thousand times more accurate and remain fast enough to evaluate millions of times, when the standard accelerations trade one against the other?
requires: [empirical-interpolation-and-reduced-order-quadrature, reduced-basis-and-the-greedy-algorithm, multibanding-and-the-phase-curvature, lisa-waveform-accuracy-gap, lisa-analysis-regime]
possible_routes: [reduced order quadrature, GPU evaluation, multibanding, surrogate compression, likelihood-free inference that removes the waveform from the inner loop]
software: [gwsurrogate, pyseobnr, lalsuite, cogwheel, FastEMRIWaveforms, jax-nrsur7dq4-nn]
sources: [arXiv:2311.01300]
checks: scripts/check_speed_budget.py
---

## Question

**Every acceleration in use buys speed by discarding accuracy. What buys both?**

## Why it matters

The two requirements are usually discussed by different people.
[[lisa-waveform-accuracy-gap]] asks for `1000` times lower mismatch;
[[lisa-analysis-regime]] asks for a global fit over tens of thousands of sources.
**They are one constraint, because every technique that delivers the second is a
controlled sacrifice of the first.**

## The size of the gap

**Start with the inference cost.** A stochastic sampler needs of order `1e6` likelihood
evaluations for one source. At `0.1` s per waveform: **[verified]**

| sources | evaluations | wall time at `0.1` s |
|---|---|---|
| `1` EMRI | `1e6` | `1.2` days |
| `1` MBHB, `1e7` evaluations | `1e7` | `11.6` days |
| **the global fit, `3e4` binaries** | `>= 3e10` | **`95` years** |

**[verified]** as arithmetic. The last row is not a schedule, it is a proof that the
global fit is not a sampling problem solved by waiting, and it is why
[[lisa-analysis-regime]] treats source confusion as structural.

**Now the collision.** Each of the standard accelerations has an accuracy cost that is
explicit in its own construction:

| Technique | Buys | Accuracy cost |
|---|---|---|
| Reduced order quadrature | `1e2` to `1e3` | Basis truncation error, an added mismatch floor |
| [[multibanding-and-the-phase-curvature]] | `1e1` to `1e2` | Interpolation between coarse frequency nodes |
| Surrogate interpolation | `1e3` to `1e5` | Parameter-space fit error, see [[the-dimensionality-wall-in-surrogate-training]] |
| GPU evaluation | `1e2` to `1e3` | **None** |

**Only the last row is free, and it is the smallest factor.** Everything else on the list
adds an error term to a budget that [[lisa-waveform-accuracy-gap]] says is already `1000`
times overspent.

**The saving grace is where the errors sit.** [[reduced-basis-and-the-greedy-algorithm]]
establishes that the basis converges **exponentially** with basis size, while the training
data needed to fit parameter dependence grows with dimension. **So the accuracy cost of
compression along the frequency direction can be made negligible cheaply, and the accuracy
cost of interpolation across parameters cannot.** That distinction is the actionable
content here: **compress the waveform, do not interpolate the physics.**

## What is missing

1. **An error budget that includes the accelerations.** Papers quote a model's mismatch
   and separately quote a speedup. The mismatch of the *accelerated* model, as actually
   used in inference, is rarely stated.
2. **A global fit that is not a sampling problem.** The `95` years above.
3. **Accelerations that do not touch the waveform.** The one structural escape is to
   remove the waveform from the inner loop entirely, which is what
   `skills/knowledge/12_machine_learning/` describes: an amortised posterior evaluates in
   milliseconds because the waveform cost is paid once during training. That moves the
   accuracy question into the training distribution rather than removing it, which
   [[amortized-inference-and-the-training-prior]] is precisely about.

## Possible routes

- **GPU evaluation**, the only exact acceleration, and the smallest.
- **Reduced order quadrature with a demonstrated basis error** below the model error, which
  is achievable because the convergence is exponential and is usually not demonstrated.
- **Amortised inference**, trading online cost for offline cost and a prior.
- **Hierarchical global fit** that never samples the full joint space.

## How you would know you succeeded

A waveform evaluated in under `1` ms whose mismatch against the unaccelerated model,
**measured**, is below the unaccelerated model's own error. The comparison that matters is
against the model you replaced, at the settings you will run.

## Epistemic status

The speed requirement, the statement that GPU acceleration currently provides `1e2` to
`1e3`, and the identification of acceleration for high-dimensional parameter spaces as a
future challenge are the white paper's [**community-consensus**]. **The wall-time table,
the `95` years, the classification of accelerations by whether their accuracy cost is
exponentially or polynomially controlled, and the resulting rule to compress the waveform
rather than interpolate the physics are derived here.** The `0.1` s per waveform and the
evaluation counts are stated assumptions so the conclusion can be rescaled.

## Sources

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. **Open access.**
Sec. 3.3, Sec. 5.1.5.
