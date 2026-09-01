---
id: roche-lobes-and-mass-transfer
title: Roche lobes, and the runaway that creates a common envelope
layer: 08_black_hole_astrophysics
version: 0.1.0
maturity: provisional
primary_source: celoria-oliveri-sesana-mapelli-2018
source_equations: ["3.1", "3.2", "3.3", "3.4", "3.5", "3.6", "3.7"]
requires: [common-envelope-and-supernova-kicks]
used_by: []
checks: scripts/check_isolated_channel.py
---

## Purpose

[[common-envelope-and-supernova-kicks]] starts once a common envelope exists.
This file is what produces one: a mass-transfer instability that follows from two
lines of algebra and a sign.

## The Roche lobe

In the co-rotating frame the effective potential is gravity plus centrifugal
[`COSM` Eq. (3.1)], and the Lagrangian points are where its gradient vanishes.
Close to either star the equipotentials are nearly spherical; far away they are
ellipsoidal and elongated along the separation. Between the two regimes there is a
**critical figure-of-eight surface** touching itself at `L1`, and the two halves are
the Roche lobes.

Their shape must be computed numerically, but Eggleton's fit is accurate to about
1 percent:

```
R_1 / a = 0.49 q^(2/3) / [ 0.6 q^(2/3) + ln(1 + q^(1/3)) ]     [COSM Eq. (3.3)]
```

with `q = M_1/M_2`. **[verified]** at its limits and at equal mass:

| `q` | `R_1/a` |
|---|---|
| 0.01 | 0.102 |
| **1** | **0.379** |
| 10 | 0.578 |
| 100 | 0.720 |
| `-> infinity` | **0.817** |

**[verified]**: as `q -> 0` the fit approaches `0.49 q^(1/3)`, and as `q -> infinity`
it saturates at `0.49/0.6 = 0.817`. At equal mass the two lobes together span
`0.758 a`, comfortably inside the separation.

**The lobe grows only slowly with mass ratio**, from `0.38a` at equal mass to a
ceiling of `0.82a`. So the lobe radius is set mostly by the **separation**, and it
is the separation that mass transfer changes.

## Conservative mass transfer, and its sign

Take `M_2` as the donor and `M_1` the accretor, with all transferred mass retained
so that total mass and angular momentum are conserved. Differentiating
`J = mu sqrt(G M a)` [`COSM` Eq. (3.4)] gives

```
adot/a = -2 ( 1 - M_2/M_1 ) ( Mdot_2 / M_2 )                  [COSM Eq. (3.6)]
```

**[verified]** by deriving it from `Jdot = 0` with `Mdot_1 = -Mdot_2`.

Since the donor loses mass, `Mdot_2 < 0`, and the sign of `adot` is decided
entirely by whether the donor is the heavier star: **[verified]**

| | `adot/a` | Orbit |
|---|---|---|
| **donor lighter** than accretor | positive | **expands** |
| donor heavier than accretor | negative | **shrinks** |
| equal masses | zero | unchanged |

Kepler then converts this into a frequency change, `omegadot/omega = -(3/2) adot/a`
[`COSM` Eq. (3.7)]. **[verified]**

## The runaway

Now put the two halves together, which `COSM` develops separately.

**If the donor is the more massive star, mass transfer shrinks the orbit.** A
smaller separation means a smaller Roche lobe. A smaller lobe means the donor
overflows further. Which drives more transfer. Which shrinks the orbit again.

**That is a positive feedback loop, and it is the origin of the common envelope.**
Transfer runs away on a dynamical timescale, the accretor cannot absorb the flow,
and the donor's envelope engulfs both stars, handing over to
[[common-envelope-and-supernova-kicks]].

Conversely, **if the donor is the lighter star the loop is negative**: the orbit
widens, the lobe grows, and transfer shuts itself off. That is stable mass
transfer, and it is why the mass ratio at the onset of overflow is one of the
decisive parameters in binary evolution.

**Which star is heavier at overflow is therefore not a detail.** It selects
between a self-limiting process and a runaway that determines whether the binary
ends as a merging compact pair at all.

## The more general case

`COSM` Eq. (3.5) keeps a parameter `beta` for the fraction of transferred mass that
leaves the system entirely, through winds for instance, with `beta = 0` the fully
conservative case:

```
adot/a = 2 Jdot/J - 2 mudot/mu - beta Mdot_2/M
```

**[verified]** to follow from `J = mu sqrt(G M a)` for arbitrary `beta`. Non-zero
`beta` means the system also loses angular momentum with the escaping matter, which
generally shrinks the orbit further and makes the instability easier to trigger.

## Assumptions and domain of validity

1. **Point masses in a circular orbit**, co-rotating, for the Roche geometry.
2. Eggleton's fit is a fit; the true lobe shape is numerical, and 1 percent is its
   quoted accuracy.
3. Eq. (3.6) assumes **fully conservative** transfer: no mass and no angular
   momentum leave. Real transfer is not.
4. The stability argument here is the orbital response only. The **donor's** radial
   response to losing mass matters equally and depends on its internal structure,
   which `COSM` does not develop.
5. Tides and the donor's rotation are neglected.

## Failure modes

1. **Assuming mass transfer always widens the orbit.** It widens only when the
   donor is the lighter star.
2. **Forgetting which star is the donor.** The sign of `adot` flips with it, and
   with it the stability of the whole process.
3. **Using Eq. (3.6) with significant wind loss.** That is the `beta = 0` case.
4. **Judging stability from the orbital response alone.** The donor's own radial
   response is the other half.
5. **Treating Eggleton's formula as exact.** It is a 1 percent fit.
6. **Expecting the Roche lobe to grow without bound with mass ratio.** It saturates
   at `0.82 a`.

## Boundary of this source

`COSM` Sec. 3.2 gives the orbital response; the donor's structural response, the
distinction between dynamical, thermal and nuclear timescale transfer, and the
resulting stability criteria are outside these notes. Those are what population
synthesis codes actually implement.

## Source

Celoria, Oliveri, Sesana & Mapelli (2018), arXiv:1807.11489, Secs. 3.1, 3.2,
Eqs. (3.1)-(3.7). The Roche lobe fit is Eggleton (1983).
