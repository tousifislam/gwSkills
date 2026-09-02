---
id: quadrupole-luminosity
title: The Einstein quadrupole luminosity and angular momentum flux
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["4", "5", "6"]
requires: [quadrupole-formula, effective-stress-energy-tensor, tt-projection-operator]
used_by: [circular-binary-flux, peters-mathews-enhancement]
checks: scripts/check_quadrupole_luminosity.py
---

## Purpose

Turn the waveform of [[quadrupole-formula]] into the rate at which a source loses
energy and angular momentum. This is the quantity that drives orbital evolution,
and it is the first result in this repository that layer 01 does not contain.

## Core equations

```
Q_ij(t) = INT d^3x rho(x,t) ( x_i x_j - (1/3) delta_ij x^2 )   [B Eq. (4)]

F = dE^GW/dT = (G / 5 c^5) < d^3Q_ab/dT^3  d^3Q_ab/dT^3 >      [B Eq. (5)]

G_i = dJ_i^GW/dT = (2G / 5 c^5) eps_iab < d^2Q_ac/dT^2  d^3Q_bc/dT^3 >
                                                               [B Eq. (6)]
```

`F` is the total power radiated in all directions, the gravitational luminosity.
`Q_ij` is the trace-free quadrupole, written `Ibar_ij` in layer 01.

## Where the 1/5 comes from

The coefficient is not an input. It follows from integrating the Isaacson flux of
[[effective-stress-energy-tensor]] over a sphere at large radius, using the
waveform of [[quadrupole-formula]]:

```
F = INT r^2 T^GW,eff_tr dOmega
  = (1/8 pi) INT Lambda_kl,mn(n) dOmega  < Q'''_kl Q'''_mn >
  = (1/5) < Q'''_ij Q'''_ij >
```

The middle step uses the idempotence of `Lambda` from
[[tt-projection-operator]]. **[verified]** to `2e-13`, by direct numerical
quadrature over the sphere for arbitrary symmetric trace-free sources.

This is the join between the two layers: layer 01 supplies the waveform and the
energy content of a wave, and their combination gives the luminosity with no new
physical input.

## Inputs and output

Input: `Q_ij(t)` for the source, and its second and third time derivatives.
Output: `F` in energy per unit time, `G_i` in angular momentum per unit time. Both
are **rates of loss** by the source, so the source's energy obeys `dE/dt = -F`.

## Assumptions and domain of validity

1. Everything inherited from [[quadrupole-formula]]: weak field, slow motion,
   radiation zone, leading multipole order.
2. Everything inherited from [[effective-stress-energy-tensor]]: the angle
   brackets are an average over many wavelengths, and there is no local energy
   density.
3. **Leading order in `1/c` only.** `B` writes both equations with an explicit
   `O(1/c^2)` remainder. The 1PN correction is not small for a merging binary.
4. The averaging in Eqs. (5) and (6) is over a period for a periodic source. For a
   burst it is over the burst duration.

## Conventions

- `Q_ij` is the **trace-free** quadrupole. In this expression, unlike in the
  waveform of [[quadrupole-formula]], the trace removal genuinely matters: there is
  no projection operator to remove it.
- `T` in `B` is the coordinate time in the source's rest frame.
- `G` and `c` are written explicitly here, since the prefactors `G/5c^5` and
  `2G/5c^5` are what carry the units.
- Signs: `F` and `G_i` are positive quantities, the outgoing fluxes.

## Failure modes

1. **Using the raw second moment `I_ij` instead of the trace-free `Q_ij`.** In
   [[quadrupole-formula]] the two give the same waveform, because `Lambda`
   annihilates the trace. **Here they do not**, because there is no projector.
   `<I''' I'''>` and `<Q''' Q'''>` differ by the trace term.
2. **Forgetting the average.** `F` is defined with angle brackets. An instantaneous
   `(1/5) Q''' Q'''` is not a gauge-invariant energy loss rate.
3. **Sign confusion between flux and rate of change.** `F` is the outgoing flux;
   the source obeys `dE/dt = -F`.
4. **Using it at merger.** The `O(1/c^2)` remainder in Eqs. (5) and (6) is not a
   footnote for a system with `v/c ~ 0.3`.
5. **Applying the angular momentum flux to a planar orbit and expecting three
   components.** For an orbit in the `xy` plane only `G_z` is non-zero.
6. **Confusing `Q_ij` here with the Newtonian moment of inertia tensor.** See
   [[quadrupole-formula]] failure mode 3.

## Boundary of this source

Equations (5) and (6) are the Newtonian, leading-order fluxes. The post-Newtonian
series that extends them, currently known to 4.5PN for circular orbits, is the
subject of the rest of `B` and is not covered by this file. Tail terms, which are
non-local in time, enter `F` at 1.5PN.

## Source

Blanchet, L. "Gravitational Radiation from Post-Newtonian Sources and Inspiralling
Compact Binaries." *Living Reviews in Relativity*, arXiv:1310.1528, Eqs. (4), (5),
(6). Equation (6) is attributed there to Papapetrou (1971) and Thorne (1980).
Open access.
