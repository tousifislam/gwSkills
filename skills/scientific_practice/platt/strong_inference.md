---
id: strong-inference
title: Design the experiment that excludes a hypothesis, not the one that supports yours
practitioner: platt
source_author: John R. Platt
source: Strong Inference
source_year: 1964
source_status: copyrighted-readable
type: inference_strategy
version: 0.1.0
observed_in:
  - skills/ideas/waveform_modelling/eccentric_precessing_binaries.md
  - skills/ideas/astrophysics/massive_black_hole_seeds.md
  - skills/ideas/cosmology/primordial_black_holes.md
  - skills/ideas/waveform_modelling/lisa_waveform_accuracy_gap.md
requires: [eccentric-precessing-binaries, primordial-black-holes, massive-black-hole-seeds]
checks: scripts/check_practice.py
---

## The practice

Platt's 1964 *Science* article argues that fields which advance quickly share a method,
and fields which do not are usually not using it. The method is a loop:

1. Enumerate **alternative** hypotheses, plural.
2. Devise an experiment whose possible outcomes **exclude** one or more of them.
3. Run it cleanly.
4. Repeat on what survives.

The emphasis is on step 2 and on the word *exclude*. **An experiment that can only support
your hypothesis carries little information**, because a supportive result is consistent
with many alternatives you did not enumerate. Progress comes from removing branches.

## Where this repository followed it, or did not

**The cleanest instance is an argument for doing a small experiment instead of a large
one.** `skills/ideas/waveform_modelling/eccentric_precessing_binaries.md` asks whether
eccentricity and precession factorise in a waveform model. The file derives that if they do
not, a joint surrogate needs `2.85^9 = 12405` simulations, `8.1` times the largest
catalogue ever built; if they do, the problem is two separate lower-dimensional ones.

**So the file argues for testing factorisation first, on a handful of simulations rather
than a catalogue.** That is Platt exactly: one cheap experiment whose outcome eliminates
one of two hypotheses that differ by two orders of magnitude in cost, run before committing
to either.

**A second instance separates decisive evidence from accumulating evidence.**
`skills/ideas/cosmology/primordial_black_holes.md` classifies three proposed signatures by
whether any single observation could settle the question. A subsolar-mass compact object
has no stellar formation channel, so **one detection ends the argument**; a merger at
redshift beyond star formation is nearly as decisive; a low-spin population is a statistical
statement competing with statistical alternatives. The file's conclusion is that **the
field's effort is roughly inverted with respect to that ordering**, which is a Platt
critique in his own terms.

**And one where the excluding measurement is identified and is not the popular one.**
`skills/ideas/astrophysics/massive_black_hole_seeds.md` derives that a light seed reaching
`1e9` solar masses by redshift seven needs a `95 %` duty cycle since the Big Bang, then
argues that the merger **rate** cannot discriminate because it is a product of a formation
model and an unmeasured delay distribution, so a rate measurement constrains neither
factor. The **mass function** and the occupation fraction can exclude; the rate cannot.

## What ignoring it costs

**Effort spent on measurements that cannot decide.** The seeds case gives the arithmetic: a
rate is one equation in two unknowns, and its solution is a curve. Two formation models
differing by two orders of magnitude fit the same measured rate equally well, which is
checked in `skills/ideas/astrophysics/scripts/check_environments_mbh.py`.

**And the slower failure: a hypothesis that survives because no one designed the experiment
that would kill it.** `skills/ideas/fundamental_physics/strong_field_consistency_tests.md`
derives that the standard consistency test is **blind** when the two halves' model errors
are correlated and **anti-conservative** when they are not, and that nobody has measured
which regime the models are in. The excluding measurement exists, is cheap, and has not
been made.

## What this repository does not do

**It does not rank the open problems**, and `skills/ideas/README.md` says so explicitly:
judgements about priority belong to the person doing the work. Platt would rank them.
That is a deliberate divergence rather than an oversight, because a repository that
prioritises research directions is making claims it cannot check.

## Boundary

**Platt's evidence is anecdotal and his tone is polemical.** The claim that molecular
biology advanced faster than other fields *because* of strong inference is an assertion
about causes drawn from a small number of examples, and the article was contested on
exactly that ground.

**The method assumes the hypotheses can be enumerated.** Where the alternatives are not
known, which is the situation
`skills/ideas/data_analysis/unmodelled_discovery_space.md` describes, there is nothing to
exclude and the loop does not start.

**It also assumes an experiment can be run.** Much of this repository concerns a detector
that does not yet exist, where the excluding measurement is decades away and the
near-term choice is which model to build rather than which hypothesis to kill.

## Source

Platt, J. R. (1964). *Strong Inference*. *Science* **146**(3642), 347.
DOI 10.1126/science.146.3642.347. **In copyright; cited, not transcribed.**
