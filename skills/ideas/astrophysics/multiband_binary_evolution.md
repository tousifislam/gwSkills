---
id: multiband-binary-evolution
title: A thirty solar mass binary is in the LISA band nineteen years before it is in the ground-based one, and that lever arm is four decades in frequency
domain: astrophysics
version: 0.2.0
status: open
maturity: active-research
origin_type: white-paper
statement_strength: community-identified-opportunity
question: What does observing one binary in two bands measure that observing it in either band alone cannot?
requires: [circular-orbital-decay, gw-frequency-bands, chirp-mass, eccentricity-evolution, formation-channels, environmental-effects-in-waveforms, modified-gravity-waveforms]
possible_routes: [archival search triggered by a ground-based detection, LISA-triggered pre-merger alerts, joint inference across bands, eccentricity measurement in the millihertz band]
software: [lalsuite, pycbc, bilby]
sources: [arXiv:2203.06016, arXiv:2205.01597, arXiv:1903.04069]
checks: scripts/check_multiband.py
---

## Correction in v0.2.0

**Version 0.1.0 listed the archival triggered search under "What is missing", saying the
formalism "is not established". That was wrong.** Cutler *et al.* (2019),
arXiv:1903.04069, establishes it and quantifies the gain: a ground-based detection lets
the archived space-based data be searched at known parameters, confidently recovering
inspirals whose signal-to-noise ratio was **originally sub-threshold**, and
**increasing the number of binaries seen in both bands by a factor of `4` to `7`.**

The error is instructive rather than embarrassing, and it is the failure mode this whole
tree is built to have: **an open problem can be closed by a paper the file's author did
not read.** The `Epistemic status` section of every file exists so that a claim like "not
established" is visibly the repository's judgement and not a source's.

## Question

**One source, two detectors, twenty years apart. What is that worth?**

## Why it matters

Multiband observation is usually justified by improved sky localisation and early warning.
**Those are the smaller half of it.** The larger half is that the two bands are separated
by four decades in frequency, and several of the most important open questions in this
repository are questions about a **frequency exponent** rather than about an amplitude.

## The size of the gap

**The timing.** For an equal-mass `30 + 30` solar mass binary, chirp mass `26.1` solar
masses, the time to coalescence from a given frequency is
`t_c = (5/256) M_c (pi M_c f)^(-8/3)`: **[verified]**

| `f` | time to merger |
|---|---|
| `2` mHz | `1405` yr |
| `5` mHz | `122` yr |
| **`10` mHz** | **`19.2` yr** |
| `20` mHz | `3.0` yr |
| `50` mHz | `0.26` yr |

**The steepness is the point.** `t_c` goes as `f^(-8/3)`, so **a factor of `2` in
frequency is a factor of `6.3` in warning time** **[verified]**. A LISA-detectable
stellar-mass binary is either decades away or months away, with very little in between,
and which one it is depends on where it happened to be when the mission started.

**The lever arm.** From `10` mHz to `100` Hz is **four decades in frequency**
**[verified]**, and the corresponding span in the post-Newtonian variable `x` is
`(1e4)^(2/3) = 464`.

**Why that matters more than the localisation.**
[[environmental-effects-in-waveforms]] establishes that an environmental dephasing and a
modified-gravity dipole enter at the same negative post-Newtonian order and are exactly
degenerate within one band. **Separating them requires measuring the exponent, and the
power to measure an exponent is the span in frequency, not the signal-to-noise ratio at
any point in it.** A single ground-based band spanning two decades gives a factor of `(1e2)^(2/3) = 21.5` in
`x`; the multiband combination gives `464`, `21.5` times more, and more importantly it gives it with the two ends
measured by independent instruments with independent systematics **[verified]**.

**And eccentricity.** [[eccentricity-evolution]] establishes that eccentricity decays as
the binary hardens, so by the time a dynamically formed binary reaches the ground-based
band it is circular. **In the millihertz band it is not.** Multiband observation is
therefore the only way to measure the eccentricity of a source whose merger is observed,
and eccentricity is the cleanest discriminator between [[formation-channels]].

## What is missing

1. **A detection.** No stellar-mass binary has been observed in the millihertz band.
2. ~~**The archival search strategy.**~~ **Resolved**, see the correction above. Cutler
   *et al.* establish the triggered search and find it multiplies the multiband sample by
   `4` to `7`. **The gain is large because the threshold is what moves**: the search is at
   known sky position, known masses and known phase, so it costs a handful of trials
   rather than a blind search's many, and sub-threshold signals become confident
   detections. What remains open is narrower: how it behaves against the confusion
   foreground rather than against instrument noise, which is
   `../data_analysis/overlapping_lisa_sources.md`.
3. **Joint inference across two instruments separated by years.** The waveform must be
   coherent across the gap, which is [[lisa-waveform-accuracy-gap]] over `1e5` cycles
   rather than over one band, and no model has been demonstrated to that standard.

Item 3 is where this connects back to waveform modelling, and it is more demanding than
either band alone: **the phase must be right across four decades of frequency, not merely
within each band.**

## Possible routes

- **Archival triggered search**, the cheapest and most likely first detection, and worth
  `4` to `7` times the sample [Cutler *et al.*].
- **LISA-triggered pre-merger alerts**, valuable and rare, given the steep `f^(-8/3)`.
- **Joint exponent measurement**, which is the scientific case this file argues is
  undersold.
- **Eccentricity in the millihertz band**, the formation-channel discriminator.

## How you would know you succeeded

A single binary with a phase model coherent from `10` mHz to `100` Hz, and a measured
post-Newtonian exponent for any deviation, rather than a measured coefficient at an
assumed exponent.

## Epistemic status

Multiband sources are named by the LISA astrophysics and fundamental physics white papers
[**community-identified-opportunity**]. **The `4` to `7` archival factor and the
`Mc >~ 25` solar mass threshold are Cutler *et al.*'s** [**single-group-claim**], and
they replace a "not established" that this file asserted in v0.1.0. **The timing table,
the `f^(-8/3)` steepness and its factor of `6.3` per octave, the `464` span in `x`, and
the argument that the exponent measurement rather than the localisation is the principal
scientific return are derived here**; the last is [**agent-generated-hypothesis**].

The `30 + 30` solar mass example used throughout has a chirp mass of `26.1`
**[verified]**, which clears Cutler *et al.*'s stated multiband threshold of about `25`,
so the timing table describes a system of the kind they are discussing.

## Sources

Amaro-Seoane, P. *et al.* (2023). arXiv:2203.06016. **Open access.**

Arun, K. G. *et al.* (2022). arXiv:2205.01597. **Open access.**

Cutler, C., Berti, E., Jani, K., Kovetz, E. D., Randall, L. *et al.* (2019).
*What we can learn from multi-band observations of black hole binaries*.
arXiv:1903.04069. **Open access.** The source of the correction above.
