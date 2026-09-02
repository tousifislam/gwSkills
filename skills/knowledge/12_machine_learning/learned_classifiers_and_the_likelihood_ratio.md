---
id: learned-classifiers-and-the-likelihood-ratio
title: A perfectly trained classifier is a matched filter, so a network cannot win where matched filtering is optimal
layer: 12_machine_learning
version: 0.1.0
maturity: provisional
primary_source: Cuoco, Cavaglia, Heng, Keitel & Messenger (2024), arXiv:2412.15046
source_equations: ["1"]
requires:
  - matched-filtering-optimality
  - detection-thresholds-and-coincidence
used_by:
  - the-mlgwsc-benchmark
checks:
  - scripts/check_learned_classifiers.py
---

## Purpose

Most machine-learning searches for compact binaries are trained as binary classifiers:
one class is noise, the other is noise plus a signal, and the loss is binary cross
entropy. The obvious question is whether such a network can outperform matched
filtering. **It cannot, in the regime where matched filtering is optimal, and the
reason is not empirical but algebraic.** This file derives that, and locates precisely
where the room to win actually is.

`skills/knowledge/07_detection_and_inference/matched_filtering_optimality.md` establishes that
the matched filter is the Neyman-Pearson optimum for a known signal in Gaussian noise.
This file shows that a classifier trained to convergence computes a strictly monotone
function of the same statistic, so the two have the *same* receiver operating
characteristic, not merely a similar one.

## Core equations

The binary cross entropy over `N` training items with true labels `y` in `{0, 1}` and
predictions `yhat`:

```
L_BCE  =  - (1/N) Sum_i [ y_i log yhat_i  +  (1 - y_i) log(1 - yhat_i) ]
```

Its population version is minimized pointwise. At fixed input `x`, writing
`p = P(y = 1 | x)`, the expected loss is `-(p log q + (1 - p) log(1 - q))` and

```
d/dq [ -(p log q + (1-p) log(1-q)) ]  =  -p/q + (1-p)/(1-q)  =  0   =>   q = p
```

**The minimiser of the cross entropy is the class posterior itself.** **[verified]**
symbolically, and numerically to `2.4e-7` on a grid.

For a prior signal probability `pi` and likelihood ratio `Lambda = p(d | signal) / p(d | noise)`,

```
P(signal | d)  =  1 / ( 1 + (1 - pi) / (pi * Lambda) )
```

which is **strictly increasing in `Lambda`** **[verified]** over eleven decades. A
threshold on the network output is therefore a threshold on `Lambda`, at a different
numerical value.

## The consequence: identical ROC, not comparable ROC

For a known signal of optimal signal-to-noise `A` in unit Gaussian noise, the matched
filter output `x` is `N(0, 1)` under noise and `N(A, 1)` under signal, and
`Lambda = exp(A x - A^2 / 2)`. Sweeping a threshold over `x` and over
`P(signal | x)` and comparing the two curves point by point at `A = 3` over `4e5`
realizations gives

```
max |false alarm rate difference|  =  0.0
max |true positive rate difference| =  0.0
```

**Exactly zero, not small.** **[verified]** A monotone reparametrization of a
statistic cannot change its ROC, because it maps each threshold to another threshold
and preserves the ordering of every event.

**So a converged classifier and a matched filter are the same detector.** Claims that
a neural network "matches matched filtering" are not a coincidence to be explained by
network capacity. They are the expected result, and the interesting number is always
how far short of it a given network falls.

## Where the room actually is

The equality above assumes the three things matched filtering assumes: Gaussian noise,
a known signal, and a known power spectral density. **A learned classifier is not bound
by any of them**, because it never writes down a likelihood. Its opportunity is exactly
and only the set of cases where those assumptions fail:

| Assumption that fails | What the matched filter does | What a network could do |
|---|---|---|
| non-Gaussian noise, glitches | pays an exponential penalty, needs chi-squared vetoes bolted on | learn the glitch distribution from data |
| signal not in the bank | loses the signal | generalize across morphology |
| cost of covering the space | template count grows with dimension | amortize the cost into training |

**The empirical finding of `MLGWSC` is that current networks lose in the first row**,
which is the one row where they had the theoretical advantage. See
`the_mlgwsc_benchmark.md` for the size of that loss.

## Inputs and output

Input: labelled training pairs `(data segment, 0 or 1)`, a network architecture, and
a loss. Output: a scalar in `[0, 1]` per segment, interpretable as `P(signal | data)`
**only if the training class balance equals the deployment prior**, which it never
does. See failure mode 2.

## Assumptions and domain of validity

The convergence argument assumes the network has enough capacity and data to reach the
population minimiser at every input, and that the training distribution equals the
evaluation distribution. Neither holds exactly. The ROC identity assumes the classifier
output is a deterministic function of the same data the matched filter sees.

## Conventions

`yhat` is the network output, `y` the label, `pi` the prior signal probability, and
`Lambda` the likelihood ratio. Natural logarithms throughout, so losses are in nats.
`MLGWSC` denotes the first Machine Learning Gravitational-Wave Search Mock Data
Challenge, `CCHKM` the review this layer is anchored on.

## Failure modes

1. **Reading `CCHKM` Eq. (1) as printed.** It gives
   `y log yhat + (1 - y) log yhat`, whose second logarithm should be `log(1 - yhat)`.
   As printed it simplifies to `log yhat` **[verified]** symbolically, which is
   *independent of the label*: the printed loss cannot distinguish a signal from noise
   and has no minimum away from `yhat -> 0`. The overall minus sign is also missing,
   although the text says the quantity is minimized. See `references/sources.md`.
2. **Reading the network output as a probability.** Training sets are usually built
   near class balance, so `pi_train ~ 0.5` while the real prior is `~1e-6` per segment.
   The output is a monotone function of `Lambda`, which is all detection needs, but it
   is not a calibrated probability of an astrophysical origin.
3. **Concluding a network "beat" matched filtering on a fixed data set.** At finite
   sample size the two ROCs differ by sampling noise. A difference must exceed the
   binomial error at the relevant false alarm rate, which for a rate of one per month
   over a month of data is a fractional error of order one.
4. **Training separate networks per signal-to-noise ratio.** Early work did this, and
   `CCHKM` records that no scheme was given for combining their outputs. The
   signal-to-noise of an undetected signal is unknown, so per-signal-to-noise networks
   do not constitute a search.
5. **Assuming the equality survives the significance estimate.** The ROC identity is
   about ranking. It says nothing about whether the *background distribution* of the
   network output can be estimated far enough into the tail, which is the separate
   objection raised in `CCHKM` Sec. 7.1 and by Gebhard et al.
6. **Forgetting that the network sees a fixed-length window.** The matched filter
   integrates the whole signal. See `signal_duration_and_the_analysis_window.md` for
   how much that costs, which is much less than the duration ratio suggests.
7. **Taking "same ROC" as "same pipeline".** Ranking is one component. Coincidence
   between detectors, data-quality vetoes, and background estimation by time slides are
   all still required, and `skills/knowledge/07_detection_and_inference/search_pipeline_architecture.md`
   is where they live.

## Boundary of this source

`CCHKM` is a review. It surveys architectures and results and explicitly declines to
give a quantitative comparison against traditional methods. **It does not derive the
relation between cross-entropy training and the likelihood ratio, and it does not state
that the ROCs coincide.** That derivation is done here from the definitions, using the
Neyman-Pearson result already established in layer 07. The review also does not treat
what happens when the network's background distribution must be extrapolated to a false
alarm rate of one per century.

## Source

Cuoco, E., Cavaglia, M., Heng, I. S., Keitel, D. and Messenger, C. (2024).
"Applications of machine learning in gravitational wave research with current
interferometric detectors." arXiv:2412.15046v1, LIGO-P2400077. Sec. 3.1, Sec. 7.1,
Eq. (1). **Open access.** See `references/sources.md`.
