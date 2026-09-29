---
id: transverse-traceless-gauge
title: Transverse-traceless gauge
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["2.18-2.21", "2.24-2.28"]
requires: [linearized-einstein-equations, gauge-transformations-and-lorenz-gauge]
used_by: [gw-polarizations, tt-projection-operator, test-mass-motion-and-proper-distance]
checks: scripts/check_linearized_theory.py
---

## Purpose

In a globally vacuum, asymptotically flat spacetime the residual Lorenz-gauge
freedom reaches `h_tt = h_ti = h = d_i h_ij = 0`, leaving two radiative components
with `R_itjt = -(1/2) d_t^2 h^TT_ij` (Eq. 2.21) and no gauge freedom.

## Core equations

Specialize to a globally vacuum, asymptotically flat spacetime. On top of
Lorenz gauge one can further impose that the perturbation is purely spatial and
traceless:

```
h_tt = h_ti = 0                                               [FH Eq. (2.18)]
h = h^i_i = 0                                                 [FH Eq. (2.19)]
```

The Lorenz condition then makes the spatial perturbation transverse:

```
d_i h_ij = 0                                                  [FH Eq. (2.20)]
```

A perturbation satisfying all three is written `h^TT_ab`. Since it is traceless,
`h^TT_ab` and `hbar^TT_ab` are the same object.

Curvature is then algebraically related to the metric:

```
R_itjt = -(1/2) d_t^2 h^TT_ij                                 [FH Eq. (2.21)]
```

In a globally vacuum spacetime every non-zero component of the
Riemann tensor follows from `R_itjt` by the Riemann symmetries and the Bianchi
identity. [`FH` text following Eq. (2.21)]

Checked in `scripts/check_linearized_theory.py`:
`check_tt_wave_satisfies_the_gauge_conditions`, `check_riemann_from_tt_metric`,
`check_trace_reversal_is_trivial_for_tt`.

## Why the counting works

Equations (2.18) and (2.19) are 5 constraints, while the residual freedom left
by Lorenz gauge is only 4 functions satisfying `box xi^a = 0`. The system is
satisfiable only because the perturbation obeys the linearized vacuum Einstein
equation. [`FH` text
following Eq. (2.19)]

`FH` gives the construction explicitly. Under a residual transformation

```
xi^a = Re INT d^3k C^a(k) exp(i (k.x - omega t))              [FH Eq. (2.24)]
A_ab -> A'_ab = A_ab - 2 i k_(a C_b) + i eta_ab k^d C_d       [FH Eq. (2.25)]
```

the TT conditions become two algebraic equations for `C^a(k)`,
[`FH` Eqs. (2.26), (2.27)], with the explicit solution

```
C_a = (3 A_bc l^b l^c / (8 i omega^4)) k_a
      + (eta^bc A_bc / (4 i omega^4)) l_a
      + (1 / (2 i omega^2)) A_ab l^b                          [FH Eq. (2.28)]
```

where `k^a = (omega, k)` and `l^a = (omega, -k)`.

When the TT conditions are satisfied, the gauge is completely fixed, so `h^TT_ab`
carries only physical, non-gauge information about the radiation. [`FH` text following
Eq. (2.20)]

## Inputs and output

Input: a vacuum, asymptotically flat `h_ab`. Output: `h^TT_ab` with two
independent components, and no remaining gauge freedom.

## Assumptions and domain of validity

1. Globally vacuum, `T_ab = 0` everywhere. This fails in every realistic setting;
   Sec. 2.2 handles the general case. See [[gauge-invariant-metric-decomposition]].
2. Asymptotically flat, `h_ab -> 0` as `r -> infinity`. This boundary condition
   forces the integration constant in `h^TT_zj = constant` to be zero.
   [`FH` Sec. 2.1]
3. Linearized theory about flat space. TT gauge does not exist on a curved
   background; there one can reach transverse and traceless but not
   `h_0a = 0`. See [[curved-background-perturbations]].
4. The construction is global. Within a finite region the TT conditions can always
   be met, so "TT" is a much weaker statement there. See
   [[local-definition-of-gws]].

## Failure modes

1. **Imposing TT gauge where `T_ab` is non-zero.** It is not reachable; the
   correct object inside matter is the TT *piece* of the decomposition in
   [[gauge-invariant-metric-decomposition]], which is not the same as a TT gauge.
2. **Assuming TT gauge exists on a curved background.** Only transverse and
   traceless are reachable there, not `h_0a = 0`.
3. **Concluding that a locally TT perturbation is radiation.** In a finite vacuum
   region a static Coulomb-type field can be put in TT form. See
   [[local-definition-of-gws]].
4. **Expecting residual gauge freedom after TT.** There is none, so TT-gauge
   quantities can be quoted as physical.
5. **Forgetting that TT gauge coordinates comove with free test masses**, so that
   coordinate positions do not change under a passing wave. See
   [[test-mass-motion-and-proper-distance]].
6. **Trace-reversing an already-TT perturbation** and expecting a change. There is
   none.

## Boundary of this source

`FH` fixes TT gauge for a plane-wave decomposition in flat space. The
relationship between TT gauge and the Bondi or Newman-Penrose descriptions of
radiation at null infinity, which is how numerical relativity extracts waveforms,
is not in this paper.

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 2.1,
Eqs. (2.18)-(2.21) and (2.24)-(2.28).
