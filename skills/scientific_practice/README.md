# scientific_practice

**Source-grounded views on how science should be done**, from scientists who wrote about
their own practice.

Thirteen entries, twelve practitioners. Every one names a place in **this** repository where the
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

## The twelve

| Practitioner | Source | Asks |
|---|---|---|
| [`feynman/`](feynman) | *Cargo Cult Science*, 1974 | How do I avoid fooling myself? |
| [`poincare/`](poincare) | *Science and Hypothesis*, 1902 | Which of these is a convention? |
| [`einstein/`](einstein) | *On the Method of Theoretical Physics*, 1933 | Where do concepts come from? |
| [`platt/`](platt) | *Strong Inference*, 1964 | Which experiment excludes something? |
| [`medawar/`](medawar) | *Is the Scientific Paper a Fraud?*, 1963 | Does the write-up show the reasoning? |
| [`wigner/`](wigner) | *Unreasonable Effectiveness*, 1960 | Why does borrowed mathematics fit? |
| [`anderson/`](anderson) | *More Is Different*, 1972 | Can I derive the level above? |
| [`dirac/`](dirac) | *Mathematics and Physics*, 1939 | Should beauty decide? |
| [`chandrasekhar/`](chandrasekhar) | Nobel Lecture, 1983 | Does simplicity track truth? |
| [`polya/`](polya) | *On Plausible Reasoning*, 1950 | What is a passing check worth? |
| [`popper/`](popper) | *Ein Kriterium*, 1932 | What would refute this? |
| [`kuhn/`](kuhn) | *Historical Structure of Scientific Discovery*, 1962 | When was it discovered? |

## They disagree, and the tree says so

This is not a consensus. **Dirac's strong form discounts experimental disagreement as an
artefact to be resolved later; Einstein's insists experience is the sole arbiter.** Those
are incompatible, both entries say so, and each names the other.

**Wigner's observation licenses pursuing a mapping and does not license believing one**,
which is why his entry points at `pitfalls/` for the cases where an elegant construction
fits anything.

**Platt would rank the open problems and this repository declines to**, deliberately, and
his entry records that divergence rather than smoothing it.

**Medawar's charge lands partly on this repository**, since the knowledge files present
clean derivations with no trace of what was tried first. His entry says which parts of the
work answer him and which do not.

**Pólya made the same charge about mathematics thirteen years earlier**, and supplied the
logic behind Platt's strategy fourteen years before Platt: refutation is demonstrative and
confirmation is not. **Chandrasekhar and Dirac agree that beauty is a guide and this
repository has a measured case of it misleading**, which Dirac's entry carries.

**Popper and Kuhn are the tree's one openly adversarial pair**, and both entries say so.
Popper: the content of a claim is what it forbids, and a refutation settles it. Kuhn:
anomalies are routinely tolerated for long periods, and that is normal rather than a failure
of rigour. **This repository's own record fits Kuhn's description and aspires to Popper's
standard**, which is an uncomfortable position and the honest one.

**Two of the twelve are philosophers rather than practising scientists.** They are here
because the two questions they ask, what would refute this and when was it discovered, have
concrete answers in this work; and they are labelled, because a tree of scientists writing
about their own practice should say when an entry is not that.

## The copyright rule, inherited and enforced

`README.md` states that knowledge is built from **open sources only** and that commercial
textbooks are private cross-checking references. That rule removed a standard textbook from
this repository entirely, and it applies here unchanged: **`source_status:
commercial-excluded` fails the build.**

That is not a formality, and it has been exercised. Chandrasekhar's *Truth and Beauty* and
Pólya's *How to Solve It* were the obvious sources for two entries and are commercial
books. **Both were re-anchored on open primary sources by the same authors**, his 1983
Nobel Lecture and his 1950 address to the International Congress of Mathematicians, and in
both cases **the open source was the better one**: the lecture argues that simplicity
tracks truth *through black holes* rather than in general, and the address is about the
asymmetry between refutation and confirmation, which is what this repository's test
discipline rests on. Availability was verified before either was written.

**The same was done twice more.** *The Logic of Scientific Discovery* and *The Structure of
Scientific Revolutions* are commercial books; Popper is anchored instead on his 1932
*Erkenntnis* note, which states the demarcation criterion two years before the book, and
Kuhn on his 1962 *Science* paper, which is narrower and makes exactly the claim its entry
needs. **Four re-anchorings, four improvements**, which is now enough of a pattern to treat
the commercial-source rule as a feature rather than an obstacle.

## What this tree is not

**Not inspiration.** Every entry states what ignoring the practice costs, in this
repository's own terms, and names a boundary where the source's claim stops.

**Not a ranking of the practitioners.** They disagree. Einstein's constructed concepts and
Poincaré's conventions are compatible; Platt's enumeration of hypotheses and Feynman's
demand to report against your own are not the same instruction, and this repository
follows one of them more closely than the other and says so.
