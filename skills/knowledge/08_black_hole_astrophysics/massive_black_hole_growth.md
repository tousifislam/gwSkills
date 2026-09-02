---
id: massive-black-hole-growth
title: Eddington-limited growth, and the efficiency that is an ISCO in disguise
layer: 08_black_hole_astrophysics
version: 0.1.0
maturity: provisional
primary_source: celoria-oliveri-sesana-mapelli-2018
source_equations: ["5.20", "5.21", "5.22", "5.50", "5.51"]
requires: [formation-channels, innermost-circular-orbit, final-mass-and-spin]
used_by: []
checks: scripts/check_bh_astrophysics.py
---

## Purpose

How massive black holes get massive, the timescale that limits it, and a number
that turns out to be the same number layer 04 uses for something else entirely.

## The radiative efficiency is the ISCO binding energy

Gas spiralling through a disk radiates the binding energy it loses. A parcel
arriving from rest at infinity and settling at the inner rim `r_rim` has released

```
Delta E = G m M / (2 r_rim)   =>   L = G Mdot M / (2 r_rim)   [COSM Eq. (5.21)]

with r_rim = beta (2 G M / c^2):   L = (1/(4 beta)) Mdot c^2 = epsilon Mdot c^2
                                                              [COSM Eq. (5.22)]
```

so `epsilon = 1/(4 beta)`. **[verified]**: `beta = 3` for a Schwarzschild black
hole, whose ISCO sits at `6 G M/c^2 = 3 x (2 G M/c^2)`, gives `epsilon = 0.083`;
`beta = 1` for a maximally spinning one gives `0.25`. `COSM` quotes 0.08 and 0.25.

`COSM` calls this "a very rough estimate based on Newtonian physics" and gives the
full general-relativistic values: **`epsilon = 0.057` for Schwarzschild** and
`0.42` for maximal Kerr.

**That 0.057 is not a new number.**

```
epsilon = 1 - E_ISCO/mu = 1 - (1-2u)/sqrt(1-3u) at u = 1/6 = 1 - sqrt(8/9) = 0.057191
```

**[verified]** to be **identical** to the extreme-mass-ratio limit of the
gravitational-wave radiated energy in
`skills/knowledge/04_black_holes/final_mass_and_spin.md`, which anchors the remnant fits.

**Same number, same origin, two unrelated processes.** A test particle spiralling
to the ISCO releases `5.7%` of its rest mass whether that energy leaves as photons
from an accretion disk or as gravitational waves from an inspiral. The ISCO does
not care which channel carries it away. That is the cleanest illustration in this
repository of why the layers are worth having side by side.

The Kerr values differ in the same way: `0.42` here against the much larger
radiated fractions layer 04 quotes for spinning mergers, because a maximally
spinning hole has its ISCO far closer in.

## The Eddington timescale

Balancing radiation pressure against gravity gives the Eddington luminosity, and
dividing the rest energy by it gives the growth clock:

```
t_Edd = M c^2 / L_Edd = sigma_T c / (4 pi G m_p) = 0.45 Gyr    [COSM Eq. (5.50)]
```

**[verified]**: `0.4505 Gyr`. Note what it does **not** contain: **the mass
cancels**. Eddington-limited growth is exponential with a mass-independent
e-folding time, which is why a seed can in principle become supermassive at all.

The growth law [`COSM` Eq. (5.51)]:

```
Mdot = (1 - epsilon) Mdot_acc = f_Edd ( (1-epsilon)/epsilon ) M / t_Edd
```

with `f_Edd = L/L_Edd` the Eddington ratio. **[verified]**: at `epsilon = 0.1` and
`f_Edd = 1` the e-folding time is `50 Myr`, the Salpeter time.

**The efficiency enters inversely.** A more efficient accretor radiates more per
unit mass swallowed and therefore **grows more slowly**. Pushing `epsilon` from
`0.057` to `0.42` slows growth by roughly an order of magnitude, so a rapidly
spinning hole is a poor grower. That coupling is why spin and growth history
cannot be discussed separately.

## Why a seed is needed

`COSM`: the need to start from a seed with `M < 1e6 M_sun` "is dictated by the fact
that **no physical mechanism able to monolithically form a billion stellar-mass
compact object is known**". And Soltan's argument "favours a picture in which most
of today's massive black hole mass has been accreted along the cosmic history"
rather than assembled by mergers.

So the growth problem has two halves: make a seed, then grow it, and the Eddington
clock says how much time the second half needs.

## Assumptions and domain of validity

1. **Spherical, steady, Eddington-limited** accretion. Real accretion is episodic
   and can exceed Eddington.
2. The efficiency argument assumes a **thin disk** truncated at the ISCO. Thick or
   advection-dominated flows radiate far less efficiently.
3. `t_Edd` is mass independent only while `epsilon` and `f_Edd` are constant. Both
   change as the hole spins up.
4. `COSM` is 2018. Seeding mechanisms and the observational constraints on early
   quasars have moved on.

## Failure modes

1. **Treating `epsilon = 0.1` as a constant of nature.** It runs from `0.057` to
   `0.42` with spin, and the growth rate runs inversely.
2. **Assuming a more efficient accretor grows faster.** The opposite.
3. **Quoting `t_Edd = 0.45 Gyr` as a growth e-folding time.** The e-folding time is
   `epsilon t_Edd / ((1-epsilon) f_Edd)`, about 50 Myr at `epsilon = 0.1`.
4. **Forgetting that the mass cancels in `t_Edd`.** Growth is exponential, not
   linear.
5. **Using the Newtonian `epsilon = 1/(4 beta)` for a real disk.** It gives 0.083
   where general relativity gives 0.057.
6. **Assuming mergers built today's massive black holes.** Soltan's argument
   favours accretion.

## Boundary of this source

`COSM` Secs. 5.2.1 (Bondi accretion), 5.3 (mass measurements), 5.4.4 (seeding
mechanisms) and 5.5 (massive black hole binaries, dynamical friction, stellar
hardening and the gas interaction) are not carried here. The last of those, and the
final-parsec problem it contains, is the most important omission in this layer.

## Source

Celoria, Oliveri, Sesana & Mapelli (2018), arXiv:1807.11489, Secs. 5.2.2, 5.2.3,
5.4.2, Eqs. (5.20)-(5.22), (5.50), (5.51).
