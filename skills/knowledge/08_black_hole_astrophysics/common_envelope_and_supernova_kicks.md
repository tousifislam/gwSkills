---
id: common-envelope-and-supernova-kicks
title: The isolated channel, and the two things that nearly always destroy it
layer: 08_black_hole_astrophysics
version: 0.1.0
maturity: provisional
primary_source: celoria-oliveri-sesana-mapelli-2018
source_equations: ["3.8", "3.10", "3.11", "3.12", "3.13", "3.14", "3.15", "3.18"]
requires: [formation-channels]
used_by: []
checks: scripts/check_isolated_channel.py
---

## Purpose

[[formation-channels]] names the ingredients of the common-evolution channel.
This file is the two that decide whether anything survives it: the supernova, and
the common envelope.

## A binary can be destroyed by mass loss alone

Two stars in a circular orbit of separation `a_i` have relative velocity
`v_i = sqrt(G(M_1+M_2)/a_i)` [`COSM` Eq. (3.8)]. The first star explodes,
instantaneously leaving a remnant `M_c < M_1` and ejecting `Delta M = M_1 - M_c`.
The positions have not moved, but the binding has changed. The system stays bound
if

```
v_f <= v_e = sqrt( 2 G (M_2 + M_c) / a_i )                    [COSM Eq. (3.10)]
```

**For a perfectly symmetric explosion there is no kick at all, `v_f = v_i`, and the
condition still bites:**

```
Delta M <= (M_1 + M_2) / 2                                    [COSM Eq. (3.11)]
```

**[verified]** by deriving it from Eq. (3.10). **A binary is unbound if the
supernova ejects more than half the total mass of the system**, with no asymmetry
required. That is the classical result, and it is a hard geometric limit rather
than a modelling choice.

## And usually it is destroyed by the kick

Real explosions are asymmetric. `COSM` explains the mechanism for neutron stars:
the collapsing outer shells bounce against the hard, degeneracy-supported new-born
core, and since the bounce is unlikely to be symmetric, momentum conservation
recoils the remnant.

Proper motions of Milky Way neutron stars give typical kicks around
**250 km/s**, and the natal distribution is modelled as a Maxwellian with
`sigma_v = 190 km/s`:

```
f(v) = sqrt(2/pi) ( v^2 / sigma_v^3 ) exp( -v^2 / (2 sigma_v^2) )
                                                              [COSM Eq. (3.12)]
```

**[verified]** normalised, with mode `sqrt(2) sigma_v = 269 km/s` and mean
`2 sigma_v sqrt(2/pi) = 303 km/s`, bracketing the quoted 250.

Now compare that with what the binary can absorb. The orbital velocity is the
entire budget. **[verified]**, in km/s:

| `M_1+M_2` | `1 AU` | `10 AU` | `100 AU` |
|---|---|---|---|
| `20 M_sun` | 133 | 42 | 13 |
| `60 M_sun` | 231 | 73 | 23 |
| `100 M_sun` | **298** | 94 | 30 |

`COSM`'s quoted `10` to `100 km/s` corresponds to the wider separations, tens of AU,
which is where massive binaries sit before a common envelope. **Across almost all of
this table the typical kick of `250 km/s` exceeds the orbital velocity**, and `COSM`
concludes that kicks "destroy the vast majority of the systems".

**The exception is instructive.** Only the tightest *and* heaviest systems, around
`100 M_sun` at `1 AU`, reach `298 km/s` and can absorb a typical kick.
**[verified]** So the supernova acts as a filter favouring heavy, tight binaries,
which is the same direction the dynamical channel's bottleneck favours in
[[dynamical-hardening-and-gw-crossover]]. **Two unrelated mechanisms, both
selecting for heavy binaries.**

## The common envelope, and the two parameters nobody knows

If the binary survives, it must still be brought from an AU-scale orbit to one
that merges in a Hubble time. The common envelope does that. `COSM` is candid that
a proper treatment needs 3D hydrodynamics with nuclear reactions and that "we do
not have a clear solution to the problem", but energy balance gives the shape.

The envelope's binding energy, with `lambda` a **concentration parameter** set by
the density profile:

```
E_env,i = - G M_gs M_env / (lambda R_L)                       [COSM Eq. (3.13)]
```

For `rho(r) ~ r^-gamma`, a larger `gamma` means a more concentrated envelope and a
**smaller** `lambda`, hence **more** extractable binding energy.

Setting the orbital energy released, with efficiency `alpha_ce`, equal to the
envelope's binding energy [`COSM` Eqs. (3.15), (3.16)] gives

```
a_f / a_i = ( M_core / M_gs ) / [ 1 + 2 a_i M_env / (lambda alpha_ce R_L M_BH) ]
                                                              [COSM Eq. (3.18)]
```

**[verified]** by deriving it from the energy balance rather than transcribing it.

**`COSM`'s own verdict: "the evaluation of `lambda` ... and `alpha_ce` ... suffer
from large physical uncertainties."** The single step that decides whether the
isolated channel produces merging binaries at all is controlled by two parameters
that are not known.

`COSM` also notes an **alternative** that avoids the problem entirely: in
chemically homogeneous evolution, tides in massive contact binaries induce high
spins, rotational mixing prevents a clean core-envelope separation, the stars never
become giants, and a compact binary forms **without any common envelope phase**.

## The rate estimate that is two orders of magnitude too high

`COSM` Sec. 3.5 builds a deliberately crude estimate, and its value is that it
fails honestly. **[verified]** arithmetic at each step:

| Step | Value |
|---|---|
| Stellar mass density today | `3e8 M_sun/Mpc^3`, so `~3e8` stars/Mpc³ |
| Salpeter IMF, fraction above `30 M_sun` | `0.3%` |
| `70%` of massive stars in binaries, two per binary | `~3e5` progenitor binaries/Mpc³ |
| Spread over `10 Gyr` of steady star formation | `3e-5 /yr/Mpc^3` |
| Converted | **`3e4 /yr/Gpc^3`** |

`COSM`: that is "**about two orders of magnitude higher than the upper end of the
90% confidence interval estimated by LIGO**".

The paper then names where the excess goes, and each is a real physical process:

1. **Most binaries are disrupted by the first supernova**, easily an order of
   magnitude.
2. **Common envelope may be too efficient**, merging the black hole with the
   secondary's core before it explodes, so no binary forms at all.
3. **Star formation is not steady.** The cosmic rate peaks at `z ~ 1.5` about an
   order of magnitude above today, while the measured rate is local.

**Every one of the three corrections points the same way, downwards.** That is the
useful lesson: the channel is not rate-limited by how many progenitors exist, it is
rate-limited by how few survive.

## Failure modes

1. **Assuming a symmetric supernova is safe.** Losing more than half the total
   mass unbinds the binary with no kick at all.
2. **Quoting a single kick velocity.** It is a distribution, with mode 269 and mean
   303 km/s for `sigma_v = 190`.
3. **Comparing a kick to the orbital velocity of the wrong orbit.** The relevant
   `v_i` is at the pre-supernova separation.
4. **Treating `alpha_ce` and `lambda` as known.** They are the dominant uncertainty
   in the channel.
5. **Assuming a smaller `lambda` is worse.** A more concentrated envelope releases
   *more* binding energy, so it tightens the orbit more.
6. **Using the 2018 rate estimate.** It is a deliberate upper limit and is two
   orders of magnitude high.
7. **Assuming the common envelope is unavoidable.** Chemically homogeneous
   evolution skips it.

## Boundary of this source

`COSM` Secs. 3.1 and 3.2 develop the binary potential and Roche-lobe mass transfer
that precede all of this, and are not carried here. Population synthesis, which is
how these parameters are actually confronted with data, is outside the lecture
notes entirely.

## Source

Celoria, Oliveri, Sesana & Mapelli (2018), arXiv:1807.11489, Secs. 3.3, 3.4, 3.5,
Eqs. (3.8)-(3.18). The kick distribution is attributed there to Hobbs et al., the
chemically homogeneous channel to Mandel & de Mink and Marchant et al.
