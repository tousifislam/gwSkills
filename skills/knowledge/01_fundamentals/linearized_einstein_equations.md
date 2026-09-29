---
id: linearized-einstein-equations
title: The linearized Einstein equations and plane-wave solutions
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["2.14-2.17"]
requires: [gauge-transformations-and-lorenz-gauge]
used_by: [transverse-traceless-gauge, retarded-solution-and-far-zone]
checks: scripts/check_linearized_theory.py
---

## Purpose

In Lorenz gauge the linearized Einstein equation is `box hbar_ab = -16 pi T_ab`
(Eq. 2.15), with vacuum solutions plane waves obeying `omega = |k|`.

## Core equations

In Lorenz gauge, every term of [`FH` Eq. (2.7)] but one vanishes:

```
G_ab = -(1/2) box hbar_ab                                     [FH Eq. (2.14)]

box hbar_ab = -16 pi T_ab                                     [FH Eq. (2.15)]

box hbar_ab = 0            in vacuum                          [FH Eq. (2.16)]
```

The homogeneous solutions are superpositions of plane waves:

```
hbar_ab(x, t) = Re INT d^3k A_ab(k) exp( i (k.x - omega t) )  [FH Eq. (2.17)]

omega = |k|,   k^a = (omega, k),   k^a A_ab = 0
```

The constraint `k^a A_ab = 0` follows from the Lorenz condition. `A_ab(k)` is
otherwise arbitrary and independent of `x` and `t`.

## Consequences

- `omega = |k|` exactly. Gravitational waves propagate at `c` with no
  dispersion in linearized general relativity. Any dispersive propagation, from a
  graviton mass or a modified theory, is outside this framework.
- Equation (2.14) holds only in Lorenz gauge. Outside it the other three terms
  of Eq. (2.7) survive.
- All ten components of `hbar_ab` obey wave equations here. This is a gauge
  artifact: only the transverse-traceless part is radiative in every gauge. See
  [[poisson-vs-wave-equations]].
- The Lorenz condition removes 4 of the 10 components of `A_ab`, leaving 6. TT
  gauge cuts that to 2. See [[transverse-traceless-gauge]].
- Consistency of Eq. (2.10) with Eq. (2.15) requires `d^a T_ab = 0`, the flat-space
  conservation law, which forbids self-gravitating sources. See
  [[self-gravitating-sources]].

## Inputs and output

Input: `T_ab`, or vacuum. Output: `hbar_ab` in Lorenz gauge, from which
`h_ab = hbar_ab - (1/2) eta_ab hbar`.

## Assumptions and domain of validity

- Linearized theory, and Lorenz gauge.
- Signature `(-,+,+,+)`, which fixes both the sign of `box = grad^2 - d_t^2` and
  the sign of the `-16 pi` in Eq. (2.15).
- Equation (2.17) presumes asymptotic flatness implicitly through the plane-wave
  basis; it is the general solution for perturbations that vanish at infinity.

## Failure modes

1. **Using `G_ab = -(1/2) box hbar_ab` outside Lorenz gauge.**
2. **Concluding from Eq. (2.15) that every metric component radiates.** Only the
   TT part does. See [[poisson-vs-wave-equations]].
3. **Sign errors in `-16 pi`** from an opposite metric signature or an opposite
   sign convention for `box`.
4. **Treating `d^a T_ab = 0` as optional.** It is a consistency condition on the
   source.
5. **Assuming a dispersion relation other than `omega = |k|`** while still using
   these equations.

Checked in `scripts/check_linearized_theory.py`: `check_dispersion_relation`,
`check_wave_operator_sign`, `check_tt_wave_is_a_vacuum_solution`.

## Boundary of this source

`FH` gives the flat-space vacuum and sourced equations. Propagation on a curved
background, where the dispersion relation and the wave operator both change, is
Sec. 5; see [[curved-background-perturbations]].

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 2, Eqs. (2.14)-(2.17).
