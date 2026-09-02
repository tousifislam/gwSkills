---
id: theoretical-concepts-are-constructed
title: Fundamental concepts are free inventions constrained by experience, not distillations of it
practitioner: einstein
source_author: Albert Einstein
source: On the Method of Theoretical Physics (Herbert Spencer Lecture, Oxford)
source_year: 1933
source_status: copyrighted-readable
type: theory_construction
version: 0.1.0
observed_in:
  - skills/knowledge/03_waveform_modelling/backwards_one_body.md
  - skills/knowledge/03_waveform_modelling/effective_one_body_foundations.md
  - skills/knowledge/03_waveform_modelling/phenomenological_construction.md
  - skills/ideas/waveform_modelling/lisa_waveform_accuracy_gap.md
requires: [backwards-one-body, phenomenological-construction, effective-one-body-foundations]
checks: scripts/check_practice.py
---

## The practice

Einstein's claim in the 1933 Herbert Spencer lecture is about where fundamental concepts
come from. They are **not obtained from experience by induction**. They are free creations
of the theorist, invented rather than extracted, and experience enters afterwards as the
sole arbiter of whether the construction survives.

The two halves matter equally and are usually quoted separately. **Invention without the
arbiter is not physics.** **Induction without invention does not reach a fundamental
theory**, because no accumulation of measurements produces a concept that was not already
in the vocabulary used to record them.

## Where this repository followed it, or did not

**The clearest instance in the field is a waveform model with no fitted parameters.**
`skills/knowledge/03_waveform_modelling/backwards_one_body.md`: quasinormal modes are the
light ring, and the amplitude peak is the perturber crossing it. The construction takes
those as one null congruence seen at different times, follows it backwards to where it
converges, and obtains `A = A_p sech[gamma(t - t_p)]` with `gamma` and the asymptotic
frequency fixed by the remnant and everything else by continuity.

**No parameter is fitted to numerical relativity**, against `442` simulations for
`SEOBNRv5HM` and `1528` for `NRSur7dq4`. That is a constructed principle in Einstein's
sense: the congruence is an invention, and the check against simulations is the arbiter
applied afterwards.

**The contrast within one layer is the useful part.**
`skills/knowledge/03_waveform_modelling/phenomenological_construction.md` records that
Phenom solves no equation of motion, so its calibration is not one ingredient among
several: it is the model. **Both approaches work.** Einstein's claim is not that
construction is superior, and this repository does not treat it as such; the file that
compares approaches, `modelling_approach_domains.md`, ranks them by domain of validity
rather than by pedigree.

**Where the arbiter is missing, the repository says so.**
`skills/ideas/waveform_modelling/lisa_waveform_accuracy_gap.md` derives that closing LISA's
accuracy requirement needs a factor of `1000` in mismatch, and that **the gap factorises
exactly into `(1000/25)^2 x 10`, signal-to-noise ratio squared times the number of stacked
sources, with no factor of it being physics**. That is a case where experience has stopped
constraining the construction in the way it used to: the models did not get worse, the
error bar got smaller.

## What ignoring it costs

**Waiting for a theory to emerge from data that cannot contain it.** The inductive picture
suggests that enough measurements will suggest the concept. `backwards_one_body.md` is the
counterexample: no amount of fitting `1528` simulations produces the observation that the
ringdown and the merger peak are one congruence, because that is a statement about the
description rather than about the data.

**And, in the other direction, invention that never meets the arbiter.**
`skills/ideas/fundamental_physics/modified_gravity_waveforms.md` records the field's
version: bounds exist on coefficients of theories that have no merger waveform, so the
constructions are not yet being tested where they would be most visible.

## Boundary

**The lecture is about fundamental theory, not about modelling.** Einstein's target is the
origin of a theory's basic concepts, and most work in this repository is not that: a
calibrated waveform model is engineering in the best sense, and applying his criterion to
it would be a category error.

**He also does not say how to choose among constructions.** Simplicity is invoked and not
made precise, which is the gap `chandrasekhar/` would address if this tree expands to it.

The 1933 text is a lecture rather than a paper, and its arguments are asserted rather than
argued in the way a paper's would be.

## Source

Einstein, A. (1933). *On the Method of Theoretical Physics*. Herbert Spencer Lecture,
Oxford, 10 June 1933. Published by Oxford University Press and in *Philosophy of Science*
**1**(2), 163. A contemporary account appeared in *Nature* **131**, 867. **Status: in
copyright in some jurisdictions and public domain in others as of 2026; cited, not
transcribed.**
