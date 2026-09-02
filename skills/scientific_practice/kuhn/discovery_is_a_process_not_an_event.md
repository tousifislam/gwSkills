---
id: discovery-is-a-process-not-an-event
title: Asking when something was discovered usually has no answer, because anomaly comes first and recognition comes late
practitioner: kuhn
source_author: Thomas S. Kuhn
source: Historical Structure of Scientific Discovery (Science)
source_year: 1962
source_status: copyrighted-readable
type: practice_of_discovery
version: 0.1.0
observed_in:
  - skills/knowledge/10_numerical_relativity/the_2005_breakthrough.md
  - skills/knowledge/11_multimessenger/what_emits_light_and_what_does_not.md
  - skills/ideas/astrophysics/multiband_binary_evolution.md
  - skills/negative_results/REGISTRY.md
requires: [the-2005-breakthrough, the-paper-misrepresents-the-reasoning]
checks: scripts/check_practice.py
---

## The practice

Kuhn's 1962 *Science* paper argues that the question *when was X discovered, and by whom*
is usually unanswerable, and not because the records are poor. Discovery involves both
noticing that something is wrong and working out what it is, and those are separated in
time and often across people. **The anomaly is registered before it is understood**, and
the moment of recognition is a reconstruction imposed afterwards.

The consequence he draws: a discovery is a process with a duration, and treating it as an
event misdescribes it in a way that makes the process invisible.

## Where this repository followed it, or did not

**The cleanest case in this field is ninety years long.**
`skills/knowledge/10_numerical_relativity/the_2005_breakthrough.md` records that Einstein's
equations were written in 1915 and two black holes could not be evolved through a merger
until 2005. **Nothing about the physics was missing.** What was missing was a formulation,
a choice of variables and gauge making the system stably hyperbolic. Asking when the
binary-black-hole merger was "discovered" has no clean answer: the equations, the
formulation and the working code are three different dates, and only the last is a moment.

**The anomaly is written down before it is recognised, and this repository has that on
record.** `skills/knowledge/11_multimessenger/what_emits_light_and_what_does_not.md` v0.1.0
concluded that a non-spinning black hole never disrupts a neutron star, and **stated in its
own Assumptions section** that a calibrated coefficient would shift the answer by tens of
percent without changing the sign. The thing that made the conclusion wrong was sitting in
the file, in writing, before anyone noticed it. **That is the structure Kuhn describes**:
the anomaly was present and unrecognised, and the recognition came later and from
elsewhere.

**And it came from elsewhere, which is his other point.**
`skills/ideas/astrophysics/multiband_binary_evolution.md` was corrected because a paper the
file's author had not read had already settled the question. The commit recording it says
so: an open problem can be closed by work the author did not know about. **Discovery is
distributed, and the version that assigns it to one person at one moment is a
simplification.**

**The registry is an attempt to hold anomalies before they resolve.**
`skills/negative_results/REGISTRY.md` records entries with no home, which are anomalies
noticed and not yet explained. Two were closed shortly after being written down, and
five remain open. **A record of what is not understood is the part of the process that
normally leaves no trace.**

## What ignoring it costs

**A history that cannot be learned from.** If discovery is an event, then the years of
unrecognised anomaly are not part of the story, and the skill of noticing that something is
wrong has no visible examples. **That is the same loss
`skills/scientific_practice/medawar/the_paper_misrepresents_the_reasoning.md` describes from
the other direction**, and the two entries are about the same missing material: he says the
paper hides the reasoning, Kuhn says the citation hides the duration.

**And a misplaced expectation about what a correction means.** If discovery is a moment,
being wrong beforehand looks like failure. If it is a process, the earlier state is a stage
of it, which is why this repository leads with corrections rather than editing them away.

## Boundary

**Kuhn's paper is about discovery of phenomena, not about correcting an error.** Oxygen and
the X-ray are his examples, and stretching his account to cover a mistake in a derivation
is an extension this repository is making rather than a claim he defends.

**And his relationship to
`skills/scientific_practice/popper/a_claim_that_cannot_fail_says_nothing.md` is
adversarial, deliberately kept so in this tree.** Popper says the content of a claim is
what it forbids and a refutation settles the matter. Kuhn's account is that anomalies are
routinely tolerated, sometimes for decades, and that this is normal rather than a failure of
rigour. **This repository's own record fits Kuhn's description and aspires to Popper's
standard**, which is an uncomfortable position and the honest one.

The wider *Structure of Scientific Revolutions* framework, paradigms and incommensurability,
is not used here and is not needed for this entry's claim.

## Source

Kuhn, T. S. (1962). *Historical Structure of Scientific Discovery*. *Science* **136**(3518),
760. DOI 10.1126/science.136.3518.760. **In copyright; cited, not transcribed.**

**Anchored on the journal paper rather than on *The Structure of Scientific Revolutions***,
which is a commercial book and is refused by this tree's check. The paper is narrower and
makes the specific claim this entry needs.
