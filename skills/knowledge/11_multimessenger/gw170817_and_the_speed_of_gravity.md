---
id: gw170817-and-the-speed-of-gravity
title: A 1.7 second delay over 130 million years is the tightest test in this repository
layer: 11_multimessenger
version: 0.1.0
maturity: provisional
primary_source: Nicholl & Andreoni (2024), arXiv:2410.18274; Corsi et al. (2024), Front. Astron. Space Sci. 11, 1386748
source_equations: []
requires:
  - cosmological-propagation-and-standard-sirens
used_by:
  - counterpart-searches-and-the-galaxy-count
checks:
  - scripts/check_gw170817.py
---

## Purpose

GW170817 is the only gravitational-wave event with a secure electromagnetic
counterpart, and the single most consequential number to come out of it is not a mass,
a distance or a Hubble constant. **It is a time difference of `1.7 s` measured against a
propagation time of `130` million years.** This file derives the bound that follows,
places it against the other tests in this repository, and states the two assumptions it
rests on, both of which are astrophysical rather than gravitational.

## Core computation

A short gamma-ray burst, GRB 170817A, arrived `1.7 s` after the gravitational-wave
merger time, from a source at `40 Mpc`. The light travel time over that distance is

```
T  =  D / c  =  40 Mpc / c  =  4.117e15 s  =  130.5 Myr
```

**[verified]**. If both messengers left the source at the same instant, the fractional
difference in their propagation speeds is

```
|dv| / c  =  dt / T  =  1.7 / 4.117e15  =  4.1e-16
```

**[verified]**. Allowing the gamma rays to be emitted up to `10 s` after the merger,
which is the conservative astrophysical range, loosens this to `2.4e-15`
**[verified]**, and the published bound of order `1e-15` sits inside that window.

## Why this is the tightest test in the repository

Compare the constraint budgets already established elsewhere:

| Test | Where | Fractional sensitivity |
|---|---|---|
| **GW170817 arrival time** | **here** | **`4e-16`** |
| Hulse-Taylor orbital decay | `skills/knowledge/02_binary_dynamics/peters_mathews_enhancement.md` | `~1e-3` |
| ringdown mode consistency | `skills/knowledge/04_black_holes/black_hole_spectroscopy.md` | `~1e-1` |
| post-Newtonian coefficient bounds | `skills/knowledge/09_tests_of_general_relativity/parametrized_post_einsteinian_framework.md` | `~1e-1` to `1e-2` |

**The gap is twelve orders of magnitude, and it comes entirely from the lever arm.** A
test that compares two waveform features within one signal has a lever arm of the
signal duration, seconds. A test that compares two messengers has a lever arm of the
propagation time, `1e15` seconds. Nothing about the measurement is more precise;
**the baseline is longer by the same factor that the bound is tighter.**

This is why the result was decisive for modified gravity. Any theory in which tensor
perturbations propagate at `c_T` different from `c` was constrained at the `1e-15`
level in a single observation, and
`skills/knowledge/06_propagation_and_cosmology/cosmological_propagation_and_standard_sirens.md`
records the propagation framework this constrains.

**It also shows where the next factor comes from, and it is not the timing.** The same
`1.7 s` measured against a short gamma-ray burst at the typical redshift `z ~ 0.5`,
about `2.9 Gpc`, would give `5.7e-18` **[verified]**, `72` times tighter, for no
improvement in any instrument. The bound is limited by the distance to the nearest
counterparted event, so it improves when a *further* one is found, which is the reverse
of the usual situation.

## The chance-coincidence argument

The association rests on a joint probability, not on a mechanism. `NA` records that the
probability of temporal and spatial coincidence between the gamma-ray burst and the
gravitational-wave signal was `5e-8`. **This is the entire logical foundation of the
speed bound**: if the association is wrong, the bound evaporates, and no independent
argument connects the two signals.

## Inputs and output

Input: a merger time from the gravitational-wave data, an arrival time from a
gamma-ray satellite, a distance, and an assumed range for the intrinsic emission delay.
Output: a two-sided bound on `dv/c`. **The output is only as good as the emission-delay
model**, which is astrophysics about jet launching, not gravity.

## Assumptions and domain of validity

Three assumptions, all outside gravitational physics:

1. **The two signals came from the same event.** Supported by the `5e-8` coincidence
   probability, not by a mechanism.
2. **The gamma rays were not emitted more than `~10 s` after the merger.** A longer
   delay weakens the bound proportionally, and there is no observational handle on the
   delay for a single event.
3. **The gamma rays were not emitted *before* the merger.** This is what makes the
   bound two-sided rather than one-sided, and it is a modelling statement.

The bound applies to the propagation speed **at the frequencies and over the redshift
sampled**: `z = 0.0099`, gravitational-wave frequencies of tens to hundreds of hertz,
gamma rays at hundreds of keV. A frequency-dependent or redshift-dependent modification
is not constrained at `1e-16` outside that range.

## Conventions

`dt` is the observed arrival-time difference, positive when the electromagnetic signal
arrives later. Distances are luminosity distances; at `z = 0.01` the distinction from
comoving distance is a one-percent effect and is below the precision that matters here.
`NA` denotes Nicholl & Andreoni, `Corsi` the Frontiers review.

## Failure modes

1. **Quoting `4e-16` as the published bound.** That is the value for zero emission
   delay. The published bound is asymmetric and looser, because the delay is unknown.
2. **Reading this as a bound on the graviton mass.** A massive graviton gives a
   *frequency-dependent* speed; this measurement uses a single effective frequency and
   constrains the frequency-independent part. The two are different tests, and
   `skills/knowledge/09_tests_of_general_relativity/parametrized_post_einsteinian_framework.md`
   keeps them at different post-Newtonian orders.
3. **Assuming a closer event would give a better bound.** It would give a worse one.
   The bound scales as `1/D`, so the constraint improves with distance, and a Galactic
   event would be useless for it.
4. **Forgetting that this required a gamma-ray burst, not a kilonova.** The kilonova
   was found `11` hours later and carries no timing information at this level. Only the
   prompt emission does, and `what_emits_light_and_what_does_not.md` explains why most
   mergers will not produce a detectable one.
5. **Treating the coincidence probability as a detection significance.** `5e-8` is the
   probability of chance association given both detections. It is not the significance
   of either detection.
6. **Using the bound to constrain scalar or vector polarizations.** It constrains the
   speed of the tensor modes that the detectors measured, nothing else.

## Boundary of this source

`NA` and `Corsi` are observational reviews. **Neither derives the bound from the delay
and the distance**; both quote the order of magnitude and cite the collaboration paper.
The arithmetic, the comparison against the other tests in this repository, and the
observation that the bound improves with distance are done here. Neither review treats
the modified-propagation formalism, which is layer 06's still-needed entry, nor the
frequency dependence that separates this test from a graviton-mass bound.

## Source

Nicholl, M. and Andreoni, I. (2024). "Electromagnetic follow-up of gravitational waves:
review and lessons learned." *Phil. Trans. R. Soc. A*. arXiv:2410.18274v1. Sec. 3(a).
**Open access.**

Corsi, A. *et al.* (2024). "Multi-messenger astrophysics of black holes and neutron
stars as probed by ground-based gravitational wave detectors: from present to future."
*Front. Astron. Space Sci.* **11**, 1386748. Secs. 1, 2.1. **Open access.**
See `references/sources.md`.
