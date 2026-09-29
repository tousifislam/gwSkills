---
id: multipole-moments-and-radiation
title: Why the quadrupole is the leading radiative moment
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["4.29-4.38"]
requires: [quadrupole-formula]
used_by: [circular-binary-strain]
checks: null
---

## Purpose

Dimensional analysis plus conservation of mass-energy, linear momentum and
angular momentum put the leading radiative strain at
`h ~ (G/c^4) d^2(M_2)/dt^2 / r` (Eq. 4.38), with no gravitational dipole radiation.

## Core equations

Moments of the mass and mass-current distributions:

```
M_0 = INT rho d^3x = M                                       [FH Eq. (4.29)]
M_1 = INT rho x_i d^3x = M L_i                               [FH Eq. (4.30)]
S_1 = INT rho v_j x_k eps_ijk d^3x = S_i                     [FH Eq. (4.31)]
M_2 = INT rho x_i x_j d^3x = M L_ij                          [FH Eq. (4.32)]
```

Each is combined with `r`, `G` and `c` to build a dimensionless strain falling as
`1/r`, taking as many time derivatives as the dimensions require:

| Moment | Candidate strain | Rejected because |
|---|---|---|
| `M_0` | `h ~ G M_0 / (c^2 r)` [FH Eq. (4.33)] | mass-energy is conserved, so `M_0` cannot vary. This is a Newtonian potential, not a wave |
| `M_1` | `h ~ (G/c^3) d(M_1)/dt / r` [FH Eq. (4.34)] | `dM_1/dt = P`, the total momentum [FH Eq. (4.35)]. Conserved, and can be set to zero by a boost. Any such term is a gauge artifact [FH Eq. (4.36)] |
| `S_1` | `h ~ (G/c^4) d(S_1)/dt / r` [FH Eq. (4.37)] | total angular momentum of an isolated system is conserved |
| `M_2` | `h ~ (G/c^4) d^2(M_2)/dt^2 / r` [FH Eq. (4.38)] | nothing rejects it |

Equation (4.38) matches [`FH` Eq. (4.23)] up to numerical factors.

## No dipole radiation: conservation laws

There is no gravitational dipole radiation because of conservation laws, not
because of a symmetry accident or a loose appeal to spin 2:

- Mass monopole is silenced by conservation of mass-energy.
- Mass dipole is silenced by conservation of linear momentum. The would-be dipole
  term is real in the metric, it just describes the relative velocity of source
  and observer, and appears in the metric of a boosted black hole. [`FH` remark
  after Eq. (4.36)]
- Current dipole, that is spin, is silenced by conservation of angular momentum.

In electromagnetism the electric dipole
`INT rho_q x d^3x` has no conservation law forbidding its second derivative,
because charge can be separated while mass cannot be separated from momentum.

## Why the prefactor is small

In normal units the prefactor of Eq. (4.38) is `G/c^4`, a small number over a very
large one. `G/c^4 = 8.26e-45 s^2 / (kg m)`. Detectable sources therefore require
very large masses in very rapid variation, so every realistic source is
astrophysical.

## Assumptions and domain of validity

- Isolated system, so that the conservation laws apply. A source exchanging
  momentum or angular momentum with an external field is not covered by this
  argument.
- Dimensional analysis fixes scalings only. Numerical coefficients require the
  derivation of [[quadrupole-formula]].

## Failure modes

1. **Invoking gravitational dipole radiation.** It vanishes by momentum and
   angular-momentum conservation.
2. **Concluding that mass-dipole terms are absent from the metric.** They are
   present but not radiative. [`FH` Eq. (4.36) and remark]
3. **Using dimensional analysis for a coefficient.** It gives `h ~ G M_2''/(c^4 r)`
   and cannot give the `2` in Eq. (4.18) or the `Lambda` structure of Eq. (4.23).
4. **Extending the argument to non-isolated systems**, for example a body in an
   external time-varying field, where linear momentum is not conserved.

## Boundary of this source

`FH` gives the leading moment only. The systematic multipole hierarchy, mass
multipoles `I_L` and current multipoles `J_L` and their contributions at each PN
order, is not in this paper. Layer 02 and 03, from Blanchet and from Thorne
(1980).

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 4.3, Eqs. (4.29)-(4.38).
