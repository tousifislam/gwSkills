---
id: burst-sources-and-the-energy-distance-wall
title: A supernova at the Galactic centre is below threshold, and the factor that puts it there is the frequency
layer: 11_multimessenger
version: 0.1.0
maturity: provisional
primary_source: Powell & Lasky (2025), PASA DAWES review, arXiv:2410.12105
source_equations: []
requires:
  - effective-stress-energy-tensor
used_by: []
checks:
  - scripts/check_bursts.py
---

## Purpose

Compact binary mergers are the only gravitational-wave sources yet detected. **Every
other predicted source is a burst, and none has been seen.** The usual explanation is
that bursts are weak and hard to model. This file derives the actual arithmetic, and
locates the dominant term, which is not the energy and not the modelling but the
frequency at which the energy comes out.

## Core equation, derived from the Isaacson flux

`skills/knowledge/01_fundamentals/effective_stress_energy_tensor.md` gives the energy flux
carried by a wave. Integrating it over a sphere of radius `D` and over time, for a
signal narrowband about `f`,

```
E_GW  =  4 pi D^2  Int dt  (c^3 / 16 pi G) < hdot+^2 + hdotx^2 >

      =  ( pi^2 c^3 / G )  D^2  f^2  h_rss^2
```

with `h_rss^2 = Int ( h+^2 + hx^2 ) dt`. **[verified]** symbolically. The factor that
matters is **`f^2`**: at a fixed strain amplitude, energy costs go as the square of the
frequency.

## What the O3 searches could actually see

`PL` report that the all-sky short-duration burst searches in O3 were sensitive to
gravitational-wave energies as low as `1e-10 Msun c^2` at `10 kpc` and `70 Hz`.
Inverting the relation gives the corresponding strain **[verified]**:

```
h_rss  =  9.8e-23  Hz^(-1/2)
```

**That number is quoted at `70 Hz`, near the detector's best sensitivity, and it is not
where any burst source emits.** Two penalties compound away from it: the `f^2` in the
energy, and the rise of the noise floor `sqrt(S_n(f))`, which sets the achievable
`h_rss`. Against an analytic aLIGO spectrum **[verified]**:

| `f` | noise penalty | `f^2` penalty | total energy penalty |
|---|---|---|---|
| `70 Hz` | `1.00` | `1.0` | `1.0` |
| `200 Hz` | `0.90` | `8.2` | `6.6` |
| `700 Hz` | `1.06` | `100` | **`112`** |
| `2500 Hz` | `2.65` | `1276` | **`8945`** |

**A search advertised at `1e-10 Msun c^2` is a `1.1e-8 Msun c^2` search where
core-collapse supernova g-modes live**, and a `9e-7 Msun c^2` search at the frequency of
a binary neutron star post-merger remnant. The advertised number is real and the
sources are not near it.

## The wall

Taking representative radiated energies from the simulation literature and applying
both penalties **[verified]**:

| Source | `E_GW / Msun c^2` | `f` | reach |
|---|---|---|---|
| core-collapse supernova, neutrino-driven | `1e-9` | `700 Hz` | **`3.0 kpc`** |
| core-collapse supernova, magneto-rotational | `1e-8` | `700 Hz` | `9.5 kpc` |
| binary neutron star post-merger remnant | `1e-5` | `2500 Hz` | `33 kpc` |
| binary black hole merger, `30 + 30` | `3` | `250 Hz` | `~1 Gpc` |

**The Galactic centre is `8 kpc` away.** A neutrino-driven supernova there is below the
O3 all-sky threshold, and this reproduces `PL`'s statement that the reach is "Galactic"
and the rate "a few per century" from their own quoted sensitivity, **after applying a
factor of `112` that the review does not mention.**

**The whole of gravitational-wave astronomy sits on one number.** A binary black hole
radiates `3e9` times the energy of a neutrino-driven supernova, so it is visible
`5.5e4` times further, over a volume `1.6e14` times larger **[verified]**. That is why
there are more than a hundred mergers and zero of everything else, and no improvement
in search algorithms closes a gap of that size.

## What this implies for multimessenger work

Burst sources are, with one exception, **only ever going to be multimessenger sources**.
A supernova detectable in gravitational waves is Galactic, so it will also be seen in
neutrinos and, unless obscured, in light, and the gravitational-wave data will be one
channel among three rather than a discovery channel. The exception is a source with no
electromagnetic emission at all, such as a cosmic string cusp, where there is nothing to
coordinate with.

This inverts the usual follow-up logic of
`counterpart_searches_and_the_galaxy_count.md`. For mergers, gravitational waves come
first and telescopes chase a sky map. **For bursts, the external trigger comes first**,
and the gravitational-wave search is a targeted one over a known time and sky position,
which is worth roughly a factor of a few in sensitivity because the trials factor
collapses.

## Inputs and output

Input: a radiated energy, a characteristic frequency, and a detector noise curve.
Output: a detection distance. **`h_rss` is not a strain**; it has units of
`Hz^(-1/2)`, and comparing it to a dimensionless amplitude is a units error that will
silently produce a wrong distance.

## Assumptions and domain of validity

The narrowband approximation replaces `Int f^2 |htilde|^2 df` by `f^2` times the
integral, which is good to tens of percent for a signal with a well-defined peak and
poor for the broadband supernova signals it is applied to here. Radiated energies are
representative values from the simulation literature, **not from `PL`**, which quotes
search sensitivities but not source energies; simulation predictions vary between codes
by factors of a few, and `PL` say so. The reach scales as the square root of energy, so
a factor of `10` in a poorly known energy is only a factor of `3` in distance, which is
why the qualitative conclusion is robust even though the inputs are not.

## Conventions

`h_rss` is the root-sum-square strain, `Hz^(-1/2)`. `E_GW` in solar rest masses.
Energies are total radiated, not per mode. `PL` denotes Powell & Lasky.

## Failure modes

1. **Quoting a burst search sensitivity without its frequency.** The energy threshold
   varies by four orders of magnitude across the band. `1e-10 Msun c^2` alone is
   meaningless.
2. **Assuming better algorithms close the gap.** The gap to extragalactic supernovae is
   `1e14` in volume. Search improvements are worth factors of a few.
3. **Treating a targeted search as equivalent to an all-sky one.** Knowing the time and
   sky position removes the trials factor and lowers the threshold, which is why
   external triggers matter so much more here than for mergers.
4. **Using the narrowband formula on a broadband signal.** Supernova emission spans
   `100` to `2000 Hz`; a single `f` is a summary, not the calculation.
5. **Comparing `h_rss` between analyses with different durations.** It integrates over
   the signal, so a longer signal at the same amplitude has a larger `h_rss` and the
   same detectability only if the noise is white over the band.
6. **Expecting a post-merger remnant detection from a binary neutron star merger seen
   at `40 Mpc`.** The reach for the remnant is tens of kiloparsecs. The inspiral is
   detectable a thousand times further than its own post-merger signal, so a
   post-merger detection requires an implausibly close merger, not merely a detected
   one.
7. **Assuming a Galactic supernova is guaranteed to be detected.** At `3 kpc` reach and
   `8 kpc` to the centre, most of the Galaxy is out of range for the neutrino-driven
   case.

## Boundary of this source

`PL` review the astrophysics of every predicted burst class and quote the O3 all-sky
sensitivity and the resulting Galactic reach. **They do not give the energy-distance
relation, do not separate the frequency penalty from the energy, and do not state that
the quoted sensitivity is `112` times worse at the frequency their own principal source
class emits at.** All of that is derived here. `PL` do not cover detection statistics,
the coherent-network reconstruction that burst searches use, or the waveform systematics
between simulation codes beyond noting that they exist.

## Source

Powell, J. and Lasky, P. D. (2025). "The DAWES review: Gravitational-wave burst
astrophysics." *PASA*. arXiv:2410.12105v2. Secs. 1, 2, 3, 11. **Open access.**
The energy flux is that of
`skills/knowledge/01_fundamentals/effective_stress_energy_tensor.md`; the analytic noise curve
is Ajith (2011), arXiv:1107.1267, Eq. (4.7). See `references/sources.md`.
