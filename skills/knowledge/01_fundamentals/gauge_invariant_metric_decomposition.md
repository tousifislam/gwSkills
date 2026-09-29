---
id: gauge-invariant-metric-decomposition
title: Irreducible decomposition of the metric perturbation
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["2.29-2.47"]
requires: [gauge-transformations-and-lorenz-gauge]
used_by: [poisson-vs-wave-equations, local-definition-of-gws]
checks: scripts/check_gauge_invariants.py
---

## Purpose

In any gauge, `h_ab` splits into 4 gauge functions, the invariants `Phi`, `Theta`,
`Xi_i` (Eqs. 2.45-2.47) and the gauge-invariant `h^TT_ij`, 6 physical degrees of
freedom in total. This is the flat-space limit of Bardeen's cosmological
perturbation formalism. [`FH` Sec. 2.2]

## The decomposition

Assuming `h_ab -> 0` as `r -> infinity`:

```
h_tt = 2 phi                                                  [FH Eq. (2.29)]
h_ti = beta_i + d_i gamma                                     [FH Eq. (2.30)]
h_ij = h^TT_ij + (1/3) H delta_ij + d_(i eps_j)
       + ( d_i d_j - (1/3) delta_ij grad^2 ) lambda           [FH Eq. (2.31)]
```

subject to

```
d_i beta_i = 0        d_i eps_i = 0                     [FH Eqs. (2.32), (2.33)]
d_i h^TT_ij = 0       delta^ij h^TT_ij = 0              [FH Eqs. (2.34), (2.35)]
```

and boundary conditions `gamma, eps_i, lambda, grad^2 lambda -> 0` at infinity
[`FH` Eq. (2.36)].

`H = delta^ij h_ij` is the spatial trace, not the spacetime trace
`h = eta^ab h_ab` used earlier, as `FH` flags.

**Counting.** 16 free functions: 4 scalars `phi, gamma, H, lambda`; 6 vector
components `beta_i, eps_i`; 6 tensor components `h^TT_ij`. Minus 6 constraints
gives 10, a symmetric `4 x 4` tensor.

**Uniqueness** follows from the boundary conditions. Taking a divergence of
Eq. (2.30) gives `grad^2 gamma = d_i h_ti`, which has a unique solution;
similarly for `lambda` and then `eps_i`. [`FH` text following Eq. (2.36)]

## Gauge transformations

Writing `xi_a = (A, B_i + d_i C)` with `d_i B_i = 0` [`FH` Eq. (2.37)]:

```
phi     -> phi - Adot                                         [FH Eq. (2.38)]
beta_i  -> beta_i - Bdot_i                                    [FH Eq. (2.39)]
gamma   -> gamma - A - Cdot                                   [FH Eq. (2.40)]
H       -> H - 2 grad^2 C                                     [FH Eq. (2.41)]
lambda  -> lambda - 2 C                                       [FH Eq. (2.42)]
eps_i   -> eps_i - 2 B_i                                      [FH Eq. (2.43)]
h^TT_ij -> h^TT_ij                                            [FH Eq. (2.44)]
```

`h^TT_ij` is gauge invariant with no further manipulation.

## The gauge invariants

```
Phi   = -phi + gammadot - (1/2) lambdaddot                    [FH Eq. (2.45)]
Theta = (1/3) ( H - grad^2 lambda )                           [FH Eq. (2.46)]
Xi_i  = beta_i - (1/2) epsdot_i                               [FH Eq. (2.47)]
```

All three are invariant under Eqs. (2.38)-(2.44) for arbitrary `A`, `B_i` and `C`.

In the Newtonian limit `Phi` reduces to the Newtonian potential `Phi_N`, and
`Theta = -2 Phi_N`. [`FH` text following Eq. (2.47)]

**Counting the invariants.** 1 from `Theta`, 1 from `Phi`, 2 from `Xi_i` (3 minus
1 constraint), and 2 from `h^TT_ij` (6 minus 3 transverse minus 1 traceless).
Total 6 physical, and 10 minus 6 leaves 4 gauge degrees of freedom, matching the
4 components of `xi^a`.

Checked in `scripts/check_gauge_invariants.py`: `check_phi_is_gauge_invariant`,
`check_theta_is_gauge_invariant`, `check_xi_is_gauge_invariant`,
`check_htt_is_gauge_invariant`, `check_function_counting`.

## Assumptions and domain of validity

1. Linearized Einstein equations valid throughout spacetime. Not true of the
   real universe, which has strong-field sources and a non-Minkowski cosmological
   metric. [`FH` Sec. 2.3]
2. `h_ab -> 0` as `r -> infinity`, used for both the decomposition's existence
   and its uniqueness.
3. Knowledge of `h_ab` everywhere. The decomposition is non-local; solving for
   `gamma`, `lambda` and `eps_i` requires inverting Laplacians over all space.
4. Global validity. In a finite region the transverse-longitudinal split is
   not unique, and the whole construction fails. See
   [[local-definition-of-gws]].

## Failure modes

1. **Confusing the spatial trace `H` with the spacetime trace `h`.**
2. **Assuming the gauge invariants are locally measurable.** They are not; they are
   non-local functionals of `h_ab`. Certain *combinations* are local, notably
   `R_itjt`. See [[poisson-vs-wave-equations]].
3. **Applying the decomposition in a finite region** or on a cosmological
   background.
4. **Reading `h^TT_ij` here as a gauge choice.** It is the TT *piece*
   of the perturbation in whatever gauge you are in, and unlike the TT gauge of
   [[transverse-traceless-gauge]] it exists even when `T_ab` is non-zero.
5. **Forgetting the boundary conditions Eq. (2.36)**, without which the
   decomposition is not unique.

## Boundary of this source

`FH` gives the flat-space case. The cosmological version, with scalar, vector and
tensor modes on an FRW background and the transfer functions that go with it, is
Bardeen (1980) and the CMB literature, not this paper.

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 2.2, Eqs. (2.29)-(2.47).
Attributed there to Bardeen's formalism, with a similar treatment in lecture notes
by Bertschinger, and with the historical priority given to Eddington (1922).
