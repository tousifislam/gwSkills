---
id: horizon-tests
title: Every horizon observable depends on the logarithm of the surface location, so thirty orders of magnitude buy a factor of four
domain: fundamental_physics
version: 0.1.0
status: open
maturity: active-research
origin_type: white-paper
statement_strength: community-identified-opportunity
question: Can an observation distinguish a horizon from a surface just outside one, when the two known observables both depend on the surface location only logarithmically?
requires: [definition-of-a-black-hole, spectral-instability-and-echoes, vanishing-tidal-love-numbers, black-hole-response-and-late-time-tails, causal-structure-and-penrose-diagrams]
possible_routes: [echo searches, tidal Love number measurement, inspiral absorption and tidal heating, population-level constraints from many events]
software: [qnm, qnmfits, bhptoolkit]
sources: [arXiv:2205.01597, arXiv:2311.01300]
checks: scripts/check_logarithmic_wall.py
---

## Question

How much better does an observation have to be to move a bound on the horizon by an
order of magnitude?

## Why it matters

"Testing the horizon" is stated as a goal by every next-generation science case. The goal
has a structural obstruction independent of the instrument, and the obstruction is the
same in every channel.

## The size of the gap

Parameterise the alternative by `epsilon`, the fractional proper distance by which a
reflecting surface sits outside where the horizon would be. Two observables have been
proposed, and both depend on `epsilon` only through `ln epsilon`.

**Echo delay.** The round trip from the light ring to the surface diverges
logarithmically as the surface approaches the horizon, giving `dt ~ 4 M |ln epsilon|`.
For a `60` solar mass remnant:

| `epsilon` | echo delay | echo frequency |
|---|---|---|
| `1e-5` | `1.4e-2` s | `73` Hz |
| `1e-10` | `2.7e-2` s | `37` Hz |
| `1e-20` | `5.4e-2` s | `18` Hz |
| `1e-40` | `1.1e-1` s | `9.2` Hz |

**Tidal deformability.** [[vanishing-tidal-love-numbers]] establishes that a black hole's
Love number vanishes identically. A surface at `epsilon` gives a non-zero value suppressed
as `1 / |ln epsilon|`.

**The logarithmic wall.** Going from `epsilon = 1e-10` to `epsilon = 1e-40` is thirty
orders of magnitude in the physics being constrained, and in the observables it is

```
|ln 1e-40| / |ln 1e-10|  =  4.00
```

exactly: a factor of four in the echo delay and in the Love number for thirty orders of
magnitude in `epsilon`. The two channels give the same factor because they are the same
logarithm, so combining them does not help: they are two readings of `ln epsilon`.

A bound of `epsilon < 1e-20` therefore states that an `O(1)` quantity was measured to
tens of percent. The exponent in the bound is an artefact of the parameterisation, not a
measure of how well the horizon was tested.

Checked in `scripts/check_logarithmic_wall.py`: `check_the_tabulated_echo_delays`,
`check_thirty_orders_buys_a_factor_of_four`, `check_the_two_channels_carry_the_same_logarithm`,
`check_the_mass_scaling_is_separate_from_the_logarithm`.

## What is established

- [[definition-of-a-black-hole]]: what a horizon is, and that it is a global property, so
  no local measurement can establish one.
- [[vanishing-tidal-love-numbers]]: the exactly-zero result that makes any non-zero
  measurement meaningful.
- [[spectral-instability-and-echoes]]: the ringdown spectrum is unstable to perturbations
  far from the horizon, a second reason echoes are hard to interpret.
- [[black-hole-response-and-late-time-tails]]: what the unmodified response looks like,
  and it is not featureless.

## What is missing

1. **An observable that depends on `epsilon` as a power rather than a logarithm.** None is
   known. This is the research problem, and it is more valuable than any improvement to
   the existing channels.
2. **A statistical statement.** The delay is logarithmic, and the *amplitude* of a
   reflected pulse depends on the reflectivity, a separate parameter that is not
   logarithmically suppressed. Constraining reflectivity rather than location may be the
   better-posed question, and it is not the one usually asked.
3. **Separating an echo from the ordinary response.**
   [[spectral-instability-and-echoes]] establishes that the mode spectrum is
   unstable, so a late-time feature is not automatically new physics.

## Possible routes

| Route | What it gains |
|---|---|
| Echo searches | A factor of `4` for `1e30` in `epsilon`, and the amplitude, which is not logarithmic |
| Love number measurement | Same logarithm, so no independent information about `epsilon` |
| Tidal heating during inspiral | Constrains the absorption at the surface, i.e. the reflectivity, rather than `epsilon` |
| Population constraints | Many events, each weak, and the logarithm is unchanged |

Tidal heating addresses item 2, not item 1. Horizon absorption is a small correction to
the flux: `Edot_H / Edot ~ v^8` for a non-spinning hole (Poisson and Sasaki,
arXiv:gr-qc/9412027) and `~ v^5` for a spinning one (Tagoshi, Mano and Takasugi,
arXiv:gr-qc/9711072). A reflecting object removes part of it, so the dephasing it leaves
bounds the reflectivity. For LISA extreme-mass-ratio inspirals around rapidly spinning
objects the projected bound is at the `0.01` percent level (Datta et al.,
arXiv:1910.07841). It carries no power-law information about `epsilon`.

## How you would know you succeeded

A measurement that constrains `epsilon` through something other than `ln epsilon`, or an
argument that no such observable exists. Either would settle the subject; at present it
is neither settled nor being asked.

## Epistemic status

Horizon tests, echoes and exotic compact objects are named as targets by the LISA
fundamental physics white paper [community-identified-opportunity]. The
`4M |ln epsilon|` delay and the `1/|ln epsilon|` Love number suppression are standard.
Derived here, not in the sources [agent-generated-hypothesis]: the observation that both
channels carry the same logarithm and are therefore not independent, the exact factor of
`4` for `1e30`, the reading that the exponent in a bound on `epsilon` is an artefact of
parameterisation, and the argument that tidal heating is the non-logarithmic channel.

## Sources

Arun, K. G. *et al.* (2022). *New Horizons for Fundamental Physics with LISA*.
arXiv:2205.01597. Open access.

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. Open access. Sec. 2.7.
