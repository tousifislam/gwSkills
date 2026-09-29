---
id: causal-structure-and-penrose-diagrams
title: Squeezing infinity onto a page, and what survives the squeeze
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: Ezquiaga and van de Meent (2026), NBI lecture notes
source_equations: ["1.2.1", "1.2.2", "1.2.3", "1.2.4", "1.2.6", "1.2.7", "1.2.8"]
requires: []
used_by:
  - definition-of-a-black-hole
checks:
  - scripts/check_causal_structure.py
---

## Purpose

`definition_of_a_black_hole.md` defines a black hole in terms of `I^+`, future null
infinity. `I^+` is not a place in space but a boundary added by a conformal rescaling
that maps Minkowski space onto a wedge of the Einstein static universe,
`0 <= rbar < pi`, `-pi + rbar < tbar < pi - rbar`.

## Conformal transformations preserve causal structure

Given `g_mu_nu`, define `gbar_mu_nu = omega(x)^2 g_mu_nu` with `omega > 0` smooth.
Angles are preserved, lengths are not: the angle between two
vectors,

```
cos(alpha) = x^mu y^nu g_(mu nu) / sqrt( (x.x)(y.y) )
```

carries `omega^2` once in the numerator and twice under the square root, so it
cancels exactly. Since the sign of `g_(mu nu) x^mu x^nu` is also unchanged, timelike,
null and spacelike are preserved, and with them every causal relation.

A conformal transformation discards all metric information and keeps the causal
structure, so an infinite spacetime can be rescaled into a finite one and causality
read off a finite picture.

Checked in `scripts/check_causal_structure.py`: `check_conformal_transformations_preserve_angles`.

## Minkowski, in four substitutions

`EvdM` Eqs. (1.2.1)-(1.2.8), each step checked symbolically:

| step | substitution | result |
|---|---|---|
| 1 | `u = t - r`, `v = t + r` | `-du dv + (1/4)(v-u)^2 dOmega^2` |
| 2 | `u = tan(ubar)`, `v = tan(vbar)` | overall factor `(2 cos ubar cos vbar)^-2` |
| 3 | `omega = 2 cos ubar cos vbar` | strips the factor |
| 4 | `tbar = ubar + vbar`, `rbar = vbar - ubar` | `-dtbar^2 + drbar^2 + sin^2(rbar) dOmega^2` |

The result is the Einstein static universe, `R x S^3`. The metric is not new; the
range is:

```
0 <= rbar < pi          -pi + rbar < tbar < pi - rbar
```

Minkowski space is conformal to a triangular wedge of the Einstein static universe,
a strict subset. All of infinity has been compressed onto the wedge's boundary, and
that boundary is where `I^+` lives.

Checked in `scripts/check_causal_structure.py`: `check_lightcone_form_of_minkowski`, `check_compactification_gives_the_einstein_static_universe`, `check_minkowski_is_a_wedge_of_the_einstein_static_universe`.

## Five distinct infinities

Radial null geodesics travel at 45 degrees by construction, and the boundary
decomposes by which curves reach it:

| symbol | name | reached by |
|---|---|---|
| `I^-` | past null infinity | outgoing null, in the past |
| `I^+` | future null infinity | outgoing null, in the future |
| `i^0` | spatial infinity | spacelike geodesics, both ends |
| `i^-`, `i^+` | past, future timelike infinity | timelike geodesics |

A light ray and a massive particle sent in the same direction end at *different*
boundary points, `I^+` and `i^+`. The definition of a black hole uses `I^+`
specifically, because it concerns signals, which travel on null curves.

A null geodesic starts at `I^-`, runs inward at 45 degrees, reflects at `rbar = 0`,
and runs out to `I^+`; `rbar = 0` is a regular axis, not a boundary.

A spacetime whose Penrose diagram looks like Minkowski's near infinity is called
**asymptotically flat**. This is a statement about a conformal boundary, not about the
metric falling off at some rate, and every result in this layer assumes it.

Checked in `scripts/check_causal_structure.py`: `check_radial_null_geodesics_are_at_forty_five_degrees`, `check_the_axis_is_not_a_boundary`.

## Causal past and future

For an event `p`, `J^-(p)` is the set of events reachable by a future-directed causal
curve ending at `p`, and `J^+(p)` those reachable by one starting at `p`. On the
diagram these are the 45-degree wedges below and above `p`. The definition of a black
hole needs only these two operations.

## Assumptions and domain of validity

1. **The conformal factor must be smooth and positive on the interior**, and vanish
   suitably at the boundary. It is `omega = 2 cos ubar cos vbar` here, which vanishes
   where infinity is attached.
2. **The diagram suppresses two dimensions.** Each interior point is a 2-sphere; the
   dashed `rbar = 0` edge is an axis, not a boundary.
3. **Only radial null geodesics are at 45 degrees.** Non-radial ones are not, and
   reading angles off the diagram for them is wrong.
4. **Conformal compactification is not unique**; different `omega` give different
   pictures with the same causal structure.
5. **The rescaled metric is not a solution of the vacuum Einstein equation.** `EvdM`
   sets this as an exercise: the Einstein static universe has non-zero Ricci
   curvature.

## Failure modes

1. **Reading distances or times off a Penrose diagram.** Only causal relations
   survive; every length is meaningless.
2. **Treating `I^+` as a place at large `r`.** It is a boundary attached by the
   rescaling, not a region of the original spacetime.
3. **Conflating `I^+` with `i^+`.** Light ends at the first, massive particles at
   the second, and the definition of a black hole uses `I^+`.
4. **Assuming the diagram's boundary is part of the spacetime.** It is not; the
   spacetime is the open interior.
5. **Assuming asymptotic flatness.** It is a hypothesis about the conformal
   boundary, and it fails in a cosmological spacetime, where the black hole
   definition itself needs revision.
6. **Believing the conformal metric solves the field equations.** It does not.
7. **Reading `rbar = 0` as a singularity.** It is the coordinate axis.

## Boundary of this source

`EvdM` construct the Minkowski, Schwarzschild and Kerr diagrams and stop. They do
not define conformal infinity abstractly, prove that the construction is
well defined, treat asymptotically anti-de Sitter or de Sitter boundaries, or
develop the conformal field equations. The exercise showing the rescaled metric is
not Ricci flat is set but not worked.

## Source

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen. Secs. 1.1, 1.2,
Eqs. (1.2.1)-(1.2.8). Version dated 3 March 2026.
