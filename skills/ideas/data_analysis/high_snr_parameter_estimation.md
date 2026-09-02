---
id: high-snr-parameter-estimation
title: At signal-to-noise ratio one thousand the waveform must be numerically reproducible to five parts in ten million, before any physics is checked
domain: data_analysis
version: 0.1.0
status: open
maturity: emerging
origin_type: agent-derived
statement_strength: agent-generated-hypothesis
question: What breaks in an inference pipeline at signal-to-noise ratio one thousand that does not break at twenty-five, setting aside the accuracy of the physics?
requires: [bayesian-parameter-estimation-and-the-fisher-matrix, posterior-sampling-and-calibration, matched-filtering-optimality, waveform-systematics-at-high-snr, mismatch-in-practice, degeneracy-removing-coordinates-and-folding]
possible_routes: [numerical reproducibility budgets for waveform generators, higher precision in the likelihood, reparameterisation along degeneracies, exact rather than interpolated model evaluation]
software: [bilby, cogwheel, pycbc, lalsuite, gwfast]
sources: [arXiv:2311.01300, arXiv:2306.13745]
checks: scripts/check_high_snr.py
---

## Question

**Ignore whether the model is right. Does the machinery around it still work at
`rho = 1000`?**

## Why it matters

[[waveform-systematics-at-high-snr]] covers the physics error. **This file is about
everything else**, and the reason to separate them is that the non-physics failures are
cheap to fix and are not being looked for, because the physics failure is larger and
absorbs the attention.

## The size of the gap

**The controlling number is the likelihood's dynamic range.** At the peak,
`log L ~ rho^2/2`, while the difference between the peak and a point one standard
deviation away is `1/2`. So the sampler must resolve a difference of `0.5` inside a
quantity of size `rho^2/2`: **[verified]**

| `rho` | `log L` at peak | relative precision needed |
|---|---|---|
| `25` | `313` | `1.6e-3` |
| `100` | `5.0e3` | `1.0e-4` |
| **`1000`** | **`5.0e5`** | **`1.0e-6`** |

Now push that back onto the waveform. A model whose output carries a relative amplitude
error `eps` of **numerical**, not physical, origin, from interpolation, from a
transform, from accumulated roundoff, shifts the log-likelihood by about `rho^2 eps`.
Requiring that to stay below `1/2` gives

```
eps  <  1 / (2 rho^2)
```

**[verified]**, which is `8e-4` at `rho = 25` and **`5e-7` at `rho = 1000`**.

**That is a demand on numerical reproducibility, not on physics.** It says a waveform
generator must return the same number to five parts in ten million when called twice with
neighbouring parameters, and it applies to a model that is physically perfect. **It is
the same functional form as the accuracy requirement, `1/(2 rho^2)`, arrived at from
floating-point behaviour rather than from gravity**, which is why it has gone unnoticed:
it looks like the requirement everyone already knows and it is a different requirement
about a different thing.

**Where it bites.** Interpolation between surrogate nodes, spline evaluation of a
frequency series, and the discrete-grid effects that
[[mismatch-in-practice]] measures as a `1.7e-3` floor in `pycbc.filter.match` are all at
or above `5e-7`. **The tooling floor established in layer 07 is three orders of magnitude
above this requirement**, which is direct evidence that nobody has been operating in a
regime where it mattered.

## The thing that gets easier

**The Fisher approximation improves.** Its validity requires the waveform to be linear in
the parameters over the width of the posterior, and that width goes as `1/rho`.
**[verified]** So the linear-signal approximation is better at `rho = 1000` than at
`rho = 25`, by a factor of `40` in the size of the region over which linearity is needed.
That is worth stating because the opposite is often assumed.

**Priors also matter less**, for the same reason. The likelihood contributes `rho^2` and
the prior contributes `O(1)`.

## What does not improve

**Degeneracies.** A direction in which the waveform genuinely does not change is
degenerate at every signal-to-noise ratio, and `rho` does not resolve it. The
distance-inclination degeneracy of
`skills/knowledge/11_multimessenger/the_distance_inclination_degeneracy_and_alert_vetting.md`
is the standard example, and [[degeneracy-removing-coordinates-and-folding]] is the
standard response. **In a `1e6`-fold narrower posterior, a degenerate direction is a
correspondingly more extreme ridge**, and sampling along a ridge whose aspect ratio has
grown by `40` is harder, not easier.

## What is missing

1. **Reproducibility budgets for waveform generators.** No production model states the
   numerical precision of its own output as distinct from its physical accuracy.
2. **A likelihood implementation validated at `rho = 1000`.** Injection studies at that
   loudness are rare, and the ones that exist are testing the physics.
3. **Samplers demonstrated on posteriors with aspect ratios of `1e4` or more.**

## Possible routes

- **State a reproducibility budget** alongside every model's accuracy claim. Cheap, and it
  makes the problem visible.
- **Evaluate exactly rather than interpolating** in the directions that matter, accepting
  the cost, since [[faster-high-accuracy-waveforms]] shows interpolation is where the
  accuracy cost of speed lives.
- **Reparameterise along the degenerate directions**, which is the only response that
  scales with `rho`.

## How you would know you succeeded

An end-to-end injection at `rho = 1000` with a physically exact model, recovering every
parameter within its stated uncertainty, and a demonstration that halving the waveform
generator's internal tolerance does not move the posterior. The second half is the test
this file exists to propose.

## Epistemic status

That parameter estimation must work for sources up to signal-to-noise ratios of several
thousand is stated by both white papers [**community-consensus**]. **The dynamic-range
argument, the `eps < 1/(2 rho^2)` reproducibility requirement and its value of `5e-7`, the
observation that it coincides in form with the accuracy requirement while being a
different statement, the improvement of the Fisher approximation with `rho`, and the
growth of degenerate aspect ratios are all derived here**
[**agent-generated-hypothesis**]. The `rho^2 eps` sensitivity of the log-likelihood
assumes the numerical error is coherent across the band; incoherent error would enter as
a root and the requirement would relax by `sqrt(N_bins)`.

## Sources

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. **Open access.**
Sec. 3.2.

Evans, M. *et al.* (2023). arXiv:2306.13745. **Open access.**
