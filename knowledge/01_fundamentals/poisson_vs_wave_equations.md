---
id: poisson-vs-wave-equations
title: Only the TT part radiates
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["2.48-2.70"]
requires: [gauge-invariant-metric-decomposition]
used_by: [geodesic-deviation-and-detector-response, local-definition-of-gws]
checks: null
---

## Purpose

Enforce the Einstein equation on the decomposition and read off which degrees of
freedom obey wave equations. The answer is: exactly one, the transverse-traceless
part.

## Decomposing the source

Matching the decomposition of the metric [`FH` Eqs. (2.48)-(2.50)]:

```
T_tt = rho
T_ti = S_i + d_i S
T_ij = P delta_ij + sigma_ij + d_(i sigma_j)
       + ( d_i d_j - (1/3) delta_ij grad^2 ) sigma
```

with `d_i S_i = d_i sigma_i = d_i sigma_ij = delta^ij sigma_ij = 0`
[`FH` Eqs. (2.51)-(2.54)].

Only `rho`, `P`, `S_i` and `sigma_ij` are freely specifiable. Stress-energy
conservation `d^a T_ab = 0` then determines the rest:

```
grad^2 S = rhodot                                             [FH Eq. (2.56)]
grad^2 sigma = -(3/2) P + (3/2) Sdot                          [FH Eq. (2.57)]
grad^2 sigma_i = 2 Sdot_i                                     [FH Eq. (2.58)]
```

## The field equations

The Einstein tensor in terms of the gauge invariants is [`FH` Eqs. (2.59)-(2.61)],
and imposing `G_ab = 8 pi T_ab` with the conservation relations gives the result:

```
grad^2 Theta = -8 pi rho                                      [FH Eq. (2.62)]
grad^2 Phi   = 4 pi ( rho + 3 P - 3 Sdot )                    [FH Eq. (2.63)]
grad^2 Xi_i  = -16 pi S_i                                     [FH Eq. (2.64)]
box h^TT_ij  = -16 pi sigma_ij                                [FH Eq. (2.65)]
```

**Three Poisson-type equations and one wave equation.** In vacuum this is five
Laplace equations and a wave equation [`FH` Eqs. (2.66)-(2.69)]:

```
grad^2 Theta = grad^2 Phi = grad^2 Xi_i = 0
box h^TT_ij = 0
```

`Theta` is 1 equation, `Phi` is 1, `Xi_i` is 3, giving the five.

## What this settles

**Only `h^TT_ij` is radiative.** The other gauge-invariant fields are determined
instantaneously by the matter distribution, with no propagation. One *can* choose
a gauge, Lorenz gauge for instance, in which every component appears to obey a
wave equation, but that appearance is a gauge artifact. [`FH` Sec. 2.2]

This is the content of Eddington's 1922 remark that the spurious modes propagate
at "the speed of thought". `FH` quotes it at length and warns that it is
frequently misread by skeptics as applying to all gravitational perturbations,
when Eddington showed the opposite. [`FH` Sec. 2.2]

**At large distances `h^TT_ij` dominates the time dependence.** Expanding the
gauge invariants in powers of `1/r`, the `O(1/r)` coefficients of `Theta`, `Phi`
and `Xi_i` are the conserved mass `INT d^3x rho` and the conserved linear momentum
`-INT d^3x S_i`. Being conserved, they do not vary in time. The only time-varying
physical degree of freedom at `O(1/r)` is therefore the TT piece.
[`FH` text following Eq. (2.69)]

## The observable

The gauge invariants are non-local, which obscures the fact that the non-radiative
degrees of freedom are causal. But detectors measure the Riemann tensor at a
point, and that combination is local:

```
R_itjt = -(1/2) hddot^TT_ij + Phi_,ij + Xidot_(i,j)
         - (1/2) Thetaddot delta_ij                           [FH Eq. (2.70)]
```

Compare Eq. (2.21), which is the vacuum, TT-gauge special case where only the
first term survives.

**A detector cannot separate the four terms.** This is not an engineering
limitation, it is the physics: time-varying near-zone gravitational fields from
seismic motion, atmospheric density fluctuations, human activity and passing
vehicles enter `R_itjt` on the same footing as the wave. [`FH` Sec. 3, and Refs.
46-48 there] This is Newtonian noise, and it is the reason a low-frequency floor
exists for ground-based detectors that no amount of isolation removes.

## Assumptions and domain of validity

Everything inherited from [[gauge-invariant-metric-decomposition]]: linearized
equations valid throughout spacetime, asymptotic flatness, and global knowledge of
`h_ab`. None of these hold exactly in the real universe, which is why
[[local-definition-of-gws]] and [[geometric-optics-regime]] exist.

## Failure modes

1. **Concluding from Lorenz gauge that all metric components radiate.** They do
   not. This is the error the whole section exists to prevent.
2. **Quoting Eddington's "speed of thought" as a claim that gravitational waves
   are unphysical.** He showed the transverse-transverse waves are physical and
   propagate at `c`; only the other Weyl types are spurious.
3. **Using Eq. (2.21) instead of Eq. (2.70) near a source or a noise field.**
   Equation (2.21) drops the three near-zone terms.
4. **Assuming Newtonian noise can be shielded.** It cannot. It is a genuine
   contribution to `R_itjt`.
5. **Treating `sigma_ij` as if it were `T_ij`.** It is the transverse-traceless
   part of the spatial stress, and it alone sources radiation.
6. **Expecting `Phi` and `Theta` to be independent.** In the Newtonian limit
   `Theta = -2 Phi_N` and `Phi = Phi_N`.

## Boundary of this source

`FH` states the Newtonian-noise problem and cites the literature; it does not
model it. Quantitative Newtonian noise estimates and subtraction schemes are
layer 06.

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 2.2, Eqs. (2.48)-(2.70),
and Sec. 3 closing paragraph.
