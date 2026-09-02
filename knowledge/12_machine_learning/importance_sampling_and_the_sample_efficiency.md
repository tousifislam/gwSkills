---
id: importance-sampling-and-the-sample-efficiency
title: Ten percent sample efficiency is a proposal off by one and a half posterior widths
layer: 12_machine_learning
version: 0.1.0
maturity: provisional
primary_source: Dax et al. (2023), arXiv:2210.05686
source_equations: []
requires:
  - amortized-inference-and-the-training-prior
  - neural-posterior-estimation-in-practice
used_by: []
checks:
  - scripts/check_dingo.py
---

## Purpose

[[amortized-inference-and-the-training-prior]] derives `ESS/N = exp(-d^2)` for a proposal
displaced by `d` posterior widths, and notes that `DINGO-IS` reduces likelihood
evaluations from `O(1e6)` to `O(1e3)`. **The primary source reports a median sample
efficiency instead, and that number becomes far more informative once put through the
same law.** This file does that, and shows that the paper's two headline numbers are one
statement rather than two.

## What importance sampling adds

`DGG` list three things, and the order is theirs:

| | |
|---|---|
| **1** | a corrected posterior, free from network inaccuracies |
| **2** | **a performance diagnostic**, the sample efficiency, for identifying failure cases |
| **3** | an unbiased estimate of the Bayesian evidence |

**The second is the one that answers the standing objection to neural inference.**
[[amortized-inference-and-the-training-prior]] failure mode 1 is that a network
evaluating outside its training distribution returns a confident posterior with no
internal signal that anything is wrong. **The sample efficiency is that signal**, and it
is the reason `DGG` can say they "address some of the most frequent criticisms against
deep learning for scientific inference".

## Translating the efficiency

Over `42` binary black hole mergers with `SEOBNRv4PHM` and `IMRPhenomXPHM`, `DGG` report
a **median sample efficiency of about `10 %`**, which they describe as two orders of
magnitude better than standard samplers.

Inverting `ESS/N = exp(-d^2)` **[verified]**:

| | efficiency | proposal offset |
|---|---|---|
| a perfect proposal | `1.0` | `0` |
| **`DINGO-IS` median** | **`0.10`** | **`1.52 sigma`** |
| standard samplers | `0.001` | `2.63 sigma` |

**The `DINGO` proposal is off by about one and a half posterior widths.** That is the
physically meaningful form of "10 percent", and it is a far more useful number: it says
the network gets the posterior's location and scale roughly right and its detailed shape
somewhat wrong, which is exactly what a `1e-3` nat Jensen-Shannon divergence
([[neural-posterior-estimation-and-js-divergence]]) describes from the other side.

**It also sets the cost.** At `10 %` efficiency, `10^4` effective samples need `10^5`
network draws **[verified]**, which at `DINGO`'s evaluation speed is still seconds. At
the samplers' `0.1 %` it would be `10^7`.

## The two headline numbers are one

`DGG` also report a **ten-fold reduction in the statistical uncertainty on the log
evidence**. That is not independent information:

```
sigma_lnZ  ~  1 / sqrt(ESS)
ESS improvement 100x   ->   sigma_lnZ improvement sqrt(100) = 10x
```

**[verified]** exactly. **The evidence gain is the efficiency gain, square-rooted.** A
reader treating them as two separate advantages is double counting, and a reader who
finds them inconsistent in a future paper has found an error.

## What it costs, and the thing it gives up

[[amortized-inference-and-the-training-prior]] records the price: importance sampling
needs an explicit likelihood, therefore an explicit noise model, so the method **stops
being likelihood free**. `DGG` are building a verification layer, not a replacement for
the network, and the layer inherits the Gaussian-noise assumption that simulation-based
inference was partly adopted to avoid.

**The trade is favourable and it is a trade.** A glitch overlapping the signal biases the
importance-sampled posterior exactly as it biases nested sampling, and the sample
efficiency will not flag it, because the proposal and the likelihood agree about the
data they were both given.

## Inputs and output

Input: proposal samples with their densities, plus a likelihood and prior. Output:
weighted samples, an efficiency, and an evidence. **The efficiency must be reported.**
An importance-sampled posterior without it has discarded the diagnostic that was the
point of the exercise.

## Assumptions and domain of validity

The `exp(-d^2)` translation is for unit-variance Gaussians differing in location and is a
scaling, not a measurement of any particular event's proposal. It understates the damage
when the proposal is narrower than the target, where the weights have unbounded variance.
The `10 %` median is over `42` events with two waveform models; the tail matters more
than the median for deciding whether an individual analysis is trustworthy.

## Conventions

Sample efficiency is `ESS/N` in Kish's sense. `d` is a displacement in posterior standard
deviations. `DGG` denotes Dax, Green, Gair et al.

## Failure modes

1. **Reporting an importance-sampled posterior without its efficiency.** The efficiency
   is the diagnostic, and it is the paper's stated contribution.
2. **Counting the efficiency gain and the evidence gain separately.** One is the square
   root of the other.
3. **Reading `10 %` as poor.** It is two orders of magnitude better than the samplers it
   replaces, and corresponds to a proposal off by `1.5` widths.
4. **Trusting a moderate efficiency computed from heavy-tailed weights.**
   [[amortized-inference-and-the-training-prior]] shows the estimator is `16` times
   optimistic at a `3 sigma` displacement.
5. **Expecting the efficiency to detect a glitch.** Proposal and likelihood see the same
   data; the diagnostic catches network failure, not model failure.
6. **Calling the corrected result likelihood free.** It is not, and the paper does not
   claim it is.
7. **Assuming the median applies to your event.** The failure cases are what the
   diagnostic exists to find, and they are in the tail by construction.

## Boundary of this source

`DGG` establish the method, the efficiency and the evidence improvement. **They do not
translate the efficiency into a proposal displacement, and they do not note that their
two headline numbers are related by a square root**; both are derived here using the law
of [[amortized-inference-and-the-training-prior]]. The paper does not treat non-Gaussian
noise, which is where the reintroduced likelihood is weakest, nor the behaviour of the
efficiency when the network is asked for an out-of-distribution event, which is the case
it is advertised to catch.

## Source

Dax, M., Green, S. R., Gair, J., Pürrer, M., Wildberger, J., Macke, J. H., Buonanno, A.
and Schölkopf, B. (2023). "Neural Importance Sampling for Rapid and Reliable
Gravitational-Wave Inference." *Phys. Rev. Lett.* **130**, 171403. arXiv:2210.05686.
**Open access.** See `references/sources.md`.
