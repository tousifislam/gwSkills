---
id: perturbation-theory-calibrated-to-numerical-relativity
title: A one-parameter change of mass unit carries perturbation theory down to mass ratio two and a half
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Islam et al. (2022), arXiv:2204.01972; Rifat et al. (2020), arXiv:1910.10473
source_equations: ["16"]
requires:
  - the-dimensionality-wall-in-surrogate-training
used_by: []
checks:
  - scripts/check_bhpt_scaling.py
---

## Purpose

Point-particle black-hole perturbation theory is an expansion in the mass ratio and has
no business working at mass ratio `2.5`. **It does, after a rescaling with one free
parameter per mode and one shared between them, and the shared one turns out to be a
change of units.** This file establishes what the rescaling is and why it should have
been expected, which the sources note as "surprising" without accounting for it.

## Why this matters structurally

[[the-dimensionality-wall-in-surrogate-training]] shows the seven-dimensional surrogates
stop at mass ratio `4` because seven dimensions cannot be filled. **The route to high
mass ratio is therefore to drop dimensions, and perturbation theory is what makes a
one-dimensional model possible**: it needs no simulations at all, so the dimension is
free to sample densely over four orders of magnitude.

That leaves a gap. Numerical relativity is expensive above `q ~ 10` and perturbation
theory is formally invalid below `q ~ 10`. **The two meet nowhere**, unless something
carries one of them into the other's territory.

## The calibration

`IFH` write it as, Eq. (16),

```
h_{S, alpha_l, beta}^{l,m}(t; q)  =  alpha_l  h_S^{l,m}(t beta; q)
```

**one amplitude factor per mode `alpha_l`, and one time rescaling `beta` shared by all
modes**, fitted by minimizing the difference against `NRHybSur3dq8`.

## What `beta` is

The paper plots the fitted `beta` against `1/(1 + 1/q)` and the two track each other over
the whole range. That comparison function is

```
1 / (1 + 1/q)  =  q / (1 + q)  =  m1 / M
```

and it spans `0.750` at `q = 3` to `0.909` at `q = 10` **[verified]**, exactly the
plotted range of `beta`.

**So the dominant part of the calibration is a change of mass unit.** Perturbation theory
is formulated around the primary and measures time in units of `m1`; the binary's
dynamics is governed by the total mass `M = m1 + m2`. Rescaling time by `m1/M` converts
between them, and that single conversion is most of what separates the two frameworks.

**This is not a fit absorbing ignorance.** It is the leading finite-mass-ratio effect,
which is a redefinition rather than a correction, being applied where the formalism
omitted it. That is why the agreement is better than the expansion parameter suggests.

## The expansion parameter is not small where this works

At the lowest mass ratio the models reach **[verified]**:

| `q` | `eta` | as a fraction of its maximum `0.25` |
|---|---|---|
| `2.5` | `0.204` | **`82 %`** |
| `5` | `0.139` | `56 %` |
| `10` | `0.083` | `33 %` |
| `100` | `0.010` | `4 %` |

**At `q = 2.5` the symmetric mass ratio is `82 %` of its maximum possible value.** There
is no sense in which perturbation theory is converging there. The rescaling is doing all
the work, and the fact that a two-parameter-per-mode rescaling suffices is the
substantive result.

## What the models achieve

| | `EMRISur1dq1e4` | `BHPTNRSur1dq1e4` | `BHPTNRSur2dq1e3` |
|---|---|---|---|
| mass ratios | `3` to `10000` | `2.5` to `10000` | intermediate, spinning |
| duration | `13500 M` | `30500 m1` | |
| modes | several | `50`, to `l = 10` | |
| NR calibration | mass parameter only | subdominant modes too | |

`IFH` compare against SXS and RIT simulations at mass ratios `15` to `32` and find the
dominant quadrupole agreeing to **better than about `1e-3`**. That is a genuine test:
those simulations were not used in the calibration and sit in the region where neither
framework is comfortable.

`RBI` extend the construction to spinning intermediate-mass-ratio systems, which adds the
second dimension.

**The higher-mode amplitudes need a smaller `alpha_l`**, and `IFH` interpret this as
correcting the point-particle framework for the finite size of the smaller black hole.
That interpretation is stated rather than derived, and it is the natural one: a point
particle has no size, so its higher multipoles are overestimated.

## Inputs and output

Input: a mass ratio, and for the spinning model a spin. Output: modes over a duration set
in units of the primary mass. **Durations are quoted in `m1`, not `M`**, which is the
same unit convention the calibration is about, and mixing the two is a factor of
`(1 + 1/q)` error in the length.

## Assumptions and domain of validity

Non-spinning for the one-dimensional models. The calibration is against
`NRHybSur3dq8`, so it inherits that model's domain and its errors, and the `q = 15` to
`32` comparison against SXS and RIT is the independent test. `beta` tracking `m1/M` is a
statement about the plotted range `q = 3` to `10`; the sources give fitted coefficients
rather than the closed form, and the closed form is not claimed to be exact.

## Conventions

`q = m1/m2 >= 1`, `eta = q/(1+q)^2`. Durations in `m1` for the perturbation-theory
models and in `M` elsewhere in this layer. `ppBHPT` is point-particle black-hole
perturbation theory. `IFH` denotes Islam, Field, Hughes et al.; `RFK` Rifat, Field,
Khanna & Varma; `RBI` Rink, Bachhar, Islam et al.

## Failure modes

1. **Mixing `m1` and `M` durations.** A factor of `(1 + 1/q)`, which is `1.4` at
   `q = 2.5` and the whole content of the `beta` rescaling.
2. **Assuming the agreement means perturbation theory converges at low `q`.** It does
   not; `eta` is `82 %` of its maximum at `q = 2.5`.
3. **Using the calibrated model as an independent check on `NRHybSur3dq8`.** It was
   calibrated against it. The independent test is the `q = 15` to `32` comparison.
4. **Reading `alpha_l` as a physical amplitude correction without qualification.** The
   finite-size interpretation is stated in the source and not derived there.
5. **Extrapolating below the calibration floor.** `2.5` is where the calibration was
   done, and there is no reason for the rescaling to continue working below it.
6. **Expecting a spinning model at the same mass ratios.** The one-dimensional models are
   non-spinning; adding spin is `BHPTNRSur2dq1e3` and costs range.
7. **Treating the mass-ratio gap as closed.** These models bridge it with a calibration,
   which is a different thing from either framework being valid there.

## Boundary of this source

`RFK` and `IFH` build the models, state the rescaling and call the agreement surprising.
**Neither identifies `beta` with `m1/M`, and neither notes that the symmetric mass ratio
is at `82 %` of its maximum where the calibration bottoms out**; both are set out here,
the first from the sources' own comparison curve. The papers do not derive why a
two-parameter rescaling should suffice, which remains open, nor treat second-order
self-force, which is
[[self-force-information-in-eob]] and reaches the same regime from the other side.

## Source

Islam, T., Field, S. E., Hughes, S. A., Khanna, G., Varma, V., Giesler, M.,
Scheel, M. A., Kidder, L. E. and Pfeiffer, H. P. (2022). "Surrogate model for
gravitational wave signals from nonspinning, comparable-to-large-mass-ratio black hole
binaries built on black hole perturbation theory waveforms calibrated to numerical
relativity." arXiv:2204.01972. Sec. III, Eq. (16), Fig. 6. **Open access.**

Rifat, N. E. M., Field, S. E., Khanna, G. and Varma, V. (2020). "A Surrogate Model for
Gravitational Wave Signals from Comparable- to Large-Mass-Ratio Black Hole Binaries."
arXiv:1910.10473v2. **Open access.**

Rink, K., Bachhar, R., Islam, T., Rifat, N. E. M., González-Quesada, K., Field, S. E.,
Khanna, G., Hughes, S. A. and Varma, V. (2026). arXiv:2407.18319v2. **Open access.**
See `references/sources.md`.
