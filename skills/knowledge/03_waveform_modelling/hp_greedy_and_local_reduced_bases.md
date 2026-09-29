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

hp-greedy splits the parameter domain and builds a local reduced basis per leaf. A tree of
depth `k` gives each leaf at most `N / 2^k` training points, and the greedy residual stops
estimating the error once the local dimension reaches that count, at
`k_saturation = log2( N / n_local )`.

## The construction

`C22` extends the single global basis of `reduced_basis_and_the_greedy_algorithm.md`,
which is sized by the hardest region, with a parameter-domain decomposition:

1. Build a reduced basis on the current subdomain, capped at a maximum local
   dimension.
2. If the tolerance is not met at that cap, split the subdomain and recurse.
3. The result is a binary tree whose leaves each carry their own local reduced
   basis.

The procedure is data-driven and automated. Evaluation walks the tree to a leaf, then
uses that leaf's basis and its own EIM nodes.

`C22` reports lower dimension at no loss of accuracy, much higher accuracy at a fixed
dimension cap, in places by orders of magnitude, and results that depend on the reduced
basis seed. `C23` adds Bayesian hyperparameter optimization and reports up to `4x` lower
dimensionality at fixed accuracy, and about `100x` less compute than a grid search to
find it.

## What the dimension reduction is worth

`empirical_interpolation_and_reduced_order_quadrature.md` gives the quadrature speedup as
`L / n`, linear in the basis dimension, so a `4x` smaller local basis is a `4x` larger
likelihood speedup, on top of whatever the global surrogate already achieved. This
counting supports the parameter-estimation claim of `C23`.

## The cost: a leaf is a smaller training set

A tree of depth `k` divides `N` training points among `2^k` leaves. `N / 2^k` is an upper
bound on the smallest leaf: for a fixed number of leaves the smallest leaf is largest when
all leaves are equal, and hp-greedy splits at data-driven anchors with no promise of
balance.

Per-dimension density, in the units of `the_dimensionality_wall_in_surrogate_training.md`:

| depth | leaves | `NRSur7dq4` (`N=1528`, `d=7`) | `NRHybSur3dq8` (`N=104`, `d=3`) |
|---|---|---|---|
| 0 | 1 | `1528` pts, `2.85`/dim | `104` pts, `4.70`/dim |
| 1 | 2 | `764` pts, `2.58`/dim | `52` pts, `3.73`/dim |
| 2 | 4 | `382` pts, `2.34`/dim | `26` pts, `2.96`/dim |
| 3 | 8 | `191` pts, `2.12`/dim | `13` pts, `2.35`/dim |
| 4 | 16 | `95` pts, `1.92`/dim | `6.5` pts, `1.87`/dim |

Each level costs exactly `2^(1/d)` in density.

## The density argument does not explain the depth limit

The per-split cost is `2^(1/7) = 1.10` against `2^(1/3) = 1.26`: splitting costs less
density in seven dimensions than in three, because the root is taken over more axes.
Seven dimensions starts poorer and loses less per level, and the two effects nearly
cancel. Depth at which each model reaches two points per dimension:

| model | depth reaching `2.0`/dim |
|---|---|
| `NRSur7dq4`, `d=7` | `3.58` |
| `NRHybSur3dq8`, `d=3` | `3.70` |

Density does not distinguish the two regimes, so the limit `C22` reports has another
origin.

## Where the reported overfitting comes from

`C22` records "overfitting with respect to the depth of the tree" as a performance
aspect. The error estimate fails before the model does.

A greedy basis of dimension `n` drawn from `m` training points reproduces those `m`
points exactly once `n = m`. The training residual, which is the greedy stopping
criterion and its only error estimate, then falls to machine precision while the error at
unseen parameters inside the same leaf does not. On a leaf of `m = 12`:

| `n` | residual on the leaf | error at fresh points in the same box | ratio |
|---|---|---|---|
| `3` | `3.0e-2` | `5.2e-2` | `1.7` |
| `6` | `4.1e-4` | `1.6e-3` | `3.9` |
| `12` | `1.2e-15` | `2.4e-8` | `2.0e7` |

At `n = m` the residual under-reports the true error by seven orders of magnitude. The
model error, `2.4e-8`, is still far inside any accuracy requirement in
`waveform_accuracy_requirements.md`; the estimator is what fails, and no output flags it.

The saturation depth follows from `n_local = N / 2^k`:

```
k_saturation  =  log2( N / n_local )
```

| model | `N` | `n_local` | `k_saturation` |
|---|---|---|---|
| `NRSur7dq4` | `1528` | `10` | `7.3` |
| `NRSur7dq4` | `1528` | `20` | `6.3` |
| `NRHybSur3dq8` | `104` | `10` | `3.4` |

The limit is set by the size of the training set. The seven-dimensional model has more
depth budget than the three-dimensional one because it was built from fifteen times as
many simulations.

## Hyperparameters are a cost the method introduces

A global greedy has one knob, the tolerance. hp-greedy adds the seed, the maximum local
dimension and the depth, and `C22` reports the results depend on the seed. `C23`
optimizes over a search space the decomposition created. A grid over four knobs at ten
values each is `1e4` evaluations against roughly `100` for a Bayesian run, the `100x`
`C23` reports.

hp-greedy trades a one-parameter method with a reliable error estimate for a
four-parameter method with a better basis and an error estimate that degrades with depth.
`C23`'s optimizer reduces the cost of that trade without removing it.

Checked in `scripts/check_hp_greedy.py`:
`check_a_balanced_tree_is_the_best_case_for_leaf_population`,
`check_each_split_costs_a_fixed_factor_of_density`,
`check_density_does_not_distinguish_the_two_regimes`,
`check_the_greedy_residual_stops_estimating_the_error_as_n_approaches_m`,
`check_the_saturation_depth_is_set_by_the_point_to_dimension_ratio`,
`check_a_lower_basis_dimension_buys_proportional_quadrature_speedup`,
`check_the_hyperparameter_search_space_is_new`.

## Assumptions and domain of validity

1. Everything inherits from `reduced_basis_and_the_greedy_algorithm.md`.
2. Both papers study two spinning, non-precessing black holes, a three-dimensional
   parameter space. Nothing here is demonstrated at seven dimensions or with
   precession, and the depth budget computed above for `NRSur7dq4` is an extrapolation
   of the counting, not a reported result.
3. The `N / 2^k` figures assume a balanced tree, which is the best case.
4. The overfitting demonstration uses a two-parameter toy family. The mechanism,
   that a greedy basis saturates when `n` reaches `m`, is general; the specific
   orders of magnitude are not.
5. `C22` states the code is available from the authors on request; `C23` states its
   code is public.
6. The `4x` and `100x` figures are for the cases studied, and `C23` says so.

## Failure modes

1. **Reading the leaf's greedy residual as the model error at depth.** It stops being
   an estimate as `n_local` approaches `N / 2^k`.
2. **Choosing depth by watching the training residual fall.** It falls fastest where it
   means least.
3. **Quoting a dimension reduction without the depth that bought it.**
4. **Assuming a balanced tree.** The poorest leaf sets the risk, not the average.
5. **Treating the seed as an implementation detail.** `C22` reports the results depend
   on it, which makes it a hyperparameter.
6. **Carrying the `4x` to a different parameter space.** It is a three-dimensional,
   non-precessing result.
7. **Comparing hp-greedy to a global basis at equal dimension only.** The comparison
   must include the hyperparameter search cost.
8. **Assuming validation at leaf training points detects the saturation.** By
   construction they are reproduced exactly.

## Boundary of this source

The construction and the reported performance are from `C22`, and the optimization
results from `C23`. Not used: the toy model of `C22` Sec. 2, the clustering and
nearest-neighbour search application sketched in its conclusions, and the detailed
comparison of Bayesian against random search in `C23`.

## Source

`C22`: Cerino, F., Diaz-Pace, J. A. and Tiglio, M. (2022). "An automated parameter
domain decomposition approach for gravitational wave surrogates using hp-greedy
refinement." arXiv:2212.08554v1. Open access preprint.

`C23`: Cerino, F., Diaz-Pace, A., Tassone, E., Tiglio, M. and Villegas, A. (2023).
"Hyperparameter optimization of hp-greedy reduced basis for gravitational wave
surrogates." arXiv:2310.15143v1. Open access preprint.

Training-set sizes are from `the_dimensionality_wall_in_surrogate_training.md`, which
sources them to Varma et al. (2019), arXiv:1905.09300.

Software: `skills/software/gwsurrogate/` builds and evaluates global reduced-basis
surrogates. No package under `skills/software/` implements hp-greedy.
