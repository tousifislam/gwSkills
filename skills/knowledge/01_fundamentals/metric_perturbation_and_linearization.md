---
id: metric-perturbation-and-linearization
title: The metric perturbation and the linearized curvature tensors
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["2.1-2.7"]
requires: [conventions-and-units]
used_by: [gauge-transformations-and-lorenz-gauge, linearized-einstein-equations]
checks: scripts/check_linearized_theory.py
---

## Purpose

Expand general relativity to first order about flat space and build the curvature
tensors that the field equations need.

## Core equations

```
g_ab = eta_ab + h_ab,     ||h_ab|| << 1                       [FH Eq. (2.1)]

Gamma^a_bc = (1/2) ( d_c h^a_b + d_b h^a_c - d^a h_bc )       [FH Eq. (2.2)]

R^a_bcd = (1/2) ( d_c d_b h^a_d + d_d d^a h_bc
                  - d_c d^a h_bd - d_d d_b h^a_c )            [FH Eq. (2.3)]

R_ab = (1/2) ( d_c d_b h^c_a + d^c d_a h_bc - box h_ab - d_a d_b h )
                                                              [FH Eq. (2.4)]

R = d_c d^a h^c_a - box h                                     [FH Eq. (2.5)]
```

with `h = h^a_a` the spacetime trace and `box = d_c d^c = grad^2 - d_t^2`.

The Einstein tensor [`FH` Eq. (2.6)] is unwieldy until the trace-reversed
perturbation is introduced:

```
hbar_ab = h_ab - (1/2) eta_ab h        =>    hbar^a_a = -h

G_ab = (1/2) ( d_c d_b hbar^c_a + d^c d_a hbar_bc
               - box hbar_ab - eta_ab d_c d_d hbar^cd )       [FH Eq. (2.7)]
```

Every term containing the trace `h` cancels in the substitution. That is the whole
motivation for the trace reversal, and it is the reason `hbar_ab` rather than
`h_ab` appears in every field equation that follows.

## Properties worth having stated

- **Trace reversal is an involution.** Applying it twice returns `h_ab`.
  **[verified]** This is the cheapest available self-check on any implementation.
- **`hbar^a_a = -h`**, hence the name.
- **`h_ab` is a tensor under global Lorentz transformations but not under general
  coordinate transformations.** [`FH` text following Eq. (2.1)] This is precisely
  why gauge fixing is needed, and why "the metric perturbation" is not by itself a
  physical object. See [[gauge-transformations-and-lorenz-gauge]].
- **`R^a_bcd` of Eq. (2.3) is gauge invariant** under Eq. (2.8). **[verified]**
  It is the object every physical statement in this layer eventually reduces to.
- Indices are raised and lowered with `eta_ab`, since corrections are second order.

## Inputs and output

Input: a metric `g_ab` close to `eta_ab`, in approximately Cartesian coordinates.
Output: `Gamma`, `R^a_bcd`, `R_ab`, `R`, `G_ab` to first order in `h_ab`.

## Assumptions and domain of validity

- `||h_ab|| << 1`, where `||h_ab||` means the magnitude of a typical non-zero
  component. [`FH` text following Eq. (2.1)]
- **This condition constrains the coordinates, not only the gravitational field.**
  A weak field written in coordinates far from Cartesian can have large `h_ab`.
- All terms beyond linear order in `h_ab` are discarded. Second-order quantities
  matter as soon as gravitational energy is at issue; see
  [[effective-stress-energy-tensor]].

## Failure modes

1. **Reading `||h|| << 1` as a statement about gravity alone.** Spherical or
   otherwise curvilinear coordinates can violate it in flat space.
2. **Treating `h_ab` as a tensor under a general coordinate change.** It is not.
   Every apparent contradiction in linearized theory traces back to this.
3. **Confusing the spacetime trace `h = eta^ab h_ab` with the spatial trace
   `H = delta^ij h_ij`.** `FH` uses both, warns explicitly that they differ, and
   uses `H` in the decomposition of
   [[gauge-invariant-metric-decomposition]].
4. **Getting the sign of `hbar^a_a`.** It is `-h`, not `h`.
5. **Using a wave operator with the opposite sign.** Here
   `box = grad^2 - d_t^2`, which follows from the `(-,+,+,+)` signature.
6. **Carrying second-order terms selectively.** Either work to first order
   throughout, or move to the two-parameter expansion of
   [[curved-background-perturbations]].

## Boundary of this source

`FH` linearizes about flat space in Sec. 2 and about a general vacuum background
in Sec. 5. It does not treat linearization about a black hole background in the
Regge-Wheeler or Teukolsky formalisms; Eq. (7.2) is a pointer only. Layer 04.

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 2, Eqs. (2.1)-(2.7).
