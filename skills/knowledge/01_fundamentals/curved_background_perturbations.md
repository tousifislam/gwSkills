---
id: curved-background-perturbations
title: Linearized theory on a curved background
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["5.1-5.18"]
requires: [metric-perturbation-and-linearization, transverse-traceless-gauge]
used_by: [geometric-optics-regime, effective-stress-energy-tensor]
checks: null
---

## Purpose

Redo the linearization of Sec. 2 about an arbitrary vacuum background rather than
about flat space, and find out which flat-space results survive.

## Core equations

A one-parameter family of vacuum solutions:

```
g_ab = g^B_ab + eps h_ab + eps^2 j_ab + O(eps^3)              [FH Eq. (5.1)]
```

`g^B_ab` is any vacuum solution, `h_ab` the linear perturbation, `j_ab` a
second-order perturbation used in [[effective-stress-energy-tensor]]. `eps` is a
formal expansion parameter, set to unity at the end.

Most flat-space formulae carry over with `eta_ab -> g^B_ab` and `d_a -> grad^B_a`.
Some acquire extra terms coupling to the background Riemann tensor. The chain runs

```
delta Gamma^a_bc = (1/2) g^B,ad ( grad^B_c h_db + grad^B_b h_dc - grad^B_d h_bc )
                                                              [FH Eq. (5.4)]
delta R^a_bcd = grad^B_c delta Gamma^a_bd - grad^B_d delta Gamma^a_bc
                                                              [FH Eq. (5.7)]
delta R_bd = -(1/2) box_B h_bd - (1/2) grad^B_d grad^B_b h
             + grad^B_a grad^B_(b h^a_d)                      [FH Eq. (5.9)]
```

and, after trace reversal with `hbar_ab = h_ab - (1/2) g^B_ab g^B,cd h_cd`
[`FH` Eq. (5.10)], the linearized vacuum Einstein equation is [`FH` Eq. (5.11)].

## The gauge, and what cannot be reached

Under `h_ab -> h_ab - 2 grad^B_(a xi_b)` [`FH` Eq. (5.12)] the divergence shifts by
`box_B xi_b` [`FH` Eq. (5.13)], so the transverse condition
`grad^B,a hbar_ab = 0` [`FH` Eq. (5.14)] is reachable exactly as in flat space.
One can further impose tracelessness:

```
grad^B,a h_ab = h = 0                                         [FH Eq. (5.15)]
```

`FH` gives the argument: the trace transforms as `h -> h - 2 grad^B,a xi_a`
[`FH` Eq. (5.17)], so it suffices to find `xi^a` with `box_B xi_a = 0` and
`grad^B,a xi_a - h/2 = 0` [`FH` Eq. (5.18)], and initial data on a Cauchy surface
can be chosen so that this quantity and its normal derivative vanish, whereupon it
vanishes everywhere.

**But `h_0a = 0` cannot additionally be imposed.** `FH` states this explicitly in
a parenthetical following Eq. (5.16). **Transverse-traceless gauge in the
flat-space sense of [[transverse-traceless-gauge]] does not exist on a curved
background.**

## The wave equation

In this gauge Eq. (5.11) collapses to

```
0 = delta G_bd = -(1/2) box_B h_bd + R^B_adbc h^ac            [FH Eq. (5.16)]
```

This differs from the flat-space `box h_ab = 0` in two ways [`FH` text following
Eq. (5.16)]:

1. an explicit coupling to the background Riemann tensor, and
2. a coupling to the background curvature hidden in the connection coefficients
   inside `box_B`.

**When `lambda << L`**, these couplings only cause gradual evolution of the wave's
amplitude and polarization, and the wave travels on null geodesics. That is the
geometric-optics limit; see [[geometric-optics-regime]].

**Outside that limit** the couplings can be strong, and the perturbation's
dynamics become strongly coupled to the background's. `FH` gives parametric
amplification of metric perturbations during inflation as the example.

## Assumptions and domain of validity

- The background is a **vacuum** solution. `FH` restricts to vacuum regions
  throughout Sec. 5.
- The expansion Eq. (5.1) is formal. A given physical situation is one metric
  `g_ab(eps_0)`, not a family, so the split into background plus perturbation is
  not determined by this section alone. That is settled in
  [[geometric-optics-regime]].
- Reaching Eq. (5.15) requires a Cauchy surface, hence global hyperbolicity.

## Failure modes

1. **Imposing `h_0a = 0` on a curved background.** It is not reachable. Any
   derivation that assumes full flat-space TT gauge on, say, a Schwarzschild or
   FRW background is wrong at this step.
2. **Dropping the `R^B_adbc h^ac` term** from Eq. (5.16) outside geometric optics.
3. **Assuming the background-plus-perturbation split is physically meaningful.**
   In general it is a mathematical device with no unique definition. See
   [[geometric-optics-regime]].
4. **Using `eta_ab` to raise and lower indices.** Here it is `g^B_ab`, and the
   spatial-index freedom of [[conventions-and-units]] is gone.
5. **Commuting covariant derivatives.** Their commutator is the background Riemann
   tensor, which is exactly the term that makes Eq. (5.16) different. It may be
   dropped only up to `O(lambda^2/L^2)`; see [[effective-stress-energy-tensor]].
6. **Calling an inflationary super-horizon mode a gravitational wave.** See
   [[geometric-optics-regime]].

## Boundary of this source

`FH` develops perturbation theory on a general vacuum background but does not
specialize it to a black hole. The Regge-Wheeler, Zerilli and Teukolsky
treatments, and the reason Kerr requires expanding the curvature rather than the
metric, are pointed to via Eqs. (7.1) and (7.2) and belong to layer 04.

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 5.1, Eqs. (5.1)-(5.18).
Drawing on MTW Ch. 35 and Wald Sec. 7.5.
