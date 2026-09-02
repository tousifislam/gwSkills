---
id: mathematical-beauty-as-a-guide
title: Beauty is a real heuristic for choosing an equation, and this repository has a measured case where it misled
practitioner: dirac
source_author: P. A. M. Dirac
source: The Relation between Mathematics and Physics (James Scott Prize Lecture)
source_year: 1939
source_status: copyrighted-readable
type: theory_construction
version: 0.1.0
observed_in:
  - skills/knowledge/03_waveform_modelling/backwards_one_body.md
  - skills/knowledge/04_black_holes/vanishing_tidal_love_numbers.md
  - skills/knowledge/03_waveform_modelling/resummation_and_the_logarithm_trap.md
  - skills/pitfalls/surrogate_modeling/surrogate_more_accurate_than_training_data.md
requires: [backwards-one-body, vanishing-tidal-love-numbers, resummation-and-the-logarithm-trap]
checks: scripts/check_practice.py
---

## The practice

Dirac's 1939 lecture argues that the mathematics nature uses is the mathematics
mathematicians find interesting, and that when choosing between formulations a physicist
should prefer the one with greater mathematical beauty. In later statements he pushed it
further: a disagreement with experiment might be an artefact to be resolved, where an ugly
theory is a defect that will not be.

**It is the strongest claim in this tree and the most dangerous**, which is why this entry
carries a case where it worked and a measured case where it did not.

## Where this repository followed it, or did not

**It worked, and the sign that it worked is an absence of fitting.**
`skills/knowledge/03_waveform_modelling/backwards_one_body.md`: taking the quasinormal
modes and the amplitude peak as one null congruence at different times, and following it
backwards, gives `A = A_p sech[gamma(t - t_p)]`. **No parameter is fitted to numerical
relativity**, against `442` simulations for `SEOBNRv5HM` and `1528` for `NRSur7dq4`. The
construction was chosen because it was clean, and it turned out to be predictive.

**And an exactly zero result, which is the aesthetic ideal made literal.**
`skills/knowledge/04_black_holes/vanishing_tidal_love_numbers.md`: the static tidal Love
numbers of a black hole vanish **identically**, not approximately.
`skills/ideas/fundamental_physics/exotic_compact_objects.md` derives why that exactness is
worth so much: a non-zero measurement would be a detection rather than a bound, and it does
not require naming the alternative in advance.

**It misled, and the cost is measured.**
`skills/knowledge/03_waveform_modelling/resummation_and_the_logarithm_trap.md`: effective
one body potentials are polynomials in `u = 1/r` whose coefficients are linear in `log u`.
The standard, natural-looking procedure treats `log u` as a constant, builds the Padé
approximant, then substitutes back. **The result is rational in `log u`**, so re-expanding
produces `log^2`, `log^3` and an infinite tail that was never intended. Both procedures
reproduce the input series exactly through the order they were built from and differ at the
**first order beyond it**, which is the only regime a resummation exists to supply.

Fixing it moved `TEOBResumS-Dali`'s median unfaithfulness from `1.06e-3` to `3.09e-4`,
**a factor of `3.4`, with no new physics and no new calibration.** The elegant manipulation
was the error, and it survived because it looked right.

**More generally, this repository treats aesthetic satisfaction as a warning.**
`skills/pitfalls/surrogate_modeling/surrogate_more_accurate_than_training_data.md`: a model
that reproduces its training set far below the training set's own error is **fitting the
simulation error**, and the pleasing number is the symptom.

## What ignoring it costs, and what following it costs

**Ignoring it**: a formulation chosen for convenience carries assumptions nobody stated.
The Padé case is that in reverse, since the convenient step was the one that introduced
structure.

**Following it uncritically**: Dirac's own later career is the standard cautionary example,
and this repository's version is cheaper and more precise. `sech` and `1.06e-3 -> 3.09e-4`
came from the same instinct applied to two different problems. **The instinct does not
carry a signal about which case you are in**, which is the whole difficulty, and no check
in this repository can supply one.

## Boundary

**The lecture is about fundamental law**, and most work here is modelling, where a
calibrated fit is the right answer and beauty is not a criterion.
`skills/knowledge/03_waveform_modelling/phenomenological_construction.md` records that
Phenom solves no equation of motion and works; judging it by Dirac's standard would be a
category error.

**And the strong form is not testable.** "Prefer the beautiful equation" gives no procedure
for adjudicating between two people who find different things beautiful, and the version
that discounts experimental disagreement removes the arbiter that
`skills/scientific_practice/einstein/theoretical_concepts_are_constructed.md` insists on.
**Those two entries in this tree disagree**, and the disagreement is real rather than a
matter of emphasis.

## Source

Dirac, P. A. M. (1939). *The Relation between Mathematics and Physics*. James Scott Prize
Lecture, delivered 6 February 1939. *Proceedings of the Royal Society of Edinburgh*
**59**, 122. **In copyright; cited, not transcribed.**
