# scientific_practice

**Source-grounded views on how science should be done**, from scientists who wrote about
their own practice.

Five entries, four practitioners. Every one names a place in **this** repository where the
practice was followed or violated, and the check refuses an entry that cannot.

## Why this is not `personas/`

**A historical scientist cannot consent to an AI persona.** Feynman cannot approve a
profile that speaks as him. So nothing here impersonates: every file cites a **work**,
records its author as a `source_author` rather than as a voice, and is written in this
repository's own prose.

A `personas/` tree, if it is ever built, is for **living** scientists who have explicitly
approved their own profile. Keeping the two apart is the point, because merging them would
launder the absence of consent.

## The rule that gives this tree teeth

Every other tree here earns its place by deriving something checkable. Philosophy cannot
carry a derived number, so:

> **Every entry must name a place in this repository where the practice was followed or
> violated, and that place must exist.**

`observed_in` is validated. **An entry that cannot point at a concrete episode is a book
note, and the check rejects it.**

## The four

| Practitioner | Source | Asks |
|---|---|---|
| [`feynman/`](feynman) | *Cargo Cult Science*, 1974 | How do I avoid fooling myself? |
| [`poincare/`](poincare) | *Science and Hypothesis*, 1902 | Which of these is a convention? |
| [`einstein/`](einstein) | *On the Method of Theoretical Physics*, 1933 | Where do concepts come from? |
| [`platt/`](platt) | *Strong Inference*, 1964 | Which experiment excludes something? |

They were chosen as the four with the strongest anchors in this work and the cleanest
source status. The tree is designed to grow: Medawar on how discovery actually proceeds,
Chandrasekhar on beauty as motivation, Wigner on why mathematics fits, and Pólya on problem
solving are the natural next four.

## The copyright rule, inherited and enforced

`README.md` states that knowledge is built from **open sources only** and that commercial
textbooks are private cross-checking references. That rule removed a standard textbook from
this repository entirely, and it applies here unchanged: **`source_status:
commercial-excluded` fails the build.**

That is not a formality. Two obvious candidates for this tree, Chandrasekhar's *Truth and
Beauty* and Pólya's *How to Solve It*, are commercial books and cannot anchor a file as
they stand. **Both are reachable by re-anchoring on an open source by the same author**, a
Nobel lecture or a journal essay, exactly as a polarization convention was re-anchored from
a textbook onto `ABCF`. Until that is done they are absent, and this paragraph is why.

## What this tree is not

**Not inspiration.** Every entry states what ignoring the practice costs, in this
repository's own terms, and names a boundary where the source's claim stops.

**Not a ranking of the practitioners.** They disagree. Einstein's constructed concepts and
Poincaré's conventions are compatible; Platt's enumeration of hypotheses and Feynman's
demand to report against your own are not the same instruction, and this repository
follows one of them more closely than the other and says so.
