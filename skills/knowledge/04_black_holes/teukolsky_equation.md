---
id: teukolsky-equation
title: One equation for every spin, and the theorem that says it is enough
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: Ezquiaga and van de Meent (2026), NBI lecture notes
source_equations: ["3.5.1", "3.5.2", "3.5.3", "3.5.4", "3.5.5", "3.5.6", "3.5.7", "3.5.10", "3.5.11"]
requires:
  - quasinormal-mode-definition
  - kerr-qnm-spectrum
used_by:
  - teukolsky-asymptotics-and-boundary-conditions
  - spherical-spheroidal-mode-mixing
checks:
  - scripts/check_teukolsky.py
---

## Purpose

Every Kerr result in this layer, the quasinormal spectrum, the mode mixing, the
excitation factors, comes out of one equation that the layer has never stated.
`references/sources.md` has listed it under Still needed since the layer was
written, and `superradiance.md` records that its own source declined to develop it.
This file states it, and records the two structural facts that make it usable: **it
separates, and it is sufficient.**

## Why Kerr admits a decoupled equation at all

Kerr is **Petrov type D**: it has two double principal null directions, and in a
tetrad aligned with them the background Weyl scalars `psi_0 = psi_1 = psi_3 =
psi_4 = 0`. Projecting the perturbed Bianchi identities on that tetrad, the
`h_mu_nu` terms cancel and every other component of `delta C` drops out. **The
decoupling is a consequence of the algebraic special-ness of Kerr, not a
coincidence**, and it is why no comparable equation exists for a general spacetime.

With `Phi_2 = psi_0` and `Phi_(-2) = (r - i a cos theta)^4 psi_4` in the Kinnersley
tetrad, both satisfy one master equation, `EvdM` Eq. (3.5.1), differing only by the
value of a parameter `s`:

| `s` | field |
|---|---|
| 0 | massless scalar |
| `1/2` | massless Dirac |
| `+-1` | Maxwell |
| `+-2` | gravitational |

**One equation covers all of them.** That is the practical content: a solver written
for `s = 0` becomes a gravitational-wave solver by changing a number.

## The two properties that make `psi_0` and `psi_4` the right variables

**They are gauge invariant.** They are scalars whose *background* values vanish, so
a first-order gauge transformation cannot change them. Infinitesimal tetrad
rotations mix in only background `psi_1` and `psi_3`, which also vanish, so the
tetrad freedom does not touch them either. **Both gauge freedoms are neutralized by
the same fact.**

**They are sufficient.** `EvdM` Eq. (3.5.2) states Wald's theorem: if two
well-behaved solutions of the Einstein equation give the same `psi_0` (or `psi_4`),
then

```
h_mu_nu - h'_mu_nu = grad_(mu xi_nu)  +  c_M dg/dM  +  c_a dg/da
```

**So `psi_0` knows everything about a vacuum metric perturbation except the gauge
and the perturbations of `M` and `a`** - and it cannot know those last two, because
`psi_0` vanishes identically on any Kerr background, so shifting `M` or `a` changes
it not at all. **The theorem's exceptions are exactly the things the variable is
blind to by construction**, which is why the statement is sharp rather than a
limitation. The corollary, Eq. (3.5.3), is that `psi_0` and `psi_4` carry the same
information.

## Separation

Nothing on the left-hand side depends on `t` or `phi`, so Fourier transforming in
both and expanding gives `EvdM` Eqs. (3.5.4), (3.5.8):

```
Phi_s = sum_(l m) Int domega  R_(s l m omega)(r) S_(s l m omega)(theta) e^(i(m phi - omega t))
```

**The angular operator is Sturm-Liouville** **[verified]** as formally self-adjoint
in `d cos theta`. Everything else follows from that one observation:

1. **Real eigenvalues** `-lambda_bar - 2 m a omega`, and real eigenfunctions.
2. **Orthonormality** in `d cos theta`, `EvdM` Eq. (3.5.7).
3. **Completeness** on `[0, pi]`.
4. **A discrete ordered spectrum** with `l >= l_0 = max(|s|, |m|)`.

The `S_(s l m omega)` are the **spin-weighted spheroidal harmonics**, with
spheroidicity `a omega`. As `a omega -> 0` they reduce to spin-weighted spherical
harmonics with

```
lambda_bar -> l(l+1) - s(s+1)
```

**[verified]**, including `lambda_bar = 4` at `s = -2, l = 2`. **This is where
`spherical_spheroidal_mode_mixing.md` comes from**: the mixing exists precisely
because the spheroidal basis is `a omega`-dependent while waveform modes are
decomposed in the spherical one, and the two coincide only in this limit.

The radial coefficients then satisfy `EvdM` Eqs. (3.5.10), (3.5.11):

```
Delta^(-s) d/dr [ Delta^(s+1) dR/dr ]  -  V_(s l m omega) R  =  S_(s l m omega)[T]
```

**The separation constant `lambda_bar` is the only channel between the two
equations**, and it depends on `omega`, which is why the Kerr eigenvalue problem is
coupled and Schwarzschild's is not.

## Assumptions and domain of validity

1. **Kerr, vacuum background, Petrov type D.** The decoupling fails otherwise, which
   is why environments like those in `skills/knowledge/05_environmental_effects` cannot use
   this machinery.
2. **Linear perturbation theory.** Second-order Teukolsky exists but is a different,
   sourced problem.
3. **The Kinnersley tetrad**, and `Phi_(-2)` carries the `(r - i a cos theta)^4`
   weight; the equation is not for `psi_4` itself.
4. **Wald's theorem needs "suitably well-behaved" solutions**, and reconstructing
   `h_mu_nu` from `psi_0` is a separate and hard problem (metric reconstruction),
   not solved by the theorem.
5. **`l >= max(|s|, |m|)`**, so there is no `l = 1` gravitational mode and no
   monopole; those are the `c_M` and `c_a` degrees of freedom Wald's theorem excises.

## Failure modes

1. **Writing the equation for `psi_4` rather than for `(r - i a cos theta)^4 psi_4`.**
   The weight is part of the definition.
2. **Expecting `l = 0` or `l = 1` gravitational modes.** `l_0 = max(|s|,|m|) = 2`.
   Mass and angular momentum perturbations live outside the Teukolsky variable
   entirely.
3. **Treating spheroidal harmonics as `omega` independent.** The spheroidicity is
   `a omega`, so the basis depends on the mode being solved for. This is the origin
   of mode mixing.
4. **Using `lambda_bar = l(l+1) - s(s+1)` at finite `a omega`.** It is the
   `a omega -> 0` limit only.
5. **Assuming gauge invariance of `psi_0` extends to second order.** It relies on
   the background value vanishing, which is a first-order statement.
6. **Believing Wald's theorem lets you reconstruct the metric.** It says the
   information is there, not how to extract it.
7. **Carrying the decoupling to a non-vacuum or non-type-D background.** It is a
   property of Kerr.

## Boundary of this source

`EvdM` states the master equation without deriving it, referring to the literature
for "the gory details", and states Wald's theorem without proof. It does not treat
metric reconstruction, the Hertz potential, second-order Teukolsky, the
Sasaki-Nakamura transformation that regularizes the radial equation numerically, or
the Chandrasekhar transformation relating `s = +2` and `s = -2`. The source term
`S_s[T_mu_nu]` is named but never written.

## Source

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen. Sec. 3.5,
Eqs. (3.5.1)-(3.5.11). Version dated 3 March 2026; see `references/sources.md` on
citing a document under active revision.

Teukolsky, S. A. (1973), *ApJ* **185**, 635. Wald, R. M. (1973),
*J. Math. Phys.* **14**, 1453.
