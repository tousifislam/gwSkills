---
id: the-paper-misrepresents-the-reasoning
title: The finished result is not the reasoning that produced it, and publishing only the first hides the second
practitioner: medawar
source_author: Peter B. Medawar
source: Is the Scientific Paper a Fraud?
source_year: 1963
source_status: copyrighted-readable
type: practice_of_discovery
version: 0.1.0
observed_in:
  - skills/REFERENCES.md
  - skills/ideas/references/sources.md
  - skills/ideas/astrophysics/multiband_binary_evolution.md
  - skills/negative_results/REGISTRY.md
  - skills/knowledge/03_waveform_modelling/backwards_one_body.md
requires: [report-evidence-against-your-own-hypothesis, the-first-principle-is-not-to-fool-yourself]
checks: scripts/check_practice.py
---

## The practice

Medawar's charge is precise and is often misread. **He is not saying papers contain false
results.** He is saying the conventional structure, introduction then methods then results
then discussion, presents an **inductive** narrative in which observations were gathered
and a conclusion emerged, and that this is not how the work happened. The hypothesis
usually came first, the dead ends are absent, and the order of presentation is the reverse
of the order of thought.

The consequence he cares about is pedagogical: a reader learns what was concluded and not
how to reach a conclusion, so the paper is a poor model of the activity it reports.

## Where this repository followed it, or did not

**It is split, and the split is worth being precise about.**

**The reference and registry files carry the path.** `skills/REFERENCES.md` has a section
headed *Two sources that were rejected and are now used*, recording that two documents were
logged as assessed-and-not-used and later ingested, with the original judgement and its
reversal both visible rather than one overwritten by the other.
`skills/ideas/references/sources.md` goes further with a section headed **A ruling that was
wrong**, which states the reasoning that produced the wrong call: "this source duplicates
one we have" is a judgement about two documents, while "this topic is covered" is a fact
about this repository, and the two were conflated.

**Some files lead with their own correction.**
`skills/ideas/astrophysics/multiband_binary_evolution.md` opens with a section saying v0.1.0
was wrong and why, rather than presenting the corrected claim as though it had always been
there.

**`skills/negative_results/REGISTRY.md` records what is absent**, which is the part of the
process a paper never shows: the entries with no home are a to-do list with provenance, and
two of them were closed because the registry made them visible.

**And the knowledge files do exactly what Medawar complains about.**
`skills/knowledge/03_waveform_modelling/backwards_one_body.md` presents a clean derivation:
follow the congruence backwards, obtain `sech`, no parameter fitted. **A reader cannot tell
what was tried first, what failed, or how long it took.** That is the inductive
presentation he objects to, and it is deliberate here: a file that recorded every attempt
would be unusable as a reference.

**So this repository resolves the tension by location rather than by choosing a side.**
Results are clean; the path lives in version numbers, correction sections, reference files
and commit messages. Whether that satisfies Medawar is arguable. **It at least keeps both
in the same object**, which a paper does not.

## What ignoring it costs

**The dead ends get walked again.** A reader who cannot see which approaches failed will
try them, and the cost falls on whoever comes next rather than on the author who saved the
space.

**And a false model of the work.** If the only visible form of research is the clean
inductive narrative, then the messy actual process reads as incompetence rather than as
normal. That is the cost Medawar cared about most, and it is sharper for an agent than for
a person: **an agent trained only on finished papers has seen the output of reasoning and
not the reasoning.**

## Boundary

**Medawar proposes no replacement.** He diagnoses and does not prescribe, and the obvious
alternative, a narrative of everything attempted, is unreadable at scale. This repository's
split, clean files plus a recorded path elsewhere, is its own answer and not his.

**His target is the experimental biology paper of his era.** A theoretical derivation has a
weaker claim to hiding its process, since the finished argument genuinely is the content
and the order of discovery may be irrelevant to whether it holds.

**And the charge is about form, not honesty.** Reading it as an accusation of misconduct
inverts it; the papers he is describing are truthful and, on his account, misleading anyway.

## Source

Medawar, P. B. (1963). *Is the Scientific Paper a Fraud?* Broadcast talk, BBC Third
Programme; published in *The Listener* **70**, 377. Reprinted in later collections.
**In copyright; cited, not transcribed.**
