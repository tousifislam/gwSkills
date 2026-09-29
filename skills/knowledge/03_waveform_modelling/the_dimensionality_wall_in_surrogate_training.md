---
id: the-dimensionality-wall-in-surrogate-training
title: Fifteen hundred simulations in seven dimensions is under three points per dimension
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Varma et al. (2019), arXiv:1905.09300; Blackman et al. (2018), arXiv:1705.07089
source_equations: []
requires:
  - surrogates-and-the-numerical-relativity-error-floor
used_by:
  - hp-greedy-and-local-reduced-bases
checks:
  - scripts/check_surrogates.py
---

## Purpose

The largest surrogate training set, `1528` simulations in `7` dimensions, gives
`N^(1/d) = 2.85` points per dimension. This quantifies the curse of dimensionality that
`references/sources.md` lists as a still-needed "high-dimensional surrogates" entry,
citing Tiglio & Villanueva, and explains why the precessing models stop at mass ratio
four and spin magnitude `0.8` while the aligned-spin models reach further.

## The count

| Model | simulations | dimensions | points per dimension |
|---|---|---|---|
| `NRHybSur3dq8` | `104` | `3` | `4.70` |
| `NRSur4d2s` | `276` | `5` | `3.08` |
| `NRSur7dq2` | `744` | `7` | `2.57` |
| `NRSur7dq4` | `1528` | `7` | `2.85` |

Points per dimension are `N^(1/d)`. The largest training set assembled for a waveform
model gives fewer than three points per dimension. Three points support a quadratic and
nothing more, so the parameter-space fits in a 7-dimensional surrogate are at the limit
of what interpolation can support.

Reaching the 3-dimensional model's sampling density in seven dimensions would take
`50864` simulations, `33` times the largest catalogue built for one model, at days to
months of supercomputer time each.

Checked in `scripts/check_surrogates.py`: `check_the_largest_catalogue_buys_under_three_points_per_dimension`, `check_matching_the_three_dimensional_density_is_out_of_reach`.

## Shrinking the box

Both 7-dimensional models restrict to `|chi| <= 0.8` and to `q <= 2` or `q <= 4`, while
the 3-dimensional aligned-spin model reaches `q <= 8` on a quarter of the simulations.
The dimension, not the physics, sets the reach.

Going from `NRSur7dq2` to `NRSur7dq4` doubled the mass-ratio range and cost `2.05` times
the simulations. A tensor-product grid doubling the resolution in every dimension would
have cost `2^7 = 128` times. Greedy selection roughly converts an exponential cost into a
linear one along the dimension being extended, and this is still not enough to fill
seven dimensions.

This is the same greedy algorithm whose exponential *basis* convergence
[[reduced-basis-and-the-greedy-algorithm]] establishes. The two exponentials point in
opposite directions: the basis size grows slowly with accuracy, and the training-set
size needed to fit the parameter dependence grows fast with dimension. The first makes
surrogates possible; the second keeps them small.

Checked in `scripts/check_surrogates.py`: `check_the_greedy_selection_converts_exponential_into_linear`.

## What each added dimension costs

| Dimensions modelled | Reach achieved |
|---|---|
| `3` aligned-spin `(q, chi_1z, chi_2z)` | `q <= 8` |
| `7` generic spin | `q <= 4` |
| `1` non-spinning, perturbation theory | `q <= 10000` |
| `2` eccentric non-spinning | `q <= 4`, `e <~ 0.23` |

The one-dimensional model reaches four orders of magnitude in mass ratio, because with
one dimension the sampling density is not the constraint;
[[perturbation-theory-calibrated-to-numerical-relativity]] makes that dimension cheap to
sample. The seven-dimensional model reaches a factor of four.

## Consequences

Eccentricity and precession cannot currently be modelled together by a surrogate.
Eccentricity adds two dimensions (eccentricity and anomaly) to the seven; at `2.85`
points per dimension in seven, nine is out of reach by a factor of `2.85^2 ~ 8` in
simulations on top of a catalogue that already took years. The eccentric models are
therefore non-spinning and the precessing models quasi-circular, and no source in this
layer bridges them.

A neural network does not remove the constraint. `TCV` build `NRSur7dq4Remnant_NN`, a
neural version of the remnant surrogate, and obtain "comparable accuracy" rather than
better; their contribution is a systematic strategy for choosing settings and for
determining how much training data is required. The simulations, not the architecture,
are the constraint. `skills/knowledge/12_machine_learning/` carries the general version.

## Inputs and output

Input: a parameter-space dimension and a simulation budget. Output: a reachable box.
The relation is `N^(1/d)`, so the budget enters as a `d`-th root, and doubling a
7-dimensional catalogue improves the sampling density by `10 %`.

## Assumptions and domain of validity

`N^(1/d)` is the tensor-grid equivalent density and is a diagnostic, not a description of
how the points were chosen: greedy selection places them where they are needed, which is
why these models work at `2.85`. The count treats all dimensions as equivalent, and they
are not: the waveform depends far more smoothly on some spin components than on mass
ratio, which the greedy algorithm exploits.

## Conventions

`d` counts intrinsic parameters: `7` for generic non-eccentric (mass ratio plus two spin
vectors), `3` for aligned spin, `2` for eccentric non-spinning equal mass. `VFS` denotes
Varma, Field, Scheel et al.; `BFS` Blackman, Field, Scheel et al.; `TCV` Thomas,
Chatziioannou, Varma & Field.

## Failure modes

1. **Assuming a bigger catalogue fixes the coverage.** The density goes as `N^(1/7)`;
   doubling the catalogue buys `10 %`.
2. **Reading the aligned-spin model's `q <= 8` as evidence that mass ratio is easy.** It
   is a 3-dimensional model; the 7-dimensional one stops at `4` with fifteen times the
   simulations.
3. **Expecting a surrogate that is both eccentric and precessing.** That needs nine
   dimensions, and seven is already at the limit.
4. **Treating the `|chi| <= 0.8` bound as physical.** It is where the simulations are,
   and near-extremal spins are also harder to simulate.
5. **Expecting a neural network to extend the box.** `TCV` obtain comparable accuracy,
   not more coverage, and place the value in knowing how much data is needed.
6. **Comparing points per dimension across models with different dimension counts
   without saying so.** The number is only meaningful with `d` attached.
7. **Assuming greedy sampling removes the curse.** It converts the cost of *extending*
   one dimension from exponential to roughly linear, a large gain but not a removal.

## Boundary of this source

These papers state their training-set sizes and parameter ranges. None computes points
per dimension, states the simulation count needed to reach a 3-dimensional density in
seven, or connects the dimension to the reach across the whole family; all three are
derived here. The papers do not discuss whether a different parameterization would
reduce the effective dimension, which is where any solution would have to come from.

## Source

Varma, V., Field, S. E., Scheel, M. A., Blackman, J., Gerosa, D., Stein, L. C.,
Kidder, L. E. and Pfeiffer, H. P. (2019). arXiv:1905.09300v3, `NRSur7dq4`.
Open access.

Blackman, J., Field, S. E., Scheel, M. A., Galley, C. R., Ott, C. D., Boyle, M.,
Kidder, L. E., Pfeiffer, H. P. and Szilágyi, B. (2018). arXiv:1705.07089v3, `NRSur7dq2`.
Open access.

Blackman, J. *et al.* (2017). arXiv:1701.00550v2, `NRSur4d2s`. Varma, V. *et al.* (2019).
arXiv:1812.07865v3, `NRHybSur3dq8`. Thomas, L. M., Chatziioannou, K., Varma, V. and
Field, S. E. (2025). arXiv:2501.16462v2. All open access.
See `references/sources.md`.
