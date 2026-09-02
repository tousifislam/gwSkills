---
id: a-claim-that-cannot-fail-says-nothing
title: The test of a claim is what would refute it, and this repository has claims that cannot fail by construction
practitioner: popper
source_author: Karl Popper
source: Ein Kriterium des empirischen Charakters theoretischer Systeme (Erkenntnis)
source_year: 1932
source_status: copyrighted-readable
type: epistemic_hygiene
version: 0.1.0
observed_in:
  - CONTRIBUTING.md
  - skills/pitfalls/SCHEMA.md
  - skills/knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md
  - skills/negative_results/REGISTRY.md
  - skills/ideas/cosmology/primordial_black_holes.md
requires: [inverse-problems-and-non-uniqueness, primordial-black-holes]
checks: scripts/check_practice.py
---

## The practice

Popper's criterion appears first as a two-page note in *Erkenntnis* in 1932, two years
before the book: a theoretical system counts as empirical only if it divides the possible
observations into those it permits and those it forbids. **The content of a theory is what
it rules out.** A system compatible with every conceivable observation says nothing about
the world, however true it may be and however satisfying to hold.

The asymmetry underneath it is the one
`skills/scientific_practice/polya/verification_is_not_proof.md` states in logical form:
confirmations accumulate without settling anything, while a single genuine refutation
settles it.

## Where this repository followed it, or did not

**The rule for writing tests here is Popper's criterion applied to a check.**
`CONTRIBUTING.md` says to write checks that would catch the error the skill warns about,
and that the strongest ones assert a **difference** rather than an agreement. A check that
passes whenever the code runs forbids no outcome and therefore tests nothing.
`skills/pitfalls/SCHEMA.md` makes the same demand of a warning: a pitfall must be
**sprung**, with the check constructing the case where the tempting inference gives the
wrong answer.

**The clearest violation in the field is a fit that forbids nothing.**
`skills/knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md`
establishes that adding a mode to a nested linear ringdown fit **cannot raise the
residual**. The improvement is guaranteed before any data exist, so it divides no possible
observation from any other. **It is unfalsifiable by construction**, and the file's job is
to say so and supply a comparison that is not.

**The negative-result registry is Popper's asymmetry turned into a data field.**
`skills/negative_results/REGISTRY.md` separates `exact` from `observational` strength and
its check asserts the difference numerically: an exact null is a theorem and does not move
when the data improve, while an observational null is a bound that falls as `T^(-1/2)` and
that **one detection overturns**. Recording which kind an entry is prevents the standard
error of treating a bounded absence as a proven one.

**And the sharpest instance of a forbidden observation is a mass.**
`skills/ideas/cosmology/primordial_black_holes.md` derives that stellar evolution produces
no black hole below about one solar mass, so **a single confirmed subsolar compact object
ends the argument**. The file classifies three proposed signatures by whether any one
observation could settle the question, and concludes that the field's effort is roughly
inverted with respect to that ordering. That is a Popperian audit of a research programme.

## What ignoring it costs

**A green build that establishes nothing.** A suite of checks that assert agreements rather
than differences will pass on a correct implementation and on several wrong ones, and the
cost is paid later by whoever trusts it. `CONTRIBUTING.md` records the sharpest instance in
this repository's sources: the published and corrected forms of a quadrupole formula
**agree exactly on the orbital axis**, which is why the error survived refereeing, and a
check evaluated only there would have confirmed the wrong equation.

**And research effort spent where no outcome could change anything.**
`skills/ideas/cosmology/primordial_black_holes.md` derives that a thousand ordinary
detections with low spins do not exclude the astrophysical alternative, because both models
fit them, while one subsolar detection would settle it. **Accumulating observations that
forbid nothing is the expensive form of this error.**

## Where this repository does not follow him

**Most of what is written here is not an empirical conjecture at all.** A derivation that
`f_ISCO` is `4397` Hz per solar mass, or that a `(1+q)^3/q` cost scaling gives `1288` at
mass ratio one hundred, forbids no observation; it is a consequence of definitions, and its
checks test arithmetic rather than the world. **Popper's criterion does not apply to it**,
and stretching it to cover derivation would empty the criterion of meaning.

**`skills/ideas/` is explicitly not falsifiable in his sense.** Its `statement_strength`
field records who regards a problem as open, which is a fact about a community rather than
about nature. The tree says so in its own schema rather than dressing the judgement up as a
prediction.

## Boundary

**The 1932 note states a criterion of demarcation and does not defend it**, and the
criterion has been argued over ever since. Duhem's point, that a prediction is tested only
together with its auxiliary assumptions, applies to everything in this repository: when a
check fails, the model, the check and the tooling are all candidates, and
`skills/scientific_practice/feynman/report_evidence_against_your_own_hypothesis.md` records
a case where the prose was wrong and the check was right and one where the reverse held.

**And `skills/scientific_practice/kuhn/discovery_is_a_process_not_an_event.md` is the
standing objection**, in this tree deliberately. Kuhn's account of how anomalies are
actually treated, tolerated for long periods rather than taken as refutations, describes
this repository's history better than Popper's does.

## Source

Popper, K. (1932). *Ein Kriterium des empirischen Charakters theoretischer Systeme*.
*Erkenntnis* **3**, 426. DOI 10.1007/bf01886434. **In copyright; cited, not transcribed.**

**Anchored on the journal note rather than on *The Logic of Scientific Discovery***, which
is a commercial book and is refused by this tree's check. The note is the earlier and more
citable statement of the same criterion.

**Source erratum.** The Crossref record renders the title with long-s OCR artefacts, as
*"Ein Kriterium des empirifchen Charakters theoretifcher Syfteme"*. The correct reading is
*empirischen* and *theoretischer Systeme*. Recorded here because a metadata error
propagates into every citation that copies it.
