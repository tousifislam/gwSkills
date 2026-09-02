---
id: hp-greedy-and-local-reduced-bases
title: Splitting the parameter domain buys basis dimension and spends the error estimate
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: arXiv:2212.08554
secondary_sources: ["arXiv:2310.15143"]
source_equations: []
requires:
  - reduced-basis-and-the-greedy-algorithm
  - empirical-interpolation-and-reduced-order-quadrature
  - the-dimensionality-wall-in-surrogate-training
used_by: []
checks:
  - scripts/check_hp_greedy.py
---

## Purpose

`reduced_basis_and_the_greedy_algorithm.md` builds **one** basis for the **whole**
parameter domain. If the family is harder in one region than another, that single
basis is sized by the hardest region and carries dead weight everywhere else.
**hp-greedy splits the domain instead**, and the question this file answers is what
the split costs.

## The construction

`C22` extends the standard framework with a **parameter-domain decomposition**:

1. Build a reduced basis on the current subdomain, capped at a **maximum local
   dimension**.
2. If the tolerance is not met at that cap, **split the subdomain** and recurse.
3. The result is a **binary tree** whose leaves each carry their own **local reduced
   basis**.

Everything is data-driven and automated. Evaluation walks the tree to a leaf, then
uses that leaf's basis and its own EIM nodes.

`C22` reports three things: **lower dimension at no loss of accuracy**, **much higher
accuracy at a fixed dimension cap**, in places by orders of magnitude, and **results
that depend on the reduced basis seed**. `C23` adds Bayesian hyperparameter
optimization and reports **up to `4x` lower dimensionality** at fixed accuracy, and
**about `100x` less compute than a grid search** to find it.

## What the dimension reduction is worth

The gain is not confined to evaluation speed. `empirical_interpolation_and_reduced_order_quadrature.md`
gives the quadrature speedup as `L / n`, linear in the basis dimension, so **[verified]**
a `4x` smaller local basis is a `4x` larger likelihood speedup, on top of whatever the
global surrogate already achieved. That is the parameter-estimation claim `C23` makes,
and the counting supports it.

## The cost: a leaf is a smaller training set

A tree of depth `k` divides `N` training points among `2^k` leaves. **[verified]** that
`N / 2^k` is an **upper bound** rather than a typical value: for a fixed number of
leaves the smallest leaf is largest when all leaves are equal, and hp-greedy splits at
data-driven anchors with no promise of balance. Every unbalanced tree has a leaf poorer
than the figure below.

Per-dimension density, in the units of `the_dimensionality_wall_in_surrogate_training.md`:

| depth | leaves | `NRSur7dq4` (`N=1528`, `d=7`) | `NRHybSur3dq8` (`N=104`, `d=3`) |
|---|---|---|---|
| 0 | 1 | `1528` pts, **`2.85`**/dim | `104` pts, **`4.70`**/dim |
| 1 | 2 | `764` pts, `2.58`/dim | `52` pts, `3.73`/dim |
| 2 | 4 | `382` pts, `2.34`/dim | `26` pts, `2.96`/dim |
| 3 | 8 | `191` pts, `2.12`/dim | `13` pts, `2.35`/dim |
| 4 | 16 | `95` pts, `1.92`/dim | `6.5` pts, `1.87`/dim |

**[verified]** that each level costs exactly `2^(1/d)`.

## The density argument does not explain the depth limit

The obvious next step is to blame high dimension, and **it does not survive the
arithmetic**. The per-split cost is `2^(1/7) = 1.10` against `2^(1/3) = 1.26`:
**splitting is cheaper in density terms in seven dimensions than in three**, because the
root is taken over more axes. Seven dimensions starts poorer and loses less per level,
and **[verified]** the two effects very nearly cancel. Asking how many splits each
model survives before density reaches two points per dimension:

| model | depth reaching `2.0`/dim |
|---|---|
| `NRSur7dq4`, `d=7` | `3.58` |
| `NRHybSur3dq8`, `d=3` | `3.70` |

**The same answer.** Density does not distinguish the two regimes, so the limit `C22`
reports comes from somewhere else.

## Where the reported overfitting comes from

`C22` records "overfitting with respect to the depth of the tree" as a performance
aspect. The mechanism is derivable, and it is not the model that overfits first.

**A greedy basis of dimension `n` drawn from `m` training points reproduces those `m`
points exactly once `n = m`.** The training residual, which is the greedy algorithm's
own stopping criterion and its only error estimate, then falls to machine precision
while the error at unseen parameters **inside the same leaf** does not.

**[verified]** on a leaf of `m = 12`:

| `n` | residual on the leaf | error at fresh points in the same box | ratio |
|---|---|---|---|
| `3` | `3.0e-2` | `5.2e-2` | `1.7` |
| `6` | `4.1e-4` | `1.6e-3` | `3.9` |
| `12` | **`1.2e-15`** | **`2.4e-8`** | **`2.0e7`** |

At `n = m` the residual **under-reports the true error by seven orders of magnitude**.

**Note what has and has not failed.** The model is still good: `2.4e-8` is far inside
any accuracy requirement in `waveform_accuracy_requirements.md`. What has failed is the
**error estimate**. Depth destroys the estimator long before it destroys the fit, which
is the dangerous order for the failure to happen in, because nothing in the output
announces it.

**[verified]**, the saturation depth follows immediately from `n_local = N / 2^k`:

```
k_saturation  =  log2( N / n_local )
```

| model | `N` | `n_local` | `k_saturation` |
|---|---|---|---|
| `NRSur7dq4` | `1528` | `10` | **`7.3`** |
| `NRSur7dq4` | `1528` | `20` | `6.3` |
| `NRHybSur3dq8` | `104` | `10` | **`3.4`** |

**The limit is set by the size of the training set, not by the dimension of the
parameter space**, and it runs opposite to the intuition the previous section rules
out: the seven-dimensional model has **more** depth budget than the three-dimensional
one, because it was built from fifteen times as many simulations.

## Hyperparameters are a cost the method introduces

A global greedy has essentially one knob, the tolerance. hp-greedy adds the **seed**,
the **maximum local dimension**, and the **depth**, and `C22` reports the results depend
on the seed. **This is why `C23` had to be written.** Hyperparameter optimization here
is not a refinement of a working method, it is repair of a search space the
decomposition created. A grid over four knobs at ten values each is `1e4` evaluations
against roughly `100` for a Bayesian run, **[verified]** as the `100x` `C23` reports.

**The honest accounting** is that hp-greedy trades a one-parameter method with a
reliable error estimate for a four-parameter method with a better basis and an error
estimate that degrades with depth. `C23`'s optimizer makes that trade payable, not free.

## Assumptions and domain of validity

1. **Everything inherits from `reduced_basis_and_the_greedy_algorithm.md`.**
2. **Both papers study two spinning, non-precessing black holes**, a three-dimensional
   parameter space. Nothing here is demonstrated at seven dimensions or with
   precession, and the depth budget computed above for `NRSur7dq4` is an extrapolation
   of the counting, not a reported result.
3. **The `N / 2^k` figures assume a balanced tree**, which is the best case.
4. **The overfitting demonstration uses a two-parameter toy family.** The mechanism,
   that a greedy basis saturates when `n` reaches `m`, is general; the specific
   orders of magnitude are not.
5. **`C22` states the code is available from the authors on request**; `C23` states its
   code is public. Reproducibility differs between the two.
6. **The `4x` and `100x` figures are for the cases studied**, and `C23` says so.

## Failure modes

1. **Reading the leaf's greedy residual as the model error at depth.** It stops being
   an estimate as `n_local` approaches `N / 2^k`.
2. **Choosing depth by watching the training residual fall.** It falls fastest exactly
   where it means least.
3. **Quoting a dimension reduction without the depth that bought it.**
4. **Assuming a balanced tree.** The poorest leaf sets the risk, not the average.
5. **Treating the seed as an implementation detail.** `C22` reports the results depend
   on it, which makes it a hyperparameter.
6. **Carrying the `4x` to a different parameter space.** It is a three-dimensional,
   non-precessing result.
7. **Comparing hp-greedy to a global basis at equal dimension only.** The comparison
   that matters includes the hyperparameter search cost.
8. **Assuming validation at leaf training points detects the saturation.** By
   construction they are reproduced exactly.

## Boundary of this source

This file takes the construction and the reported performance from `C22`, and the
optimization results from `C23`. Not used: the toy model of `C22` Sec. 2, the clustering
and nearest-neighbour search application sketched in its conclusions, and the detailed
comparison of Bayesian against random search in `C23`.

## Source

`C22`: Cerino, F., Diaz-Pace, J. A. and Tiglio, M. (2022). "An automated parameter
domain decomposition approach for gravitational wave surrogates using hp-greedy
refinement." arXiv:2212.08554v1. **Open access preprint.**

`C23`: Cerino, F., Diaz-Pace, A., Tassone, E., Tiglio, M. and Villegas, A. (2023).
"Hyperparameter optimization of hp-greedy reduced basis for gravitational wave
surrogates." arXiv:2310.15143v1. **Open access preprint.**

Training-set sizes are from `the_dimensionality_wall_in_surrogate_training.md`, which
sources them to Varma et al. (2019), arXiv:1905.09300.

Software: `skills/software/gwsurrogate/` builds and evaluates global reduced-basis
surrogates. No package under `skills/software/` implements hp-greedy.
