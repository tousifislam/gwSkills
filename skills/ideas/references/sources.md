# Sources for the ideas tree

Every file in this tree is anchored on a community document: a white paper or a review in
which a working group or collaboration states what remains to be done. **That is a
deliberate restriction.** An ordinary paper argues that its own problem matters; a white
paper is the field saying so collectively, which is the only kind of statement that
supports the `community-consensus` and `community-identified-opportunity` labels of
[`../SCHEMA.md`](../SCHEMA.md).

All are open access.

## Used

| Source | arXiv | Anchors |
|---|---|---|
| LISA Consortium Waveform Working Group, *Waveform Modelling for the Laser Interferometer Space Antenna* | 2311.01300 | all of `waveform_modelling/`, all of `data_analysis/` |
| Amaro-Seoane, P. *et al.*, *Astrophysics with the Laser Interferometer Space Antenna*, Living Rev. Rel. **26**, 2 | 2203.06016 | all of `astrophysics/` |
| Auclair, P. *et al.*, *Cosmology with the Laser Interferometer Space Antenna*, Living Rev. Rel. **26**, 5 | 2204.05434 | all of `cosmology/` |
| Arun, K. G. *et al.*, *New Horizons for Fundamental Physics with LISA* | 2205.01597 | all of `fundamental_physics/` |
| Evans, M. *et al.*, *Cosmic Explorer: A Submission to the NSF MPSAC ngGW Subcommittee* | 2306.13745 | `waveform_systematics_at_high_snr`, `high_snr_parameter_estimation`, `standard_sirens` |
| Cuoco, E. *et al.*, machine learning for gravitational-wave astronomy | 2412.15046 | `rapid_inference` |
| Littenberg, T. B. *et al.*, *Gravitational Wave Survey of Galactic Ultra Compact Binaries* | 1903.05583 | `galactic_ultracompact_binaries` |
| Bellovary, J. *et al.*, *Where are the Intermediate Mass Black Holes?* | 1903.08144 | `intermediate_mass_black_holes` |
| Eracleous, M. *et al.*, *Inspiral and Tidal Disruption of White Dwarfs by Massive Black Holes* | 1902.06612 | `intermediate_mass_black_holes` |
| Cornish, N. J. *et al.*, *The Discovery Potential of Space-Based Gravitational Wave Astronomy* | 1904.01438 | `unmodelled_discovery_space` |
| Baker, J. *et al.*, *Unveiling the Millihertz Gravitational Wave Sky* | 1907.06482 | `unmodelled_discovery_space` |
| Cutler, C. *et al.*, *What we can learn from multi-band observations of black hole binaries* | 1903.04069 | `multiband_binary_evolution` **(a correction)** |
| Natarajan, P. *et al.*, *Disentangling nature from nurture: tracing the origin of seed black holes* | 1904.09326 | `massive_black_hole_seeds` |
| Colpi, M. *et al.*, *The gravitational wave view of massive black holes* | 1903.06867 | `massive_black_hole_seeds` |
| Baker, J. *et al.*, *Multimessenger science opportunities with mHz gravitational waves* | 1903.04417 | `galactic_ultracompact_binaries` |

The first four were already partly ingested into `../knowledge/`: `2311.01300` anchors
`waveform_accuracy_requirements.md` and `lisa_analysis_regime.md` in layer 03, and
`2412.15046` anchors layer 12. **This tree reads the same documents for a different
thing.** Where `knowledge/` took the criterion, `ideas/` takes the distance between the
criterion and what exists.

## What was read and not used

**The abstract-only fetches.** Several of the white papers are long enough that only
their abstracts and section headings could be retrieved in full fidelity. **Where that was
the case, this tree cites the paper for the *existence* of a challenge and derives the
quantity itself.** No number in this tree is quoted from a passage that could not be read
directly; every table is either computed by a check script or taken from a
`../knowledge/` file that carries its own source. That is why the `Epistemic status`
section of each file separates what the source says from what was derived, and it is the
reason that section exists.

## Deliberately excluded

**Ordinary research papers arguing that their own subject is important.** They are the
natural raw material for a research-directions document and they are the wrong material
for this one, because `statement_strength` would have no meaningful value: a paper
proposing a method is not evidence that the community regards the problem as open. Papers
of that kind belong in `../knowledge/` when they establish a result.

**Ordinary research papers arguing that their own subject is important**, as above.

## A ruling that was wrong

The first version of this file recorded NASA's Astro2020 LISA collection as **assessed
and not used**, on the ground that its science content is contained in the four LISA
Consortium documents at greater length, so ingesting both would produce duplicate anchors
for the same claim.

**Reading the collection showed that reasoning was wrong in a specific and instructive
way.** The Consortium documents are longer and do cover more. What the short,
source-focused decadal papers did was expose three gaps in **what had been built from
them**, which is a different thing from a gap in the sources:

| Gap | Why it was missed |
|---|---|
| Galactic binaries as **sources** | They had been ingested only as the confusion foreground, so a whole source class existed in this tree solely as noise |
| Intermediate-mass black holes as a **population** | The mass range appeared only as a waveform-modelling difficulty at `q ~ 100` |
| Searches with **no template** | Every one of the thirty existing files assumed a waveform model |

And one paper did not merely add, it **corrected**. `multiband_binary_evolution.md`
v0.1.0 listed the archival triggered search as missing, asserting that the formalism "is
not established". Cutler *et al.*, arXiv:1903.04069, establishes it and quantifies the
gain at a factor of `4` to `7`. That file now leads with the correction.

**The lesson is about the ruling, not about the papers.** "This source duplicates one we
have" is a judgement about two documents; whether a topic is covered is a fact about this
repository, and the two were conflated. A source can be redundant with another source and
still be the thing that reveals what was never written down.

## Still needed

- **Einstein Telescope's science case**, for the ground-based counterpart to `2306.13745`.
  Its absence is why the ground-based side of this tree is thinner than the LISA side.
- **A pulsar timing community document.** `cosmic_strings.md` and
  `early_universe_backgrounds.md` both make claims about the nanohertz band that are
  anchored on the LISA cosmology white paper rather than on a nanohertz source.
- **A decihertz mission concept document.** **Four** files now independently conclude that
  the decihertz band is where a science case is missing: superradiance reaches boson masses
  only through `1e2` to `1e5` solar mass black holes, a primordial merger at `z = 30`
  arrives at `3.2` Hz, formation-channel eccentricity survives only above the ground-based
  band, and intermediate-mass binaries merge at `0.44` to `4.4` Hz. The last is the most
  direct, and none of them can cite a document making the combined argument, so it is
  marked as derived in all four.

- **The foundational vision documents**, arXiv:1305.5720 and arXiv:1903.04592, were read
  and not ingested. They are mission-case and field-survey documents rather than
  statements of open problems, so nothing in them resolves to a gap with a size. They are
  recorded here because "read and judged unsuitable" and "not read" are different, and
  only the first is a defensible reason for absence.
