---
id: self-gravitating-sources
title: Extending the quadrupole formula to self-gravitating sources
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["4.24-4.28"]
requires: [quadrupole-formula]
used_by: [circular-binary-strain]
checks: null
---

## Purpose

Close the logical hole in the linearized derivation of the quadrupole formula:
as derived, it **cannot** be applied to a binary star system, which is the source
everyone immediately applies it to.

## The problem

Stress-energy conservation in linearized gravity is

```
d^a T_ab = 0
```

the flat-space conservation law, with a partial rather than covariant derivative.
This forces all bodies to move on **geodesics of the Minkowski metric**, that is
in straight lines at constant velocity. [`FH` footnote to Sec. 4.2] A system whose
dynamics are dominated by its own self-gravity, such as two stars in orbit, is
therefore outside the theory the derivation was carried out in. The bodies in a
linearized-gravity binary do not orbit.

This objection is due to Eddington. [`FH` Sec. 4.2]

## The repair

Do not linearize. Define `hbar^ab` from the full metric, exactly:

```
sqrt(-g) g^ab = eta^ab - hbar^ab                             [FH Eq. (4.24)]
```

with `eta^ab = diag(-1,1,1,1)`. When gravity is weak this coincides with the
trace-reversed metric perturbation of [[metric-perturbation-and-linearization]],
but Eq. (4.24) is a definition, not an approximation. Impose harmonic gauge:

```
d_a (sqrt(-g) g^ab) = d_a hbar^ab = 0                        [FH Eq. (4.25)]
```

The **exact** Einstein equation can then be written in a form usually called the
relaxed Einstein equations:

```
box_flat hbar^ab = -16 pi (T^ab + t^ab)                      [FH Eq. (4.26)]
d_a (T^ab + t^ab) = 0                                        [FH Eq. (4.27)]
```

where `box_flat = eta^ab d_a d_b` is the **flat-space** wave operator and `t^ab`
is a pseudotensor built from `hbar^ab`, carrying gravitational binding energy.

Equations (4.25), (4.26) and (4.27) are formally identical to the linearized
equations used in [[quadrupole-formula]], with `T^ab` replaced everywhere by
`T^ab + t^ab`. The entire derivation therefore carries over unchanged, with one
substitution:

```
I_ij(t) = INT d^3x' [ T^tt(t,x') + t^tt(t,x') ] x'^i x'^j    [FH Eq. (4.28)]
```

For weak self-gravity, `t^tt` is negligible against the rest-mass term `T^tt`, so
Eq. (4.17) and the quadrupole formula (4.23) continue to hold. That last step is
the one that licenses the standard application to binaries.

## Inputs and output

Same as [[quadrupole-formula]]. Only the definition of `I_ij` changes.

## Assumptions and domain of validity

- Harmonic gauge, Eq. (4.25).
- No weak-field assumption is needed for Eqs. (4.24)-(4.27); they are exact.
- The **final** step, dropping `t^tt` from Eq. (4.28), requires weak gravity
  `phi ~ M/R << 1`. It does not require slow motion; that assumption enters
  separately in [[retarded-solution-and-far-zone]].
- `t^ab` is a pseudotensor, not a tensor. It is coordinate dependent and has no
  local meaning. Compare [[effective-stress-energy-tensor]], where the averaged
  Isaacson tensor is a genuine tensor on the background.

## Conventions

`eta^ab = diag(-1,1,1,1)` is imposed on the coordinates by Eq. (4.24); harmonic
gauge is a stronger statement here than Lorenz gauge is in linearized theory,
because it is imposed on the exact metric density.

## Failure modes

1. **Quoting the quadrupole formula for a binary from the linearized derivation
   alone.** The derivation forbids it. The result is right, the reasoning is not,
   and an agent that has only the linearized argument cannot say where the formula
   stops being valid.
2. **Treating `t^ab` as a stress-energy tensor.** It is a pseudotensor. Localizing
   gravitational energy with it is meaningless. See
   [[effective-stress-energy-tensor]].
3. **Assuming Eq. (4.26) is an approximation.** It is exact. What is approximate
   is discarding `t^tt` in Eq. (4.28).
4. **Conflating weak self-gravity with slow motion.** They are separate
   assumptions with separate failure points. A neutron star binary long before
   merger has `v` small and `phi` not especially small; near merger both fail.

## Boundary of this source

`FH` sketches the extension and stops. It does not construct `t^ab` explicitly,
does not iterate the relaxed equations, and does not derive the post-Newtonian
series that this construction generates. The systematic treatment, including the
DIRE and multipolar post-Minkowskian formalisms, is layer 02, from Blanchet's
*Living Reviews* and Will & Wiseman.

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 4.2, Eqs. (4.24)-(4.28),
and the footnote on linearized geodesic motion.
