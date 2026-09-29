---
id: retarded-solution-and-far-zone
title: Retarded solution, far zone, and slow motion
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["4.1-4.9"]
requires: [linearized-einstein-equations, gauge-transformations-and-lorenz-gauge]
used_by: [quadrupole-formula]
checks: null
---

## Purpose

The retarded solution Eq. (4.6) reduces to `hbar_ij = (4/r) INT d^3x' T^ij(t - r, x')`
(Eq. 4.9) through two separate approximations: far zone, error `~ L/r`, and slow
motion, error `~ v`.

## Core equations

```
box hbar_ab = -16 pi T_ab                                    [FH Eq. (4.1)]

G(t,x; t',x') = - delta(t' - [t - |x-x'|/c]) / (4 pi |x-x'|) [FH Eq. (4.5)]

hbar_ab(t,x) = 4 INT d^3x' T_ab(t - |x-x'|, x') / |x-x'|     [FH Eq. (4.6)]

hbar_ij(t,x) = (4/r) INT d^3x' T^ij(t - r, x')               [FH Eq. (4.9)]
```

Equation (4.6) is exact within linearized theory. Equation (4.9) is not, and the
step between them is two independent replacements of `|x - x'|` by `r = |x|`,
using `|x - x'| = r - n_i x'^i + O(1/r)` with `n = x/r`:

| Replacement | Where | Fractional error | Called |
|---|---|---|---|
| `\|x-x'\| -> r` | in the denominator | `~ L/r` | far zone, radiation zone |
| `\|x-x'\| -> r` | in the retarded time argument | `~ v` | slow motion |

`L` is the source size and `v` is the velocity of internal motion in units of
`c`. [`FH` text following Eq. (4.8)]

## Inputs

- `T_ab(t, x)`, of compact support and characteristic size `L`
- field point `x`, with `r = |x|`

## Output

`hbar_ij(t, x)` in Lorenz gauge: the first term of a multipolar expansion, not
the expansion itself.

## Assumptions and domain of validity

- Linearized gravity holds everywhere, so the source has negligible self-gravity.
  This excludes binary star systems. See [[self-gravitating-sources]].
- Lorenz gauge, so that Eq. (4.1) is the field equation. See
  [[gauge-transformations-and-lorenz-gauge]].
- Retarded boundary conditions.
- `r >> L`.
- `v << 1`.

## Conventions

`G = c = 1`, signature `(-,+,+,+)`. Spatial index position is immaterial, which is
used freely when raising indices on `T^ij` in Eq. (4.7). See
[[conventions-and-units]].

## Failure modes

1. **Treating the far-zone and slow-motion approximations as one.** They have
   different error scalings. A binary neutron star merging at 100 Mpc has
   `L/r ~ 1e-20` and `v ~ 0.3`, so slow motion fails at the 30 percent level;
   post-Newtonian theory corrects it.
2. **Calling Eq. (4.9) "the multipole expansion".** It is one term. The higher
   terms come from expanding the retarded time argument, the slow-motion
   approximation above.
3. **Choosing the advanced Green's function** by a sign slip in Eq. (4.5), giving
   a solution that converges on the source rather than propagating from it. The
   retarded choice is a boundary condition imposed by hand, not a consequence of
   Eq. (4.1).
4. **Applying Eq. (4.6) in the near zone**, where `r >> L` fails, then reading the
   result as radiation.

## Boundary of this source

`FH` derives only the leading term. It gives no systematic higher-multipole or
higher-PN expansion, and no tail terms, which arise from wave propagation on the
source's own curvature and enter the phase at 1.5PN. Those belong to layer 02,
from Blanchet's *Living Reviews in Relativity*.

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 4.1, Eqs. (4.1)-(4.9).
See `references/sources.md` for why v3 specifically.
