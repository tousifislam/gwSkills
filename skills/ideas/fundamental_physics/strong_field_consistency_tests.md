---
id: strong-field-consistency-tests
title: A consistency test compares two halves of a signal against a model, so its resolving power stops at the model's error
domain: fundamental_physics
version: 0.1.0
status: open
maturity: emerging
origin_type: agent-derived
statement_strength: agent-generated-hypothesis
question: How much can an inspiral-merger-ringdown consistency test actually resolve, once the general-relativistic model's own error is counted as a systematic in both halves?
requires: [testing-strategy-and-theory-requirements, waveform-systematics-at-high-snr, final-mass-and-spin, black-hole-spectroscopy-programme, lisa-waveform-accuracy-gap, multipolar-no-hair-test]
possible_routes: [error budgets that include model error in both halves, tests using only the correlated part of the model error, cross-family consistency, tests that do not require a model]
software: [lalsuite, bilby, qnmfits]
sources: [arXiv:2205.01597]
checks: scripts/check_ppe_leverage.py
---

## Question

**The inspiral and the ringdown are analysed separately and their inferred remnant
parameters compared. What is the floor on that comparison?**

## Why it matters

This is the most widely reported test of general relativity in gravitational-wave
astronomy, and **its error budget conventionally contains statistical uncertainty and not
model uncertainty**. That is defensible today and stops being defensible at exactly the
signal-to-noise ratio where the test becomes interesting.

## The size of the gap

**The test.** Infer the remnant mass and spin from the inspiral, using
[[final-mass-and-spin]] to map the progenitor parameters forward. Infer them again from
the ringdown. **Compare.** A deviation from general relativity shows up as a disagreement.

**The floor.** Both halves use the same model family, so both carry a model error. Write
the inspiral bias as `b_i` and the ringdown bias as `b_r`. The test statistic is a
difference, so what enters is `b_i - b_r`, and:

| case | what the test sees | consequence |
|---|---|---|
| Errors uncorrelated | `sqrt(b_i^2 + b_r^2)` | a **false deviation** at `sqrt(2) b` |
| Errors perfectly correlated | `0` | the test is **blind** to that error |
| Partially correlated | in between | neither protection nor detection |

**[verified]**. **Both limits are bad and they are bad in opposite directions**, which is
the content of this file. Perfect correlation, which is what a single well-calibrated
family tends to produce, means the consistency test cannot see the error, so it passes,
**and the passing tells you nothing about whether the model was right.** Zero correlation
means the test fails on a correct theory.

**And the significance grows with loudness either way.**
[[waveform-systematics-at-high-snr]] establishes bias in units of `sigma` growing as
`rho`. So a model error that produces a `0.1 sigma` inconsistency today produces
**`4 sigma` at `rho = 1000`** **[verified]**, and the field's convention of reporting
consistency tests without a model-error term will generate a false detection of a
deviation from general relativity in the loud regime.

**The resolving power saturates.** The smallest deviation the test can establish is set by
`b_i - b_r`, which does not shrink with `rho`. **[verified]** at `rho = 1e5`, where the
statistical error has fallen by `4000` from today and the resolvable deviation has not
moved at all. **The test stops improving at `rho ~ 1/sqrt(1 - M)`**, which is the crossover
of [[waveform-systematics-at-high-snr]] and is `100` for the current
numerical-relativity floor.

## What is missing

1. **The correlation between the two halves' model errors.** Nobody has measured it, and
   the table above says it is the single number that determines whether the test is
   conservative or anti-conservative.
2. **A model-error term in the published error budget.** Currently absent.
3. **A test whose null hypothesis does not require a full model.** Black hole
   spectroscopy is closer to this, since [[black-hole-spectroscopy-programme]] compares two
   ringdown modes against each other and needs no inspiral model, though it inherits its
   own three problems.

## Possible routes

- **Measure the correlation** by analysing injections with two model families and
  correlating the biases. Cheap, and decisive for item 1.
- **Restrict the test to the uncorrelated component**, which is conservative and
  computable once item 1 is done.
- **Cross-family consistency**, comparing the same half between families, which bounds
  the shared error only from below.
- **Model-free tests**, of which spectroscopy is the leading example.

## How you would know you succeeded

A consistency test reported with a model-error contribution in its error budget, and a
stated correlation coefficient between the inspiral and ringdown biases. Neither has been
published.

## Epistemic status

**This file is derived** [**agent-generated-hypothesis**]. The LISA fundamental physics
white paper names strong-field consistency tests as a target and does not analyse their
model-error floor. **The correlation table, the two failure limits, the `4 sigma` false
deviation at `rho = 1000` from a `0.1 sigma` inconsistency today, and the saturation of
resolving power at `rho ~ (1-M)^(-1/2)` are all derived here.** The treatment of the two
biases as a simple difference assumes the mapping from progenitor to remnant parameters is
locally linear, which is the same assumption the test itself makes.

## Sources

Arun, K. G. *et al.* (2022). arXiv:2205.01597. **Open access.**
