---
id: global-fit-problem
title: The global fit is a quarter of a million parameters whose dimension is not known in advance
domain: data_analysis
version: 0.1.0
status: open
maturity: established-open-problem
origin_type: white-paper
statement_strength: community-consensus
question: How is a posterior sampled over tens of thousands of overlapping sources when the number of sources is itself unknown and is one of the parameters?
requires: [lisa-analysis-regime, posterior-sampling-and-calibration, bayesian-parameter-estimation-and-the-fisher-matrix, faster-high-accuracy-waveforms, stochastic-background-detection]
possible_routes: [trans-dimensional sampling, iterative subtract and refit, blocked Gibbs over source types, machine-learned proposals, hierarchical decomposition by frequency]
software: [bilby, cogwheel]
sources: [arXiv:2311.01300]
checks: scripts/check_global_fit.py
---

## Question

**Every LISA source is in the data at once, all the time. How is that a posterior?**

## Why it matters

There is no LISA analysis that is not this analysis. **A single galactic binary's
parameters cannot be quoted without the other thirty thousand**, because the residual
after subtracting the wrong number of sources is not noise, and
[[lisa-analysis-regime]] establishes that below about `3` mHz the galaxy is louder than
the instrument.

## The size of the gap

**Count the parameters.** **[verified]**

| Component | number | parameters each | total |
|---|---|---|---|
| Resolvable galactic binaries | `3e4` | `8` | `2.4e5` |
| Massive black hole binaries | `~10` | `11` | `110` |
| EMRIs | `~10` | `14` | `140` |
| Stochastic background and noise | | `~10` | `10` |
| **Total** | | | **`~2.4e5`** |

Set that against current practice. **A ground-based compact binary posterior has `15`
parameters, so the global fit is larger by a factor of `1.6e4`** **[verified]**. That is
not a difference of degree in a way any sampler survives: the volume of a parameter space
grows exponentially in its dimension, and no method in routine use scales past a few
hundred.

**And the dimension is itself unknown.** The number of resolvable binaries depends on how
many can be separated, which depends on the fit. **So the posterior is over a space whose
dimension is a random variable**, which rules out every fixed-dimension sampler outright,
not as a matter of cost but of definition.

**The cost, if it were a sampling problem.** [[faster-high-accuracy-waveforms]] derives
`95` years of serial waveform evaluation for `3e4` sources at `1e6` evaluations each.
**That figure is not the obstacle**; three orders of magnitude of speedup reduces it to
about a month. **The dimension and its variability are the obstacle**, and they do not
respond to speed at all. That distinction is worth making, because effort spent on
waveform speed is often justified by the global fit and does not address it.

## What is established

- [[lisa-analysis-regime]]: why sources overlap, and why the galaxy is a noise source
  rather than a set of signals below a few mHz.
- [[stochastic-background-detection]]: the background enters the noise covariance, not the
  signal model, so it must be fitted jointly with everything that is subtracted.
- [[posterior-sampling-and-calibration]]: what it would take to believe the result.

## What is missing

1. **A demonstrated trans-dimensional sampler at this scale.** Reversible-jump methods
   handle unknown dimension and are not known to mix at `1e5` parameters.
2. **A convergence diagnostic.** At `15` parameters, convergence is assessed by standard
   tests. **At `2.4e5` there is no accepted test**, and a global fit that has not converged
   is indistinguishable from one that has by any statistic currently reported.
3. **A treatment of the unresolved population.** Sources below the resolution threshold
   form a foreground that must be modelled as noise, and **the threshold moves as the fit
   improves**, so the split between signal and noise is itself part of the inference.

Item 3 is the structural difficulty. **The boundary between what is subtracted and what is
noise is not fixed by the instrument. It is an output of the analysis.**

## Possible routes

| Route | What it must overcome |
|---|---|
| Trans-dimensional sampling | Mixing at `1e5` parameters |
| Iterative subtract and refit | Convergence is not guaranteed, and errors from early passes propagate |
| Blocked Gibbs over source types | Correlations between blocks, which are exactly the confusion being resolved |
| Machine-learned proposals | Needs training data that is the thing being computed |
| Frequency-domain decomposition | Sources are narrowband, so blocks are nearly independent, and only nearly |

**The last row is the most promising and the least explored.** A galactic binary occupies
a handful of frequency bins, so most pairs of sources are genuinely independent, and the
`2.4e5`-dimensional problem is nearly block diagonal. **The question is how nearly**, and
that is answerable with the existing simulated data sets.

## How you would know you succeeded

Recovery of a simulated data set containing an unknown number of sources, with the
recovered number consistent with the truth, per-source posteriors calibrated, and a
convergence statement that is not merely a chain length.

## Epistemic status

The global fit, source confusion and their centrality are the white paper's
[**community-consensus**]. **The parameter count, the factor `1.6e4` against ground-based
practice, the separation of the cost obstacle from the dimension obstacle, and the
observation that near block diagonality in frequency is the unexploited structure are
derived here**; the last is [**agent-generated-hypothesis**].

## Sources

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. **Open access.**
Sec. 3.1, Sec. 2.4.3.
