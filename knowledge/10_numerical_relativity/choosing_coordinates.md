---
id: choosing-coordinates
title: The naive gauge fails in closed form, at a time you can compute
layer: 10_numerical_relativity
version: 0.1.0
maturity: provisional
primary_source: arXiv:gr-qc/0211028
source_equations: ["2.49", "5.3"]
requires:
  - the-3plus1-decomposition-and-hyperbolicity
used_by:
  - the-2005-breakthrough
checks:
  - scripts/check_gauge_conditions.py
---

## Purpose

`the_3plus1_decomposition_and_hyperbolicity.md` records that four of the ten functions
are gauge, that the field equations do not determine them, and that **"gauge conditions
are where much of the difficulty of numerical relativity actually lives"**. It then
moves on.

This file makes that concrete. **The obvious gauge choice fails, and it fails in a way
you can solve exactly** — which is the clearest demonstration in the subject that
coordinate choice is physics-adjacent rather than cosmetic.

## The extrinsic curvature, geometrically

The 3-metric says how each slice is curved internally. **The extrinsic curvature
`K_ij` says how the slice sits in the spacetime**, and `BS` gives the definition that
makes this transparent: it is a Lie derivative of the spatial metric along the normal,

```
K_ij  ~  - (1/2) Lie_n gamma_ij
```

**So `K_ij` is a time derivative in disguise**, which is why the ADM pair
`(gamma_ij, K_ij)` is a position-and-velocity pair and why 12 quantities specify a
slice. **[verified]** as a counting consistency with
`initial_data_and_junk_radiation.md`.

Its trace `K` measures the fractional rate of change of volume elements along the
normal. **That single scalar is what the gauge discussion turns on.**

## Geodesic slicing, and exactly how it dies

The simplest possible choice is `alpha = 1`, `beta^i = 0`: coordinate observers are
freely falling, in **geodesic** (or Gaussian-normal) coordinates. It is the choice a
physicist would make first, and `BS` calls it "a particularly poor choice for most
numerical simulations."

**Two failures, and the second is worse.**

**Physical singularities.** In Schwarzschild, every coordinate observer starting from
rest reaches the singularity in **finite time**, so the simulation has very little time
before it breaks down.

**Coordinate singularities, in a spacetime that becomes flat.** `BS` gives the picture:
put a small gravitational wave packet at the origin. Observers are attracted by its
mass-energy and start moving inward. **The packet disperses and the spacetime becomes
flat — but the observers keep coasting**, and after a finite time they **intersect**.
The coordinates break down although nothing physical has.

**And it is exactly solvable.** For geodesic slicing in vacuum, `BS` Eq. (5.3) reduces
the evolution of `K` to

```
d K / d t  =  K_ij K^ij  =  A_ij A^ij  +  K^2 / 3
```

**The right-hand side is non-negative**, so once any perturbation induces `K > 0` it
grows without bound. With `A_ij = 0` and `K = K_0` initially,

```
K( t )  =  3 K_0 / ( 3 - K_0 t )        singular at    t = 3 / K_0
```

**[verified]** by solving the ordinary differential equation and confirming the blow-up
time. **The failure has a closed form and a computable date.**

**That is the whole argument for gauge conditions in one equation.** No amount of
resolution postpones `t = 3/K_0`; the gauge must be changed.

## Maximal slicing

The standard fix is to forbid the growth: **impose `K = 0` at all times**, hence
`d_t K = 0`. Substituted into the `K` evolution equation, this becomes an **elliptic
equation for the lapse** `alpha`, solved on each slice.

**The lapse is no longer chosen; it is computed**, which is what makes the slicing
singularity-avoiding: where the geometry would drive collapse, the equation returns a
small lapse and coordinate time slows there.

`BS` records the geometric meaning: **maximal slicing extremizes the volume of the
spatial slices** — the name is literal.

**The cost is an elliptic solve at every timestep**, which is expensive and globally
coupled. **That cost is precisely why the `1 + log` slicing of
`the_2005_breakthrough.md` matters**: it is a *hyperbolic* driver condition that
approximates the singularity-avoiding behaviour without an elliptic solve, and it is
one of the two ingredients of the moving-puncture method.

`BS` also treats harmonic coordinates and minimal distortion, the shift-vector
analogue of maximal slicing. **Harmonic coordinates are the ancestor of the
generalized harmonic formulation** that gave the other 2005 method, which is why a
gauge condition and a formulation are not independent choices.

## Assumptions and domain of validity

1. **The `K` evolution above is vacuum and geodesic.** Matter and a non-trivial shift
   change it.
2. **The closed-form blow-up assumes `A_ij = 0`.** With shear present the growth is
   faster, not slower, since `A_ij A^ij >= 0` adds to the right-hand side.
3. **Maximal slicing requires boundary conditions** for the elliptic problem, and its
   solution is global on the slice.
4. **Singularity avoidance is not singularity resolution**, as
   `the_2005_breakthrough.md` records.
5. **Maximal slicing has its own pathology**: slice stretching, where the slices pile
   up outside the horizon and gradients steepen without bound.
6. **`BS` is a 2003 review**, predating the 2005 methods; it presents the gauge
   problem as it stood before them.

## Failure modes

1. **Choosing `alpha = 1` because it is simplest.** It reaches a coordinate
   singularity at `t = 3/K_0` in vacuum.
2. **Blaming a gauge breakdown on resolution.** The blow-up time is
   resolution-independent.
3. **Assuming coordinate singularities require physical ones.** The wave-packet
   example forms one in a spacetime that becomes flat.
4. **Reading `K` as a physical quantity to be evolved freely.** In maximal slicing it
   is a condition imposed, and the lapse is solved for.
5. **Treating gauge and formulation as independent.** Harmonic coordinates and the
   generalized harmonic formulation are the same idea at different levels.
6. **Expecting maximal slicing to be free.** It is an elliptic solve per step, which
   is what drove the field to hyperbolic drivers.
7. **Ignoring slice stretching.** Singularity avoidance buys time by distorting the
   slices, and the distortion is itself a limit.

## Boundary of this source

`BS` is a long pedagogical review; this file takes Secs. 2.1 and 5. Not used: the ADM
equations in full, the electrodynamic analogy, the spherically symmetric illustration,
the hyperbolic formulations of Sec. 4, horizon finding, the Bowen-York and
thin-sandwich initial data of Sec. 7, or the binary simulations of Sec. 8, which
predate the breakthrough. Minimal distortion and the shift conditions are named and
not developed.

## Source

Baumgarte, T. W. and Shapiro, S. L. (2003). "Numerical Relativity and Compact
Binaries." *Phys. Rept.* **376**, 41. arXiv:gr-qc/0211028. **Open access.**
Secs. 2.1, 5.1, 5.2, 5.3, 5.4, Eqs. (2.49), (5.3).
