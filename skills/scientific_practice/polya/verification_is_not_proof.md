---
id: verification-is-not-proof
title: A passing check makes a claim more credible and never proves it, and the asymmetry is the whole design of this repository's tests
practitioner: polya
source_author: George Pólya
source: On Plausible Reasoning (Proceedings of the International Congress of Mathematicians)
source_year: 1950
source_status: open-access
type: inference_strategy
version: 0.1.0
observed_in:
  - CONTRIBUTING.md
  - skills/knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md
  - skills/pitfalls/ringdown/good_qnm_fit_not_qnm_detection.md
  - skills/knowledge/03_waveform_modelling/backwards_one_body.md
requires: [inverse-problems-and-non-uniqueness, good-qnm-fit-not-qnm-detection]
checks: scripts/check_practice.py
---

## The practice

Pólya's 1950 address makes two claims that this repository runs on.

**Mathematics has two faces.** Presented in finished form it is purely demonstrative;
mathematics in the making is a sort of experimental science, in which observation, analogy
and conjecture do essential work. A theorem must be guessed before it is proved, and the
idea of a demonstration must be guessed before the details are carried through.

**And the inference is asymmetric.** If `A` implies `B` and `B` turns out false, then `A`
is false, which is demonstrative and settles the matter. If `B` turns out **true**, there
is no demonstrative conclusion at all: `A` merely becomes **more credible**. Verification
accumulates plausibility and never converts into proof, however far it is carried.

## Where this repository followed it, or did not

**The asymmetry is written into this repository's rule for writing tests.**
`CONTRIBUTING.md` says that the strongest checks assert a **difference** rather than an
agreement, and gives three examples: that a sky average differs from the naive `1/5`, that
the published and corrected forms of a quadrupole formula differ off axis while **agreeing
on axis**, which is precisely why the error survived refereeing, and that a plausible
misreconstruction of a projector fails for every propagation direction.

**Those are all `B false` tests.** A check that passes when the claim is right is worth
little, because many wrong claims also pass it; a check that would fail if the claim were
wrong is the demonstrative half of Pólya's pair. The rule was written for practical
reasons and it is his distinction.

**And this repository's `[verified]` marker means the weaker thing, deliberately.** There
are `730` of them, each attached to a claim that a check reproduces. **None of them proves
anything.** Each is a `B true` that raises credibility, and the files say so by marking the
claim rather than asserting it.

**Two files are about exactly the failure of forgetting this.**
`skills/knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md`
establishes that a low residual identifies a model that fits and not the mechanism that
produced the data: adding a mode to a nested linear fit **cannot raise the residual**, so
the improvement is a `B true` that was guaranteed before any data were seen.
`skills/pitfalls/ringdown/good_qnm_fit_not_qnm_detection.md` states it as a syllogism and
springs it.

**And guessing before proving is visible in the results, not only in the process.**
`skills/knowledge/03_waveform_modelling/backwards_one_body.md`: the observation that the
quasinormal modes and the amplitude peak are one null congruence at different times is a
guess in Pólya's sense, and the `sech` that follows is the detail carried through
afterwards.

## The cross-links this source makes

**Pólya's first claim is Medawar's, thirteen years earlier and about mathematics.** A
finished paper is demonstrative and the work that produced it was not.
`skills/scientific_practice/medawar/the_paper_misrepresents_the_reasoning.md` makes the
same charge about the experimental paper in 1963.

**His second claim is Platt's, fourteen years earlier and in logical form.**
`skills/scientific_practice/platt/strong_inference.md` argues for designing the experiment
that **excludes**; Pólya's `modus tollens` is why exclusion is the decisive move and
confirmation is not. **Platt supplies the strategy and Pólya the reason it works.**

## What ignoring it costs

**Confidence that grows with the number of confirmations.** Every check in this repository
could pass and the underlying claim still be wrong, which is why the corrections recorded
in `skills/scientific_practice/feynman/report_evidence_against_your_own_hypothesis.md`
happened after checks were already passing. **A green build is a strong `B true` and
nothing more.**

## Boundary

**Pólya is writing about mathematics**, where a demonstrative alternative exists and
plausible reasoning is the scaffolding around it. In physics there is usually no proof to
converge on, so the asymmetry is permanent rather than provisional, and this repository's
extension of his framing to a computational check is its own.

**He also does not quantify plausibility.** The address describes patterns of inference and
declines to assign numbers to them, so it does not tell you how much a passing check is
worth. That question, in the form of how much a null result constrains, is
`skills/negative_results/REGISTRY.md`'s and not his.

## Source

Pólya, G. (1950). *On Plausible Reasoning*. *Proceedings of the International Congress of
Mathematicians, Cambridge, Massachusetts, 1950*, Vol. 1, 739. Freely available from the
International Mathematical Union at `mathunion.org`. **Open access.**

**This entry replaces an intended anchor on *How to Solve It*** (Princeton University
Press), which is a commercial book and is refused by this tree's check. The congress
address is the better source for this repository regardless: the heuristics in the book are
about finding a solution, and this is about what a verification is worth once you have one.
