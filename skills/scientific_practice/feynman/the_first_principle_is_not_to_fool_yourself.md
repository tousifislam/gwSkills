---
id: the-first-principle-is-not-to-fool-yourself
title: You are the easiest person to fool, so the safeguards must be structural rather than intentional
practitioner: feynman
source_author: Richard P. Feynman
source: Cargo Cult Science
source_year: 1974
source_status: copyrighted-readable
type: epistemic_hygiene
version: 0.1.0
observed_in:
  - skills/pitfalls/README.md
  - skills/pitfalls/ringdown/good_qnm_fit_not_qnm_detection.md
  - skills/knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md
  - skills/negative_results/REGISTRY.md
requires: [inverse-problems-and-non-uniqueness, good-qnm-fit-not-qnm-detection]
checks: scripts/check_practice.py
---

## The practice

The line from *Cargo Cult Science* that carries the essay is that the first principle is
not to fool yourself, and that you are the easiest person to fool.

The consequence people usually skip is the one that matters: **if the failure is
self-deception, then resolving to be careful cannot fix it**, because the resolution is
made by the same mind that is being fooled. **The safeguard has to be structural**: a
procedure that produces a result you did not choose.

## Where this repository followed it, or did not

**The whole `pitfalls/` tree is an attempt at the structural version**, and it has a rule
that exists for exactly this reason: a pitfall must be **demonstrated, not asserted**.
Every check constructs the case where the tempting inference gives the wrong answer and
measures how wrong. A warning nobody has made spring is a warning nobody needs to believe,
and writing one is a way of feeling careful without being careful.

**The sharpest instance is a fit that cannot fail.**
`skills/knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md`
establishes that adding a mode to a nested linear ringdown fit **cannot raise the
residual**, so the improvement is guaranteed before any data are seen. A two-mode fit to
data containing no overtone returns an overtone amplitude of `0.3` times the noise, at
every noise level over three decades. **The fit will always reward you**, which is the
purest form of the thing Feynman is warning about, and the only defence is a comparison
the fit does not control.

Worse, one damped sinusoid fitted to a genuine two-mode ringdown reaches a residual of
`5.8e-2`, unremarkable at signal-to-noise ratio `17`, while recovering the frequency to
`0.08 %` and the damping rate wrong by `34 %`. **A remnant mass read off that fit is
right and a remnant spin is badly wrong, and the residual gives no hint which.**

**The registry does the same job for absences.**
`skills/negative_results/REGISTRY.md` refuses an entry that does not say what it fails to
rule out, because the standard way to fool yourself with a null result is to read a bounded
absence as a proven one.

## What ignoring it costs

**Confidence that scales with flexibility rather than with evidence.** Every method in this
repository that fits something has this property: surrogates reproduce their training set
below the training set's own error, bank methods return the bank, a `BayesWave`
reconstruction fits noise given enough wavelets. In each case the output looks better as the
model gets freer, and none of that is evidence.

## Boundary

**The essay gives a principle and one heuristic, not a method.** "Bend over backwards" is
an instruction about attitude. This repository's translation of it into executable checks
is an extension, and the extension can fail in its own way: a check written by the same
person who wrote the claim inherits that person's blind spots. **The independent versions
in this repository are the ones that used an external tool**, `qnm`, `LALSuite` or `pycbc`,
to produce a number the author did not choose.

## Source

Feynman, R. P. (1974). *Cargo Cult Science*. Caltech commencement address, published in
*Engineering and Science* **37**(7). Readable at `calteches.library.caltech.edu`.
**In copyright; cited, not transcribed.**
