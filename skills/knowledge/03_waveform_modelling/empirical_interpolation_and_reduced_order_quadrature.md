---
id: empirical-interpolation-and-reduced-order-quadrature
title: Where you put the nodes decides whether interpolation works at all
layer: 03_waveform_modelling
version: 0.2.0
maturity: provisional
primary_source: arXiv:2101.11608
secondary_sources: ["arXiv:2009.06151"]
source_equations: ["91", "92"]
requires:
  - reduced-basis-and-the-greedy-algorithm
  - waveform-accuracy-requirements
used_by:
  - hp-greedy-and-local-reduced-bases
  - the-parametric-fit-is-the-remaining-free-choice
checks:
  - scripts/check_reduced_order.py
  - scripts/check_eim_node_optimality.py
---

## Purpose

`reduced_basis_and_the_greedy_algorithm.md` compresses a family of waveforms you
already have. **Two things are still missing**: predicting a waveform at a parameter
you have not computed, and evaluating a likelihood without touching every frequency
sample. Both are solved by the same idea, and both turn on **node placement**.

## From projection to interpolation

Projecting onto a basis needs the **whole** function, since the coefficients are inner
products. **Interpolation needs it only at the nodes.** That is the step from
representation to prediction: if the coefficients can be obtained from a handful of
sample points, a surrogate can predict a new waveform by evaluating fitted
coefficients rather than solving anything.

The **Empirical Interpolation Method** chooses those nodes. Given `n` basis elements
it selects `n` **empirical interpolation nodes**, greedily, by the same
largest-error logic that selected the basis. **[verified]** that the counts are equal
by construction: `n` basis elements, `n` nodes.

## The Lebesgue constant is the whole story

Interpolation error is bounded by the **best approximation** error times a factor:

```
|| f - I_n f ||   <=   ( 1 + Lambda_n ) || f - best_n f ||
```

**`Lambda_n` depends only on the nodes**, not on the function. It is the amplification
from "the best a basis could do" to "what interpolation on these nodes actually does".

`TV` Eqs. (91), (92) give the two extremes for polynomial interpolation:

| nodes | `Lambda_n` |
|---|---|
| **equally spaced** | `~ 2^(n+1) / (n log n)`, **exponential** |
| **Chebyshev** | `~ log n`, logarithmic |

**[verified]**, and the gap is not academic:

| `n` | equispaced | Chebyshev | ratio |
|---|---|---|---|
| 10 | `8.9e1` | `2.3` | `39` |
| 20 | `3.5e4` | `3.0` | `1.2e4` |
| 40 | `1.5e10` | `3.7` | `4.0e9` |

**With equally spaced nodes the amplification outruns any convergence the basis
achieves.** That is Runge's phenomenon: **more nodes make the answer worse.** The
exponential decay bought in `reduced_basis_and_the_greedy_algorithm.md` is destroyed
by a bad node choice.

**And `TV` records the floor: `Lambda_n` grows at least logarithmically for *any*
choice of nodes.** There is no perfect placement, only near-optimal ones, and
Chebyshev nodes attain the floor's rate.

**So node placement is not a tuning detail. It decides whether interpolation converges
at all.**

## Correction, v0.2.0: what the EIM actually optimizes

**Version 0.1.0 of this file called the EIM nodes "the data-driven analogue" of
Chebyshev nodes. That is the misperception `TV21` was written to correct, and it is
withdrawn here.**

Chebyshev nodes are near-optimal *for the Lebesgue constant*. The EIM optimizes
something else. `TV21` proves that at each iteration the EIM chooses the node

> "so as to make the related Vandermonde-type matrix as invertible as possible; **not
> necessarily optimizing its conditioning or accuracy of the interpolant as is
> sometimes thought**."

Invertibility and conditioning are different targets. A matrix can be invertible by a
comfortable margin and still be badly conditioned, and it is conditioning, not
invertibility, that controls how the interpolation coefficients respond to noise in
the data.

**[verified]** by direct measurement. Take a two-parameter family, build the greedy
basis, select the EIM nodes, then run a **local search that swaps one node at a time**,
starting *at* the EIM nodes. If the EIM minimized either quantity, no single swap could
lower it. Every size tried is improved by a swap:

| `n` | EIM `Lambda_n` | after swaps | gain | EIM `cond` | after swaps | gain |
|---|---|---|---|---|---|---|
| 10 | `6.29` | `2.23` | **`2.8x`** | `5.48` | `1.42` | **`3.9x`** |
| 12 | `6.18` | `2.35` | **`2.6x`** | `6.79` | `1.89` | **`3.6x`** |
| 14 | `4.35` | `2.47` | **`1.8x`** | `4.35` | `1.82` | **`2.4x`** |
| 16 | `4.94` | `2.50` | **`2.0x`** | `6.45` | `2.14` | **`3.0x`** |

**The EIM nodes are not even a local optimum of either quantity.** The measurement is
made where the greedy basis has converged (max residual below `1e-2`), so what is being
compared is amplification, not basis error.

**[verified]** also that **the two objectives disagree**: the node set reached by
minimizing `Lambda_n` differs from the one reached by minimizing the condition number
at nearly every size. "Optimal nodes" is ambiguous until the objective is named.

`TV21` introduces two nested EIM variants that optimize conditioning and the Lebesgue
constant respectively, and reports that the relationship between the three criteria is
subtle rather than a strict ordering.

**This is not only a theoretical remedy: a production code already does it.** EigROQ
(arXiv:2307.16610, mapped at `skills/software/EigROQ/`) starts from the standard EIM
nodes and **walks them locally to minimize `||A^(-1)||_F`**, with `A` the same
Vandermonde-type matrix, using a rank-one update to keep each step `O(n^2)`.
**[verified]** that this objective is a smooth surrogate for the amplification: since
`||A^(-1)||_F^2 = sum_i sigma_i^(-2)`, it brackets `1/sigma_min` between `1` and
`sqrt(n)`. **The improvement argued for here is deployed practice, not a proposal.**

**What survives from v0.1.0:** node placement still decides everything, equispaced
nodes are still catastrophic, and `1 + Lambda_n` is still the amplification factor. What
changes is the claim that the EIM lands near the optimum. **It lands somewhere
serviceable, and a factor of two to four is available to anyone who asks for it.**

The practical reading is not that surrogates are wrong. The bases these models use are
converged well past the accuracy they claim, so a `Lambda_n` of `6` instead of `2`
is absorbed. The reading is that **a well-conditioned EIM system is a thing to check,
not a thing to assume**, and the trap is set out in
`skills/pitfalls/surrogate_modeling/eim_nodes_are_not_optimal_nodes.md`.

## Reduced order quadrature

The same nodes accelerate the likelihood. A matched-filter inner product over `L`
frequency samples,

```
( d | h(lambda) )  =  sum over L samples
```

becomes, once `h` lies in an `n`-dimensional basis, a sum over `n` terms with weights
that depend on the **data alone**:

```
speedup  =  L / n
```

**[verified]** as an operation count. The weights require `n` full-length inner
products, computed once in a startup stage, and are then reused across millions of
likelihood evaluations - which is why the startup cost is negligible.

**The reported gains for binary neutron stars scale the way the counting predicts**:
`~30x` at `f_low = 40 Hz`, `~70x` at `20 Hz`, `~150x` at `10 Hz`.

**Lowering `f_low` increases the speedup**, because `L` grows with the length of the
signal while `n` grows only with the complexity of the family. **[verified]** as a
monotonic trend. This is the same `f_low` sensitivity recorded in
`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md`, acting here in the
useful direction: **the regime that makes matched filtering expensive is the regime
where reduced order quadrature helps most.**

## What a surrogate is, assembled

Putting the pieces together:

1. **Greedy** selects a reduced basis from a training set.
2. **EIM** selects nodes and turns projection into interpolation.
3. **Fits** across parameter space give the coefficients at new `lambda`.
4. Evaluating the fits and summing the basis gives a waveform.

**Reported speedups are two to three orders of magnitude** over the underlying model,
with one effective-one-body case at `~2300x`.

**Step 3 is where the accuracy is decided and where the review is least prescriptive.**
Steps 1 and 2 are near-optimal with error bounds; the parametric fits are ordinary
regression, and their error is not controlled by anything above.

## Assumptions and domain of validity

1. **Everything inherits from `reduced_basis_and_the_greedy_algorithm.md`**: compact
   parameter region, smooth parameter dependence, training-set coverage.
2. **The Lebesgue bounds quoted are for polynomial interpolation.** The EIM's own
   constant is bounded but with a weaker, often pessimistic, bound.
3. **The ROQ speedup assumes `n << L`**, which holds in the problems of interest and
   should be checked rather than assumed.
4. **ROQ weights depend on the data**, so they are recomputed per event and per
   coalescence-time interval.
5. **`TV` closes on the curse of dimensionality** as an open problem: these methods
   are demonstrated in low parameter dimension.
6. **Accuracy requirements come from elsewhere.** `waveform_accuracy_requirements.md`
   sets what a surrogate must achieve; nothing here says whether it does.

## Failure modes

1. **Using equally spaced nodes.** `Lambda_n` grows as `2^n` and destroys convergence.
2. **Assuming a good basis implies a good interpolant.** The two errors differ by
   `1 + Lambda_n`.
3. **Expecting a perfect node choice.** The logarithmic growth is a proven floor.
   But the floor is not where the EIM sits: see the v0.2.0 correction above.
4. **Quoting an ROQ speedup without `L` and `n`.** It is exactly their ratio.
5. **Reusing ROQ weights across events.** They depend on the data.
6. **Trusting a surrogate outside its training region.** Neither the greedy error nor
   the Lebesgue constant says anything there.
7. **Treating the parametric fits as controlled.** They are the uncontrolled step.
8. **Assuming ROQ accelerates every stage.** It accelerates the likelihood; the
   startup stage still needs `n` full-length inner products.

## Boundary of this source

This file takes `TV` Secs. 9, 10, 11, 13 and 14. Not used: the catalogue of specific
surrogate models in Sec. 12, the `LALInference` implementation details of Sec. 14.2,
the compressed-likelihood material, conditioning and scalability discussions, and the
comparison of ROQ against other quadrature schemes in Sec. 13.1.

## Source

Tiglio, M. and Villanueva, A. (2021). "Reduced Order and Surrogate Models for
Gravitational Waves." *Living Reviews in Relativity* **25**, 2. arXiv:2101.11608v1.
**Open access.** Secs. 9, 10, 11, 13, 14, Eqs. (91), (92).

`TV21`: Tiglio, M. and Villanueva, A. (2021). "On the stability and accuracy of the
Empirical Interpolation Method and Gravitational Wave Surrogates." *Classical and
Quantum Gravity* **38**, 145014. arXiv:2009.06151v2. **Open access preprint.** The
source of the v0.2.0 correction.

Software: `skills/software/gwsurrogate/` and `skills/software/BHPTNRSurrogate/` map codes that build
and evaluate surrogates. **`skills/software/bilby/` maps the code that consumes them**: its
`ROQGravitationalWaveTransient`, `RelativeBinningGravitationalWaveTransient` and
`MBGravitationalWaveTransient` are three implementations of the acceleration
described here.
