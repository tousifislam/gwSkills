---
id: report-evidence-against-your-own-hypothesis
title: The obligation is to report what would make you wrong, not merely to avoid stating falsehoods
practitioner: feynman
source_author: Richard P. Feynman
source: Cargo Cult Science
source_year: 1974
source_status: copyrighted-readable
type: epistemic_hygiene
version: 0.1.0
observed_in:
  - skills/knowledge/11_multimessenger/what_emits_light_and_what_does_not.md
  - skills/ideas/astrophysics/multiband_binary_evolution.md
  - skills/knowledge/07_detection_and_inference/continuous_waves_and_the_spindown_limit.md
  - skills/pitfalls/waveform_modeling/mismatch_depends_on_mass_and_psd.md
requires: [inverse-problems-and-non-uniqueness, waveform-systematics-at-high-snr]
checks: scripts/check_practice.py
---

## The practice

Feynman's demand in *Cargo Cult Science* is stronger than honesty. Technical honesty is
not lying. **The additional obligation is to actively supply the information that would
let a reader conclude you are wrong**: the alternative explanations you considered, the
conditions under which your result fails, the data that did not fit.

The failure mode he names is not fraud. It is work that reproduces the outward form of
science, the apparatus and the vocabulary and the plots, while omitting the safeguards
that make a result trustworthy. **The omission is usually unconscious**, which is why the
remedy has to be a habit rather than an intention.

## Where this repository followed it, or did not

**It did not, once, and the file now leads with the correction.**
`skills/knowledge/11_multimessenger/what_emits_light_and_what_does_not.md` v0.1.0
concluded that a non-spinning black hole can never tidally disrupt a neutron star at any
mass ratio. That followed from setting the tidal-radius coefficient to `C_t = 1`, and the
file asserted in its own Assumptions section that a calibrated coefficient would shift the
answer by tens of percent without changing the sign. **Both halves were false.** With the
fluid value `C_t = 2.42` the threshold is `q_max(0) = 3.58` rather than `0.95`, a factor of
`3.77`, and the conclusion reverses.

The error was caught by ingesting a review that states the qualitative answer. **The file
was not quietly edited.** It is at v0.2.0 and opens with the correction, because a reader
who took the v0.1.0 claim needs to know it was wrong, not to find a different claim there.

**Three more, recorded the same way.**
`skills/ideas/astrophysics/multiband_binary_evolution.md` asserted that the archival
triggered search "is not established"; it is established, and the file now leads with that
and the factor of `4` to `7` it quantifies.
`skills/knowledge/07_detection_and_inference/continuous_waves_and_the_spindown_limit.md`
claimed a pulsar three times faster beats one ten times closer, which is `9` against `10`
and false; the check caught it and the prose was corrected rather than the test loosened.
`skills/pitfalls/waveform_modeling/mismatch_depends_on_mass_and_psd.md` was drafted with
a headline factor of `30` from a scratch calculation and committed at `18.6`, because the
committed check disagreed and the check is the source of truth.

**And the sources are treated the same way.** `skills/REFERENCES.md` records **twelve
discrepancies found in published text**, including a quadrupole formula printed without
its trace removal in the journal version and two arXiv versions of a paper this repository
is anchored on. Recording an error in a source you depend on is the same obligation
pointed outward.

## What ignoring it costs

**A version number that means nothing.** The alternative to leading with a correction is
editing the file so it is now right, which leaves no trace that it was ever wrong. Anyone
who cited the earlier version then has no way to learn they should not have.

**And a check suite that ratifies rather than tests.** The `18.6` episode is the cheap
version of this: when prose and check disagree, the tempting move is to loosen the
assertion. `skills/pitfalls/SCHEMA.md` exists because a check written to pass is a check
that establishes nothing.

## Boundary

*Cargo Cult Science* is an address about scientific integrity, not a methodology. **It
does not say how to find the alternative explanations**, only that you are obliged to look
and to report what you find. `platt/strong-inference.md` is the closest thing in this tree
to a procedure for the first half, and it is a different source making a different claim.

Feynman's examples are experimental, drawn from psychology and from oil-drop measurements.
**Nothing in the essay addresses a computational result**, where the analogue of an
unreported experimental condition is an unreported numerical setting, and this repository's
extension of the argument to that case is its own.

## Source

Feynman, R. P. (1974). *Cargo Cult Science*. Caltech commencement address, published in
*Engineering and Science* **37**(7). Readable at the Caltech archive,
`calteches.library.caltech.edu`. **In copyright; cited, not transcribed.**
