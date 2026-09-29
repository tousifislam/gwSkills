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

## Question

One source, two detectors, twenty years apart. What is that worth?

## Why it matters

Multiband observation is usually justified by improved sky localisation and early warning.
The larger return is that the two bands are separated by four decades in frequency, and
several open questions in waveform modelling and fundamental physics concern a frequency
exponent rather than an amplitude.

## The size of the gap

**The timing.** For an equal-mass `30 + 30` solar mass binary, chirp mass `26.1` solar
masses, the time to coalescence from a given frequency is
`t_c = (5/256) M_c (pi M_c f)^(-8/3)`:

| `f` | time to merger |
|---|---|
| `2` mHz | `1405` yr |
| `5` mHz | `122` yr |
| `10` mHz | `19.2` yr |
| `20` mHz | `3.0` yr |
| `50` mHz | `0.26` yr |

`t_c` goes as `f^(-8/3)`, so a factor of `2` in frequency is a factor of `6.3` in warning
time. A LISA-detectable stellar-mass binary is either decades away or months away, with
little in between, depending on its frequency when the mission starts.

**The lever arm.** From `10` mHz to `100` Hz is four decades in frequency, and the
corresponding span in the post-Newtonian variable `x` is `(1e4)^(2/3) = 464`.

**Exponent measurement.** [[environmental-effects-in-waveforms]] establishes that an
environmental dephasing and a modified-gravity dipole enter at the same negative
post-Newtonian order and are exactly degenerate within one band. Separating them requires
measuring the exponent, and the power to measure an exponent is set by the span in
frequency, not by the signal-to-noise ratio at any point in it. A single ground-based band
spanning two decades gives a factor of `(1e2)^(2/3) = 21.5` in `x`; the multiband
combination gives `464`, `21.5` times more, with the two ends measured by independent
instruments with independent systematics.

**Eccentricity.** [[eccentricity-evolution]] establishes that eccentricity decays as the
binary hardens, so a dynamically formed binary is circular by the time it reaches the
ground-based band, and eccentric in the millihertz band. Multiband observation is
therefore the only way to measure the eccentricity of a source whose merger is observed,
and eccentricity is the cleanest discriminator between [[formation-channels]].

Checked in `scripts/check_multiband.py`: `check_the_chirp_mass`, `check_the_timing_table`,
`check_an_octave_is_a_factor_of_six_in_warning_time`, `check_the_frequency_lever_arm`,
`check_the_multiband_span_beats_a_single_band`,
`check_eccentricity_survives_to_the_millihertz_band_only`.

## What is missing

1. **A detection.** No stellar-mass binary has been observed in the millihertz band.
2. ~~**The archival search strategy.**~~ **Resolved.** Cutler *et al.* (2019),
   arXiv:1903.04069, establish the triggered search: a ground-based detection lets the
   archived space-based data be searched at known sky position, masses and phase,
   confidently recovering inspirals whose signal-to-noise ratio was originally
   sub-threshold, and multiplying the multiband sample by `4` to `7`. The gain comes from
   the lowered threshold, since the search costs a handful of trials rather than a blind
   search's many. What remains open is how it behaves against the confusion foreground
   rather than against instrument noise, which is
   `../data_analysis/overlapping_lisa_sources.md`.
3. **Joint inference across two instruments separated by years.** The waveform must be
   coherent across the gap, which is [[lisa-waveform-accuracy-gap]] over `1e5` cycles
   rather than over one band, and no model has been demonstrated to that standard. The
   phase must be right across four decades of frequency, not merely within each band.

## Possible routes

- **Archival triggered search**, the cheapest and most likely first detection, worth
  `4` to `7` times the sample [Cutler *et al.*].
- **LISA-triggered pre-merger alerts**, valuable and rare, given the steep `f^(-8/3)`.
- **Joint exponent measurement**, the scientific case argued above.
- **Eccentricity in the millihertz band**, the formation-channel discriminator.

## How you would know you succeeded

A single binary with a phase model coherent from `10` mHz to `100` Hz, and a measured
post-Newtonian exponent for any deviation, rather than a measured coefficient at an
assumed exponent.

## Epistemic status

Multiband sources are named by the LISA astrophysics and fundamental physics white papers
[community-identified-opportunity]. The `4` to `7` archival factor and the
`Mc >~ 25` solar mass threshold are Cutler *et al.*'s [single-group-claim]. Derived here,
not in the sources: the timing table, the `f^(-8/3)` steepness and its factor of `6.3` per
octave, the `464` span in `x`, and the argument that the exponent measurement rather than
the localisation is the principal scientific return; the last is
[agent-generated-hypothesis].

The `30 + 30` solar mass example has a chirp mass of `26.1`, which clears Cutler *et al.*'s
stated multiband threshold of about `25`, so the timing table describes a system of the
kind they discuss.

## Sources

v0.2.0: archival triggered search moved from "What is missing" to resolved; version 0.1.0
said the formalism "is not established", a "not established" that was a derived
judgement, not a sourced one, and is contradicted by Cutler *et al.* (arXiv:1903.04069).
`Epistemic status` records which claims are of that kind.

Amaro-Seoane, P. *et al.* (2023). arXiv:2203.06016. Open access.

Arun, K. G. *et al.* (2022). arXiv:2205.01597. Open access.

Cutler, C., Berti, E., Jani, K., Kovetz, E. D., Randall, L. *et al.* (2019).
*What we can learn from multi-band observations of black hole binaries*.
arXiv:1903.04069. Open access.
