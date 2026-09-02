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

**NASA's Astro2020 LISA white paper collection.** Assessed. Its science content is
contained in the four LISA Consortium documents above, at greater length and with the
working groups' attribution, so ingesting both would produce duplicate anchors with
different citations for the same claim.

## Still needed

- **Einstein Telescope's science case**, for the ground-based counterpart to `2306.13745`.
  Its absence is why the ground-based side of this tree is thinner than the LISA side.
- **A pulsar timing community document.** `cosmic_strings.md` and
  `early_universe_backgrounds.md` both make claims about the nanohertz band that are
  anchored on the LISA cosmology white paper rather than on a nanohertz source.
- **A decihertz mission concept document.** Three files independently conclude that the
  decihertz band is where a science case is missing, and none of them can cite a document
  making that argument, so the conclusion is marked as derived in all three.
