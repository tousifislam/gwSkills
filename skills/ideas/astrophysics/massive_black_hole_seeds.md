---
id: massive-black-hole-seeds
title: A hundred solar mass seed reaching a billion by redshift seven needs a ninety-five percent duty cycle since the Big Bang
domain: astrophysics
version: 0.2.0
status: open
maturity: established-open-problem
origin_type: white-paper
statement_strength: community-consensus
question: Which seeds grew into the billion-solar-mass quasars observed at redshift seven, and can gravitational waves distinguish the light and heavy scenarios?
requires: [seeds-and-the-high-redshift-growth-problem, massive-black-hole-growth, bondi-accretion-and-nuclear-length-scales, massive-black-hole-binaries, core-collapse-and-evaporation, cosmological-propagation-and-standard-sirens]
possible_routes: [mass function of merging massive black holes at high redshift, the occupation fraction in low-mass galaxies, the merger rate as a function of seed mass, direct detection of seed-mass mergers]
software: [cBHBd, Rapster, fastcluster_open]
sources: [arXiv:2203.06016, arXiv:1904.09326, arXiv:1903.06867]
checks: scripts/check_seed_growth.py
---

## Question

**Light seeds or heavy seeds, and which measurement decides it?**

## Why it matters

This is the single question LISA's massive black hole science is built around, and unlike
most of this repository's open problems it is decidable by a counting measurement rather
than by a modelling advance. **The answer is in the mass function**, if the mass function
can be measured at the redshifts where seeds are still visible as seeds.

## The size of the gap

**The constraint is a race against the age of the universe.** Eddington-limited growth is
exponential with an e-folding time of about `45` Myr at a radiative efficiency of `0.1`.
Reaching `1e9` solar masses by redshift `7`, when the universe is `761` Myr old
**[verified]** for Planck parameters, requires: **[verified]**

| seed | e-foldings needed | time at Eddington | **duty cycle required** |
|---|---|---|---|
| **`100`** solar masses | `16.1` | `725` Myr | **`95 %`** |
| `1e3` | `13.8` | `622` Myr | `82 %` |
| `1e5` | `9.2` | `414` Myr | `54 %` |

**A light seed must accrete at the Eddington limit for ninety-five percent of the age of
the universe, starting immediately.** That is not a constraint that a slightly different
seed mass relieves: the requirement is logarithmic in the seed mass, so **lowering the
seed by a factor of `10` costs only `2.3` more e-foldings, `104` Myr**, which is a seventh
of the entire available time **[verified]**. **The tension is severe and it is shallow**,
and both halves of that matter: it cannot be fixed by adjusting the seed mass, and it can
be fixed by any mechanism that provides a modest amount of super-Eddington growth or an
earlier start.

**Which is exactly why the seed question is not answerable from the quasars.** The
observed endpoint is consistent with several histories. **The discriminating measurement is
at the other end**, on the seeds themselves.

## What is established

- [[seeds-and-the-high-redshift-growth-problem]]: the problem as posed.
- [[massive-black-hole-growth]]: the Eddington argument and the accretion channels.
- [[core-collapse-and-evaporation]]: how a dense cluster makes a heavy seed.
- [[massive-black-hole-binaries]]: what merges, and the pairing timescale.

## What is missing

1. **The occupation fraction of low-mass galaxies.** Light seeds predict black holes in
   nearly every galaxy; heavy seeds predict them in few. **This is the cleanest
   discriminator and it is an electromagnetic measurement**, hard because the black holes
   are small and the galaxies are faint. Natarajan *et al.* (2019) place it alongside two
   others that survive the erasure below: **local scaling relations at low black hole
   mass**, and **high-redshift luminosity functions of accreting black holes**.
2. **The merger rate at seed masses.** LISA can detect `1e3` to `1e5` solar mass mergers
   to high redshift. **The rate is the observable and it differs between scenarios by
   orders of magnitude**, but see item 3.
3. **The delay between galaxy merger and black hole merger.** A black hole pair must reach
   sub-parsec separations before gravitational radiation takes over. **That delay is
   uncertain by an order of magnitude and it multiplies every predicted rate**, so a rate
   measurement constrains the product of the seed model and the delay model, not either
   one.

Item 3 is the reason a rate alone will not settle it, and it is why the mass function
matters more than the rate: **the delay distribution changes when mergers happen, and the
seed model changes what merges.**

Natarajan *et al.* frame the same difficulty more generally and more sharply: **accretion
and mergers over cosmic time erase the initial conditions**, so the question is not which
observable is most precise but which retains any memory of the seed at all. On that test
the high-redshift merger rate wins, because it is measured before most of the erasing has
happened. `intermediate_mass_black_holes.md` is the other side of the same argument: the
seeds are intermediate-mass black holes, so finding them directly is the alternative to
inferring them backwards through the erasure.

## Possible routes

- **The mass function of merging massive black holes**, which is a shape rather than a
  normalisation and is therefore less sensitive to the delay.
- **The occupation fraction**, electromagnetic, and decisive.
- **Direct detection of seed-mass mergers at high redshift**, which requires reaching
  `1e3` solar masses at `z > 10`, where the age of the universe is `472` Myr
  **[verified]** and the growth constraint is far tighter still.
- **Joint modelling of the delay and the seeds**, which is honest and gives up on a clean
  answer.

## How you would know you succeeded

A measured mass function of merging massive black holes at `z > 8`, with the delay
distribution marginalised rather than assumed, distinguishing the light and heavy
scenarios at a stated significance.

## Epistemic status

The seed problem, the growth constraint and LISA's role in resolving it are the LISA
astrophysics white paper's [**community-consensus**]. **The `761` Myr age at redshift
seven, the duty cycles, the observation that the requirement is logarithmic in the seed
mass so that lowering the seed by ten costs a seventh of the available time, and the
argument that the mass function is more robust than the rate because the delay
distribution multiplies the rate are derived here.** The `45` Myr e-folding time assumes
a radiative efficiency of `0.1`; a lower efficiency shortens it and relieves the tension
proportionally.

## Sources

Amaro-Seoane, P. *et al.* (2023). *Astrophysics with the Laser Interferometer Space
Antenna*. Living Reviews in Relativity **26**, 2. arXiv:2203.06016. **Open access.**

Natarajan, P., Ricarte, A., Baldassare, V., Bellovary, J., Bender, P. *et al.* (2019).
*Disentangling nature from nurture: tracing the origin of seed black holes*.
arXiv:1904.09326. **Open access.**

Colpi, M., Holley-Bockelmann, K., Bogdanovic, T., Natarajan, P., Bellovary, J. *et al.*
(2019). *The gravitational wave view of massive black holes*. arXiv:1903.06867.
**Open access.**
