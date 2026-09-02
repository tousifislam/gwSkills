---
id: neural-posterior-estimation-and-js-divergence
title: The metric used to validate learned posteriors has a ceiling of 0.69 nats and a floor of 0.002
layer: 12_machine_learning
version: 0.1.0
maturity: provisional
primary_source: Cuoco, Cavaglia, Heng, Keitel & Messenger (2024), arXiv:2412.15046
source_equations: ["2", "3"]
requires:
  - posterior-sampling-and-calibration
used_by:
  - amortized-inference-and-the-training-prior
checks:
  - scripts/check_neural_posteriors.py
---

## Purpose

Every claim that a neural posterior estimator reproduces a reference analysis is a
claim about a Jensen-Shannon divergence between one-dimensional marginals. **The number
is quoted in nats, and almost nobody states what a nat of Jensen-Shannon divergence
means, or that the statistic is bounded.** This file fixes the scale at both ends,
translates the published values into a posterior shift in units of the posterior width,
and shows that the two headline results in the literature sit on opposite sides of the
one threshold that has been proposed.

## Core equations

For distributions `p` and `q` with mixture `m = (p + q) / 2`,

```
JS(p, q)  =  (1/2) [ KL(p, m) + KL(q, m) ]

KL(p, m)  =  Int  p(x)  log( p(x) / m(x) )  dx
```

**The logarithm is of a ratio, not a ratio of logarithms**, and the second argument of
each `KL` is the mixture `m`, not the other distribution. Both points are printed
incorrectly in `CCHKM` Eq. (3); see failure mode 1.

Two bounds fix the scale, both **[verified]** numerically:

```
JS(p, p)     =  0
JS(p, q)    <=  log 2  =  0.6931  nats        with equality for disjoint support
```

## The number you actually want: a shift in sigma

For two unit-variance Gaussians whose means differ by `d`, expanding to leading order

```
JS  ->  d^2 / 8         =>        d  =  sqrt( 8 JS )
```

**[verified]** to `0.1 %` at `d = 0.1` and `0.5 %` at `d = 0.2`. Inverting the exact
divergence numerically:

| Quoted | `JS` (nats) | Posterior shift |
|---|---|---|
| DINGO, normalizing flow | `1e-3` | `0.089 sigma` |
| **threshold of Romero-Shaw et al.** | **`2e-3`** | **`0.127 sigma`** |
| Vitamin, conditional variational auto-encoder | `1e-2` | `0.284 sigma` |

**[verified]**: `sqrt(8 JS)` reproduces each to better than `1 %`.

**This is what the two published results mean.** A conditional variational auto-encoder
reproduced posteriors displaced by about a quarter of their own width, which is
detectable and matters for a measurement. A normalizing flow reproduced them to about a
tenth of a width, which is **below the level at which two sets of samples drawn from
the same distribution can be told apart** at the sample sizes used. The factor of ten
in nats is only a factor of three in the quantity with physical meaning, because the
divergence is quadratic.

## The floor is a property of the test, not of the method

The `0.002` nat threshold is not a statement about inference. It is the level at which
two independent sample sets from *the same* distribution start to look different, given
the number of samples. It is `0.29 %` of the ceiling **[verified]**, so the entire
useful dynamic range of the statistic sits in the bottom third of a percent of its
range. **Once a method reaches the floor, the metric has stopped measuring the method
and started measuring the sampler**, and reporting a smaller number is not evidence of
a better posterior.

## Inputs and output

Input: two sets of posterior samples for the same event and the same parameter. Output:
one number per parameter, in nats. It is a per-marginal statistic: **agreement on every
one-dimensional marginal does not imply agreement in the joint distribution**, and
correlations are exactly what a normalizing flow could get wrong while matching every
marginal.

## Assumptions and domain of validity

The `d = sqrt(8 JS)` conversion assumes both distributions are near-Gaussian and differ
mainly in location. It is a translation aid for reported numbers, not a substitute for
looking at the posteriors. It degrades above `d ~ 0.5 sigma`, where the exact divergence
falls `7 %` below the quadratic law **[verified]**, and it is meaningless for the
multimodal or railed-against-prior marginals that occur for sky position, spin and
inclination.

## Conventions

Nats throughout, so the ceiling is `log 2 = 0.693` and not `1` as it would be in bits.
`CCHKM` denotes the review. `KL` is not symmetric; `JS` is.

## Failure modes

1. **Using `CCHKM` Eq. (3) as printed.** It reads
   `KL(p, m) = Int p(x) [ log p(x) / log q(x) ] dx`, a ratio of logarithms with `q`
   in place of `m`. Evaluated on `p = q` it returns `Int p dx = 1`, giving `JS(p, p) = 1`
   **[verified]**, which contradicts the sentence on the following line of the same
   paper stating `JS(p, p) = 0`. Use the definition above.
2. **Quoting a Jensen-Shannon divergence larger than `log 2`.** `CCHKM` Sec. 8.5 reports
   "JS-divergence measurements of `O(few)` nats over 42 BBH events" for a Hubble-constant
   flow. **A few nats exceeds the ceiling by a factor of `4.3`** **[verified]**, so the
   quantity reported there is not a Jensen-Shannon divergence in nats. Treat it as
   unusable rather than as a large disagreement.
3. **Comparing nat values across papers without the sample size.** The `0.002` floor
   scales with the number of samples. A divergence quoted against a reference run with
   ten times more samples is not comparable to one quoted against a shorter run.
4. **Reading a small divergence as validation.** It is a necessary condition on
   one-dimensional marginals. `skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md`
   gives the tests that probe the joint distribution, and a percentile-percentile test
   over many events is the one that catches a systematically over-narrow posterior.
5. **Averaging divergences over parameters.** The maximum over parameters is the
   statement of interest. A flow that is perfect in fifteen parameters and wrong in the
   distance is wrong.
6. **Assuming the reference is right.** The divergence measures disagreement with a
   nested-sampling run, which has its own convergence error. Below the floor, the two
   are no longer distinguishable in either direction.
7. **Concluding that a lower divergence justifies the method.** Speed and the
   likelihood-free property are the reasons to use these methods; see
   `amortized_inference_and_the_training_prior.md` for what they cost.

## Boundary of this source

`CCHKM` defines the statistic, quotes the two results and the threshold, and stops.
**It does not state the upper bound, does not give the small-separation law, and does
not translate any quoted value into a posterior shift.** All three are derived here.
The review also does not address whether the marginal statistic is adequate validation,
and its Sec. 8.2 does not report divergences for the precessing or higher-mode cases
where the joint structure is hardest.

## Source

Cuoco, E., Cavaglia, M., Heng, I. S., Keitel, D. and Messenger, C. (2024).
"Applications of machine learning in gravitational wave research with current
interferometric detectors." arXiv:2412.15046v1. Sec. 8.2, Eqs. (2) and (3), reporting
Gabbard et al. (2022), Dax et al. (2021, 2023) and the threshold of Romero-Shaw et al.
(2020). **Open access.** See `references/sources.md`.
