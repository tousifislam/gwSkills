---
id: massive-black-hole-binaries
title: Dynamical friction, the last parsec problem, and the way round it
layer: 08_black_hole_astrophysics
version: 0.1.0
maturity: provisional
primary_source: celoria-oliveri-sesana-mapelli-2018
source_equations: ["5.70", "5.71"]
requires: [massive-black-hole-growth, dynamical-hardening-and-gw-crossover]
used_by: []
checks: scripts/check_isolated_channel.py
---

## Purpose

Galaxies merge, so their central massive black holes end up in the same system.
Getting them from kiloparsecs to the separation where gravitational waves take
over is three problems, and the middle one may not have a solution.

## Stage one: dynamical friction

A massive object moving through a sea of stars drags a wake behind it and decelerates.
Two limits fix its behaviour [`COSM` Sec. 5.5.1]:

- **At high velocity `dV/dt ~ -V^-2`**, so dynamical friction **becomes ineffective
  when the perturber moves fast**.
- **`dV/dt ~ M`**, so the force `F = M dV/dt ~ M^2`. `COSM` gives the physical
  reading: gravitational focusing builds a wake whose mass is proportional to the
  perturber's mass, and friction is that wake's pull back on it. Hence `M^2`.

Between the two limits there is a maximum, and **friction is most efficient when
the perturber moves at about the local velocity dispersion**, `V ~ vbar`.

For the isothermal sphere `rho(r) = sigma^2/(2 pi G r^2)`:

```
v_c(r) = sqrt(2) sigma        independent of r
```

**[verified]** by integrating the mass profile: `M(r) = 2 sigma^2 r/G`, so
`v_c^2 = GM(r)/r = 2 sigma^2` with the radius cancelling. **A flat rotation curve
is what an isothermal sphere means**, and it is why `sigma` alone characterises the
environment.

## Stage two: the last parsec problem

Once the two black holes form a bound binary, dynamical friction stops working and
individual three-body encounters take over, as in
[[dynamical-hardening-and-gw-crossover]]. But now there is a supply problem.

Only stars on orbits that actually reach the binary can extract energy from it:
those in the **loss cone**, with closest approach `r_p <~ a`. The binary ejects
them. Nothing refills those orbits quickly in a spherical, non-rotating galaxy, so

> the loss cone is 'empty', and the hardening of the binary can take more than a
> Hubble time, which is known as the **last parsec problem**.

[`COSM` Sec. 5.5.2]

**This is a genuine stalling problem, not a slow-convergence one.** The binary
stops at roughly a parsec, far outside the gravitational-wave regime, and the
mechanism that got it there has run out of fuel.

`COSM` notes the contrasting case: if the loss cone is **full** at the influence
radius, hardening proceeds roughly as in the stellar-hardening picture. Whether it
is full is a question about the galaxy's shape and its rotation, not about the
binary.

## Stage three: gas can do it instead

If a massive gaseous disk is present, the binary opens a gap and torques act like a
dam. With steady inflow `mdot`, the angular momentum the binary must absorb is

```
dL/dt = - mdot sqrt( G M r_gap )                              [COSM Eq. (5.70)]
```

and with the binary's own `L = mu sqrt(G M a)`, assuming nothing leaks through the
dam,

```
da/a = -2 sqrt(2) dM / mu                                     [COSM Eq. (5.71)]
```

**[verified]** by deriving it, which also fixes the implied `r_gap = 2a`.

So **the binary shrinks by about three e-folds once a mass of order `mu` piles up
at the gap rim**. **[verified]**: `2 sqrt(2) = 2.83` e-folds for `Delta M = mu`.
`COSM` estimates that at an Eddington-limited rate with `epsilon = 0.1` this takes
`~4e7 yr`, so **gas can bring the binary to the gravitational-wave stage in under
`1e8 yr`**, comfortably inside a Hubble time.

**The caveat `COSM` attaches immediately**: the argument assumes mass simply piles
up at the rim. Simulations show the binary's quadrupolar forcing drives streams
inward from the rim, some accreted by the binary and the rest flung back to the
disk at super-Keplerian velocities. The real torque budget is viscous,
gravitational and accretion-driven together, and is not this simple.

## The chain, and where it is weakest

| Stage | Mechanism | Status |
|---|---|---|
| kpc to pc | dynamical friction | understood |
| **pc to ~1e-2 pc** | **stellar hardening, loss cone** | **may stall: the last parsec problem** |
| `1e-2 pc` to merger | gravitational radiation | understood, layer 02 |

**The unsolved step is in the middle**, and gas is the leading candidate for
bypassing it. This matters directly for pulsar timing: whether massive black hole
binaries merge at all, and at what rate, sets the stochastic background those
arrays are searching for. See
`skills/knowledge/01_fundamentals/gw_frequency_bands.md` for the band.

## Failure modes

1. **Assuming dynamical friction carries the binary all the way in.** It stops
   working once a bound binary forms.
2. **Assuming faster means more friction.** `dV/dt ~ -V^-2` at high speed;
   efficiency peaks near the local dispersion.
3. **Treating the last parsec problem as a slow-convergence issue.** The binary can
   stall indefinitely if the loss cone stays empty.
4. **Assuming a spherical galaxy model settles it.** Loss-cone refilling depends on
   triaxiality and rotation, which spherical models exclude by construction.
5. **Taking the gas estimate at face value.** `COSM` flags that the pile-up
   assumption fails in simulations.
6. **Using `v_c = sqrt(2) sigma` outside an isothermal sphere.** The flat rotation
   curve is a property of that profile.

## Boundary of this source

`COSM` Secs. 5.5.1 to 5.5.3 give the derivations; this file carries the chain and
the obstruction. Loss-cone refilling in triaxial and rotating galaxies, the
resulting pulsar-timing background predictions, and the recoil of the merged
remnant are all outside these notes.

## Source

Celoria, Oliveri, Sesana & Mapelli (2018), arXiv:1807.11489, Secs. 5.5.1, 5.5.2,
5.5.3, Eqs. (5.70), (5.71).
