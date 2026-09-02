---
id: ultralight-fields
title: A detector's mass range fixes the boson mass it can probe, and a thousandfold gap sits between the instruments
domain: fundamental_physics
version: 0.1.0
status: open
maturity: active-research
origin_type: white-paper
statement_strength: community-identified-opportunity
question: Which boson masses can gravitational-wave observations reach, and does any single instrument cover a range worth calling a search?
requires: [superradiance, kerr-qnm-spectrum, final-mass-and-spin, gw-frequency-bands, massive-black-hole-mass-measurements]
possible_routes: [spin distribution of observed black holes, continuous waves from boson clouds, resonant depletion during inspiral, stochastic background from clouds]
software: [qnm, bhptoolkit, lalsuite]
sources: [arXiv:2205.01597]
checks: scripts/check_boson_mass.py
---

## Question

**Superradiance turns a black hole into a detector for one boson mass. Which one?**

## Why it matters

**The answer is fixed by the black hole's mass and nothing else**, which makes this the
rare case where the reach of an experiment is set by the astrophysics of its sources
rather than by its sensitivity. It also means the search strategy is a choice of source
population, not a choice of pipeline.

## The size of the gap

[[superradiance]] establishes the condition: a bosonic field grows when
`omega < m Omega_H`. The instability is strongest when the field's Compton wavelength is
comparable to the black hole, that is when the gravitational fine structure constant
`alpha = G M mu / (hbar c^3)` is of order one. Solving for the boson mass gives
`mu ~ hbar c^3 / (G M)`, and evaluating it: **[verified]**

| black hole | `mu` at `alpha = 1` | reached by |
|---|---|---|
| `10` solar masses | `1.3e-11` eV | LIGO, Virgo, KAGRA |
| `60` solar masses | `2.2e-12` eV | LIGO, Virgo, KAGRA |
| `1e4` solar masses | `1.3e-14` eV | nothing, currently |
| `1e6` solar masses | `1.3e-16` eV | LISA |
| `1e8` solar masses | `1.3e-18` eV | LISA, pulsar timing |

**The mass reach and the boson reach are the same statement inverted**, since
`mu ~ 1/M`. Two consequences follow and neither is usually stated.

**The instruments do not overlap.** Taking `5` to `100` solar masses for ground-based
detectors and `1e5` to `1e8` for LISA:

```
ground-based    1.3e-12  to  2.7e-11 eV
LISA            1.3e-18  to  1.3e-15 eV
```

**The two ranges are separated by three orders of magnitude with nothing between them**
**[verified]**, and the gap corresponds exactly to the `1e2` to `1e5` solar mass black
holes that nothing currently detects. **The boson mass gap and the black hole mass gap are
the same gap**, which follows immediately from `mu ~ 1/M` and is why no improvement in
sensitivity at either end can close it.

**A null result is a statement about one decade, not about ultralight bosons.** Because
`alpha` must be within roughly an order of magnitude of one for the instability to grow
within a Hubble time and still be observable, **each source population covers about one
decade in `mu`**. Excluding a decade is a real result and is often reported as though it
were a general exclusion.

## What is established

- [[superradiance]]: the condition, and that it needs a spinning black hole.
- [[final-mass-and-spin]]: merger remnants have `a ~ 0.7`, so they satisfy it.
- [[gw-frequency-bands]]: which instrument sees which mass.
- [[massive-black-hole-mass-measurements]]: how the primary masses are known.

## What is missing

1. **The intermediate range.** `1.3e-15` to `1.3e-12` eV requires black holes of `1e2` to
   `1e5` solar masses. **This is a decisive argument for a decihertz instrument** and it is
   rarely made in these terms.
2. **A spin-distribution constraint that accounts for formation.** A cloud spins the black
   hole down, so a deficit of high spins at a particular mass is the signature. It competes
   with astrophysical explanations for the same deficit, and separating them is a
   population problem, not a waveform problem.
3. **Continuous-wave searches at the cloud's annihilation frequency**, which is set by
   `mu` and therefore inherits the same one-decade-per-population structure.

## Possible routes

- **The spin distribution of observed black holes**, available now, and confounded.
- **Continuous waves from the cloud**, a direct detection with an unknown source location.
- **Resonant depletion during an inspiral**, which is a waveform effect and connects this
  to [[environmental-effects-in-waveforms]].
- **A stochastic background from the population of clouds.**

## How you would know you succeeded

An exclusion or detection stated as a bound on `mu` over a specified decade, with the
black hole population that supports it named. Bounds quoted without their supporting mass
range are not comparable between experiments, and are usually presented as if they were.

## Epistemic status

Ultralight bosons and superradiance are named by the LISA fundamental physics white paper
[**community-identified-opportunity**]. The `alpha ~ 1` condition is standard. **The
tabulated boson masses were computed here from `mu = hbar c^3/(G M)`, and the three-order
gap between the instruments, its coincidence with the black hole mass gap, and the
one-decade-per-population reading of a null result are derived here.**

## Sources

Arun, K. G. *et al.* (2022). arXiv:2205.01597. **Open access.**
