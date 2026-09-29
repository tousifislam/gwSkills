---
id: kerr-geodesics-and-the-carter-constant
title: A fourth constant with no symmetry behind it, and the integrability it buys
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: Ezquiaga and van de Meent (2026), NBI lecture notes
source_equations: ["2.3.5", "2.3.6", "2.3.7", "2.3.8", "2.4.1", "2.4.2", "2.4.5", "2.4.6"]
requires:
  - teukolsky-equation
used_by:
  - photon-orbits-and-the-black-hole-shadow
checks:
  - scripts/check_kerr_geodesics.py
---

## Purpose

Kerr geodesics reduce to quadratures because a Killing tensor supplies a fourth
constant, the Carter constant `Q = K - (L - a E)^2`, `EvdM` Eq. (2.3.8).
`innermost_circular_orbit.md` and `light_ring_and_the_eikonal_correspondence.md`
work in Schwarzschild, where spherical symmetry makes orbits planar and the problem
one-dimensional; Kerr has neither property.

## Four constants, and where they come from

Kerr has two Killing vectors, `d/dt` and `d/dphi`, giving `E` and `L`. Normalization
gives `mu`. That is three constants for four unknowns, and in a general stationary
axisymmetric spacetime geodesic motion is chaotic for that reason.

Kerr's fourth constant does not come from a symmetry of the metric. A **Killing
tensor** `K_(mu nu)` built from the two principal null vectors `l` and `n` of
`EvdM` Eqs. (2.3.5), (2.3.6) gives the Carter constant

```
K = K_(mu nu) (dx^mu/ds)(dx^nu/ds)
```

Conventionally one uses instead, `EvdM` Eq. (2.3.8),

```
Q = K - (L - a E)^2
```

Both are called "the Carter constant". They differ by `(L - aE)^2`, they are not
equal even in the Schwarzschild limit unless `L = 0`, and formulas from different
sources are not interchangeable.

The same principal null vectors appear in `teukolsky_equation.md`, where Kerr's
Petrov type D structure lets the perturbation equations decouple. One algebraic
property of Kerr gives both the integrability of geodesics and the separability of
wave equations.

## Integrability

With `(mu, E, L, Q)` fixed, `EvdM` Eqs. (2.4.1)-(2.4.4) are four equations for four
components of `dx^mu/ds`, so the system reduces to quadratures:

```
Sigma^2 (dr/ds)^2   = [E(r^2+a^2) - a L]^2 - Delta [ Q + (L - a E)^2 + mu r^2 ]
Sigma^2 (du/ds)^2   = Q - u^2 [ a^2 (mu - E^2)(1 - u^2) + L^2 + Q ],   u = cos(theta)
```

Radial and polar motion decouple completely; this is what "separable" means here.
Kerr geodesics can therefore be computed to machine precision, while a generic
spacetime requires numerical integration of coupled equations.

## What `Q` means

`EvdM` calls it "roughly the total angular momentum squared". In the Schwarzschild
limit this is exact: setting `a = 0`, the polar turning point is at
`u_max^2 = Q/(Q + L^2)`, and for an orbit of inclination `iota` the maximum of
`|cos theta|` is `sin iota`, so

```
sin^2(iota) = Q / (Q + L^2)      =>      L_total^2 = Q + L^2
```

At `a = 0`, `Q` is the non-azimuthal part of the total angular momentum squared.
For `a != 0` no such clean statement exists, which is why `EvdM` says "rough".

## The classification `Q` produces

The sign of `Q` sorts orbits into three families, from the polar potential:

| `Q` | polar motion | name |
|---|---|---|
| `= 0` | confined to `u = 0` | equatorial |
| `> 0` | crosses `u = 0`, oscillates about the equator | inclined |
| `< 0` | `u = 0` forbidden, confined to one hemisphere | vortical |

Vortical orbits have no Schwarzschild analogue. In Schwarzschild every geodesic is
planar and passes through the centre of the coordinate sphere, so a trajectory
confined to one hemisphere is impossible. `Q < 0` requires `a != 0`, and such orbits
exist only for photons and only close to the hole.

Checked in `scripts/check_kerr_geodesics.py`: `check_carter_conventions_differ`, `check_carter_is_total_angular_momentum_in_the_schwarzschild_limit`, `check_orbit_classification_by_carter_sign`, `check_vortical_orbits_need_rotation`.

## Assumptions and domain of validity

1. **Exact Kerr, vacuum.** The Killing tensor is a property of Kerr; it does not
   survive generic deformations, and orbits in a deformed metric can be chaotic.
   This is the sharpest test of the Kerr hypothesis available from orbital dynamics.
2. **Boyer-Lindquist coordinates**, which are singular on the horizon; the
   coordinate `r` there is not a proper distance.
3. **Geodesic motion**: no radiation reaction, no spin of the small body, no
   environment. `first_law_and_self_force_comparison.md` in layer 02 is where the
   reaction enters.
4. **`Sigma = r^2 + a^2 cos^2 theta`** appears squared in both equations, so both
   share a common reparametrization; Mino time removes it and fully decouples them.
5. **Sub-extremal**, `|a| < M`.

## Failure modes

1. **Confusing `K` and `Q`.** They differ by `(L - a E)^2` and both are called the
   Carter constant; check which convention a formula uses before combining sources.
2. **Assuming `Q` is conserved because of a symmetry.** It comes from a Killing
   tensor, with no corresponding isometry and no conserved quantity in the ordinary
   Noether sense.
3. **Expecting integrability to survive a deformation of Kerr.** It does not;
   chaotic orbits would be a signature of non-Kerr geometry.
4. **Treating `Q > 0` as "inclined" without checking the radial motion.** The
   classification here is of the polar motion only.
5. **Assuming all orbits cross the equator.** Vortical orbits, `Q < 0`, do not.
6. **Using the Schwarzschild identity `L_total^2 = Q + L^2` at `a != 0`.** It is
   exact only in the limit.
7. **Reading `r` in Boyer-Lindquist as a radius.** The photon orbit radius coinciding
   with the horizon at extremality is a coordinate artefact; see
   `photon_orbits_and_the_black_hole_shadow.md`.

## Boundary of this source

`EvdM` derives the separated equations and classifies the motion. It does not
construct the Killing tensor or prove it is one, does not introduce Mino time, does
not give the closed-form solutions in elliptic functions, and does not treat the
frequency-domain description of bound orbits, the three fundamental frequencies, or
resonances, all of which are the working machinery of extreme mass-ratio inspiral
modelling.

## Source

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen. Secs. 2.3, 2.4,
Eqs. (2.3.5)-(2.4.6). Version dated 3 March 2026. Carter, B. (1968),
*Phys. Rev.* **174**, 1559.
