---
id: equivariance-and-the-pose-of-the-data
title: One symmetry is exact and the other is broken by the antenna patterns
layer: 12_machine_learning
version: 0.1.0
maturity: provisional
primary_source: Dax et al. (2022), arXiv:2111.13139
source_equations: []
requires:
  - antenna-patterns-and-network-geometry
  - neural-posterior-estimation-in-practice
used_by: []
checks:
  - scripts/check_equivariance.py
---

## Purpose

`GNPE` reduced `DINGO`'s inference time by **three orders of magnitude** by exploiting a
symmetry, and the paper reports the two symmetries it uses as one exact and one
approximate. **Which one is which, and why, is a statement about detector geometry that
this repository already has the machinery for.** This file derives it.

## The symmetry

A time shift acts on frequency-domain data by multiplication by a pure phase:

```
(T_g x)(f)  =  exp( -2 pi i f dt )  x(f)
```

**This map is exact, parameter free and analytically known.** A network trained without
it must learn it from examples, seeing every signal at every arrival time; a network with
it built in does not.

`DGG` split the group into **absolute** shifts, common to all detectors, and **relative**
shifts between them.

## The absolute shift is exact

Shifting the data by `dt` and the coalescence time `t_c` by the same `dt` leaves the
whitened residual `d - h(theta)` unchanged, because both are multiplied by the same
phase and the noise-weighted inner product depends only on the difference.
**[verified]** to a relative `1.1e-16`.

So `p(g_abs theta | T_g x) = p(theta | x)` **exactly**, and the network can be relieved
of that degree of freedom with no approximation.

## The relative shift is not, and the reason is the antenna patterns

A relative time shift between detectors corresponds to a change of sky position, because
`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md` gives the delay as
`dt = -(d . s)/c`. **If timing were all a detector measured, this would be exact too.**

It is not. The same file gives the antenna patterns `F+`, `Fx`, and they depend on sky
position separately from the delay. Sampling sky positions that share a single H1-L1
delay and computing the response ratio **[verified]**:

| right ascension | declination | `\|F_H\| / \|F_L\|` |
|---|---|---|
| `6.45` | `-70.99` | `1.336` |
| `61.74` | `+17.91` | `0.855` |
| `348.14` | `-77.72` | `1.246` |
| `74.90` | `+30.57` | `0.845` |
| `13.04` | `-66.25` | `1.443` |

**The amplitude ratio varies by a factor of `1.71` around a single delay ring**
**[verified]**. A relative time shift moves the source along that ring and changes the
relative amplitudes, which the phase multiplication does not reproduce.

**That is the whole content of "approximate".** The timing half of a sky shift is exact;
the amplitude half is not, and the residual is the antenna-pattern variation. `DGG`
handle the two differently for exactly this reason: they transform the data by the full
shift, translate the parameters by the absolute shift only, and blur the relative shift.

## Why this buys three orders of magnitude

The arrival time and sky position are the parameters that make the data hardest to
compress. A signal shifted by a millisecond is, to a network without the symmetry, an
entirely different input, and the network must learn a representation covering the whole
orbit of the group.

**Standardizing the pose collapses the orbit to a point.** The paper's phrasing,
"self-consistently standardizing the pose of the data while estimating the posterior",
is the same idea as aligning images before classifying them, and the gain is the size of
the group orbit divided out of the training problem.

**The construction is architecture independent**, which is `DGG`'s other claim and the
reason it survived into every later `DINGO` model.

## What this generalizes to

`GNPE` is the one place in this layer where **a known exact property of the forward model
is built into a network rather than learned**. [[learned-classifiers-and-the-likelihood-ratio]]
makes the parallel point for detection: the classifier converges to something already
known analytically. Here the known thing is imposed instead of relearned, and the payoff
is three orders of magnitude.

**The general lesson is the trade between exact and approximate equivariances.** An exact
one can be imposed for free. An approximate one must be imposed with a tolerance, and the
tolerance is set by how badly it is broken, which here is the `1.71` above.

## Inputs and output

Input: data, and a set of transformations under which the posterior is equivariant.
Output: a pose-standardized representation plus a posterior. **The standardization is
self-consistent**, so it iterates: the pose estimate depends on the posterior and vice
versa, which is why it is a procedure rather than a preprocessing step.

## Assumptions and domain of validity

The exactness of the absolute shift assumes stationary noise, so that the noise-weighted
inner product is time-translation invariant; over a segment short compared with the
drift timescale this holds. The `1.71` figure is for the H1-L1 pair at one sidereal
time and one delay value; the qualitative conclusion holds for any pair and any delay
except the degenerate ones. Cyclic boundary conditions are imposed when shifting, which
is an approximation at the segment edges.

## Conventions

`t_c` is the coalescence time. `F+`, `Fx` follow layer 01, so only `F+^2 + Fx^2` is used
here and the result is polarization independent. `DGG` denotes Dax, Green, Gair et al.

## Failure modes

1. **Treating both equivariances as exact.** The relative one is broken by the antenna
   patterns, by a factor of `1.71` in amplitude ratio around a delay ring.
2. **Imposing the relative equivariance without a tolerance.** It would force sky
   positions that the amplitudes distinguish to be treated as equivalent.
3. **Assuming the absolute equivariance survives non-stationary noise.** It relies on
   time-translation invariance of the inner product.
4. **Expecting the speedup without the symmetry.** The three orders of magnitude are the
   group orbit, not an architecture improvement.
5. **Applying the argument to a single detector.** With one detector there are no
   relative shifts and no delay ring; the sky information is entirely in the antenna
   pattern, which is layer 01's blind-spot result.
6. **Forgetting the pose standardization is iterative.** It is not a fixed preprocessing
   transform.
7. **Assuming a symmetry always helps.** It helps in proportion to the orbit size, and an
   approximate symmetry imposed too tightly injects bias.

## Boundary of this source

`DGG` introduce the method, state which equivariance is exact and which approximate, and
measure the speedup. **They do not quantify how badly the approximate one is broken**,
which is done here from layer 01's antenna patterns and `lal`'s stored geometry. The
paper does not treat other candidate symmetries of the problem, nor the interaction
between pose standardization and the importance sampling of
[[importance-sampling-and-the-sample-efficiency]].

## Source

Dax, M., Green, S. R., Gair, J., Deistler, M., Schölkopf, B. and Macke, J. H. (2022).
"Group Equivariant Neural Posterior Estimation." *ICLR 2022*. arXiv:2111.13139v2.
**Open access.** Antenna patterns and time delays from
`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md` and `lal` 7.7.0.
See `references/sources.md`.
