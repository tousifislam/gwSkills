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

Geodesic slicing, `alpha = 1`, `beta^i = 0`, reaches a coordinate singularity at
`t = 3/K_0` in vacuum [`BS` Eq. (5.3)], independent of resolution. Maximal slicing,
`K = 0`, avoids it at the cost of an elliptic solve for the lapse each step. This
expands the statement in `the_3plus1_decomposition_and_hyperbolicity.md` that
"gauge conditions are where much of the difficulty of numerical relativity actually
lives".

## The extrinsic curvature

The 3-metric says how each slice is curved internally. The **extrinsic curvature**
`K_ij` says how the slice sits in the spacetime; `BS` defines it as a Lie derivative of
the spatial metric along the normal,

```
K_ij  ~  - (1/2) Lie_n gamma_ij
```

`K_ij` is thus a time derivative, so the ADM pair `(gamma_ij, K_ij)` is a
position-and-velocity pair and 12 quantities specify a slice, consistent with the
counting in `initial_data_and_junk_radiation.md`.

Its trace `K` measures the fractional rate of change of volume elements along the
normal, and the gauge discussion below turns on it.

Checked in `scripts/check_gauge_conditions.py`: `check_adm_pair_is_position_and_velocity`.

## Geodesic slicing and its blow-up

The simplest choice is `alpha = 1`, `beta^i = 0`: coordinate observers are
freely falling, in geodesic (or Gaussian-normal) coordinates. `BS` calls it "a
particularly poor choice for most numerical simulations." It fails in two ways.

**Physical singularities.** In Schwarzschild, every coordinate observer starting from
rest reaches the singularity in finite time, so the simulation has very little time
before it breaks down.

**Coordinate singularities, in a spacetime that becomes flat.** `BS`'s example: a small
gravitational wave packet at the origin attracts the observers inward. The packet
disperses and the spacetime becomes flat, but the observers keep coasting, and after a
finite time they intersect. The coordinates break down although nothing physical has.

This is exactly solvable. For geodesic slicing in vacuum, `BS` Eq. (5.3) reduces
the evolution of `K` to

```
d K / d t  =  K_ij K^ij  =  A_ij A^ij  +  K^2 / 3
```

The right-hand side is non-negative, so once any perturbation induces `K > 0` it
grows without bound. With `A_ij = 0` and `K = K_0` initially,

```
K( t )  =  3 K_0 / ( 3 - K_0 t )        singular at    t = 3 / K_0
```

No amount of resolution postpones `t = 3/K_0`; the gauge must be changed.

Checked in `scripts/check_gauge_conditions.py`: `check_geodesic_slicing_blows_up_in_closed_form`,
`check_blow_up_time_is_resolution_independent`, `check_the_source_term_is_non_negative`.

## Maximal slicing

The standard fix forbids the growth: impose `K = 0` at all times, hence
`d_t K = 0`. Substituted into the `K` evolution equation, this becomes an elliptic
equation for the lapse `alpha`, solved on each slice.

The lapse is then computed rather than chosen, which makes the slicing
singularity-avoiding: where the geometry would drive collapse, the equation returns a
small lapse and coordinate time slows there. Maximal slicing extremizes the volume of
the spatial slices (`BS`).

The cost is an elliptic, globally coupled solve at every timestep. The `1 + log`
slicing of `the_2005_breakthrough.md` is a hyperbolic driver condition that
approximates the singularity-avoiding behaviour without an elliptic solve, and it is
one of the two ingredients of the moving-puncture method.

`BS` also treats harmonic coordinates and minimal distortion, the shift-vector
analogue of maximal slicing. Harmonic coordinates are the ancestor of the
generalized harmonic formulation behind the other 2005 method, so a gauge condition
and a formulation are not independent choices.

Checked in `scripts/check_gauge_conditions.py`: `check_maximal_slicing_gives_an_elliptic_lapse_equation`.

## Assumptions and domain of validity

1. **The `K` evolution above is vacuum and geodesic.** Matter and a non-trivial shift
   change it.
2. **The closed-form blow-up assumes `A_ij = 0`.** With shear present the growth is
   faster, since `A_ij A^ij >= 0` adds to the right-hand side.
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
   is an imposed condition, and the lapse is solved for.
5. **Treating gauge and formulation as independent.** Harmonic coordinates and the
   generalized harmonic formulation are the same idea at different levels.
6. **Expecting maximal slicing to be free.** It needs an elliptic solve per step,
   which drove the field to hyperbolic drivers.
7. **Ignoring slice stretching.** Singularity avoidance distorts the slices, and the
   distortion is itself a limit.

## Boundary of this source

`BS` is a long pedagogical review; Secs. 2.1 and 5 are used. Not used: the ADM
equations in full, the electrodynamic analogy, the spherically symmetric illustration,
the hyperbolic formulations of Sec. 4, horizon finding, the Bowen-York and
thin-sandwich initial data of Sec. 7, or the binary simulations of Sec. 8, which
predate the breakthrough. Minimal distortion and the shift conditions are named and
not developed.

## Source

Baumgarte, T. W. and Shapiro, S. L. (2003). "Numerical Relativity and Compact
Binaries." *Phys. Rept.* **376**, 41. arXiv:gr-qc/0211028. Open access.
Secs. 2.1, 5.1, 5.2, 5.3, 5.4, Eqs. (2.49), (5.3).
