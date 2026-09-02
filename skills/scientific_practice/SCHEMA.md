# The scientific-practice schema

This tree holds **source-grounded views on how science should be done**, from scientists
who wrote about their own practice.

## Why this is not `personas/`

**A historical scientist cannot consent to an AI persona.** Feynman cannot approve a
profile that speaks as him; Poincaré cannot review a characterisation of his views.

So nothing here impersonates. Every file cites a **work**, records its **author** as a
source rather than as a voice, and is written in this repository's own prose. The
frontmatter says `source_author`, never `persona`.

A `personas/` tree, if it ever exists, is for living scientists who have explicitly
approved their own profile. That is a different thing with a different requirement, and
mixing the two would launder the absence of consent.

## Frontmatter

```yaml
---
id: report-evidence-against-your-own-hypothesis
title: <the practice, stated as an instruction or a claim>
practitioner: feynman                    # the subdirectory
source_author: Richard P. Feynman
source: Cargo Cult Science
source_year: 1974
source_status: copyrighted-readable      # see vocabulary
type: epistemic_hygiene                  # see vocabulary
version: 0.1.0
observed_in: [<paths in THIS repository where the practice was followed or violated>]
requires: [<knowledge, idea or pitfall ids>]
checks: scripts/check_practice.py
---
```

## The rule this tree adds

Every other tree here earns its place by deriving something: `knowledge/` derives rather
than transcribes, `ideas/` derives the size of a gap, `pitfalls/` springs the trap.
Philosophy cannot carry a derived number, so without a rule this tree would be the first
one without teeth. The rule is:

> **Every entry must name a place in this repository where the practice was followed or
> violated, and that place must exist.**

`observed_in` is validated: every path must resolve. **An entry that cannot point at a
concrete episode in this work is a book note, and the check rejects it.** That is what
makes this a record of practice rather than a reading list.

## Vocabularies

`type` says which axis the entry sits on.

| value | asks |
|---|---|
| `epistemic_hygiene` | How do I avoid fooling myself? |
| `theory_construction` | Where do physical concepts come from? |
| `conventions` | Which of these structures is a choice rather than a fact? |
| `inference_strategy` | How do I eliminate hypotheses efficiently? |
| `practice_of_discovery` | How does research actually proceed? |

`source_status` records what may be done with the source, and it is enforced.

| value | meaning |
|---|---|
| `public-domain` | Freely usable. |
| `open-access` | Published open, citable and quotable. |
| `copyrighted-readable` | Readable at a stable public URL, still in copyright. **Cite, never transcribe.** |
| `commercial-excluded` | A commercial book. **Refused by the check.** |

## The copyright rule, inherited

`README.md` states it: knowledge is built from **open sources only**, and commercial
textbooks are **private cross-checking references only**. That rule removed a standard
textbook from this repository entirely.

**It applies here unchanged, and the check enforces it**: `source_status:
commercial-excluded` fails the build. Where a practice is worth recording but its best
statement is a commercial book, re-anchor on an open source by the same author, as was
done when a polarization convention was re-anchored from a textbook onto `ABCF`.

**What is usable from a source in copyright**: the idea, never the expression.
`CONTRIBUTING.md` already draws that line for equations, and a heuristic is an
equation-like fact: *work backwards* is not anyone's property, and a paragraph explaining
it is.

## Required sections

| Section | Contains |
|---|---|
| **The practice** | What it asks, in this repository's own prose. Never a quotation of more than a phrase. |
| **Where this repository followed it, or did not** | **The load-bearing section.** Concrete episodes, with paths. |
| **What ignoring it costs** | Stated as a consequence, not a virtue. |
| **Boundary** | What the source does not claim, and where the practice does not apply. |
| **Source** | The work, the year, the status, and where to read it. |
