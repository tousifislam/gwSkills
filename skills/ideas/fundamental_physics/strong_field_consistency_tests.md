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

The inspiral and the ringdown are analysed separately and their inferred remnant
parameters compared. What is the floor on that comparison?

## Why it matters

This is the most widely reported test of general relativity in gravitational-wave
astronomy, and its error budget conventionally contains statistical uncertainty and not
model uncertainty. That is defensible today and stops being defensible at the
signal-to-noise ratio where the test becomes interesting.

## The size of the gap

**The test.** Infer the remnant mass and spin from the inspiral, using
[[final-mass-and-spin]] to map the progenitor parameters forward. Infer them again from
the ringdown, and compare. A deviation from general relativity shows up as a
disagreement.

**The floor.** Both halves use the same model family, so both carry a model error. Write
the inspiral bias as `b_i` and the ringdown bias as `b_r`. The test statistic is a
difference, so what enters is `b_i - b_r`, and:

| case | what the test sees | consequence |
|---|---|---|
| Errors uncorrelated | `sqrt(b_i^2 + b_r^2)` | a false deviation at `sqrt(2) b` |
| Errors perfectly correlated | `0` | the test is blind to that error |
| Partially correlated | in between | neither protection nor detection |

Both limits fail, in opposite directions. Perfect correlation, which a single
well-calibrated family tends to produce, means the consistency test cannot see the error,
so it passes, and the pass says nothing about whether the model was right. Zero
correlation means the test fails on a correct theory.

**Growth with loudness.** [[waveform-systematics-at-high-snr]] establishes bias in units
of `sigma` growing as `rho`. A model error that produces a `0.1 sigma` inconsistency today
produces `4 sigma` at `rho = 1000`, and reporting consistency tests without a model-error
term will produce a false detection of a deviation from general relativity in the loud
regime.

**Saturation of resolving power.** The smallest deviation the test can establish is set
by `b_i - b_r`, which does not shrink with `rho`. At `rho = 1e5` the statistical error has
fallen by `4000` from today and the resolvable deviation has not moved. The test stops
improving at `rho ~ 1/sqrt(1 - M)`, the crossover of [[waveform-systematics-at-high-snr]],
which is `100` for the current numerical-relativity floor.

Checked in `scripts/check_ppe_leverage.py`: `check_the_consistency_test_has_two_bad_limits`,
`check_a_tenth_of_a_sigma_today_is_four_sigma_at_lisa`, `check_a_gr_test_saturates_at_the_gr_model_error`.

## What is missing

1. **The correlation between the two halves' model errors.** It has not been measured, and
   the table above makes it the number that determines whether the test is conservative
   or anti-conservative.
2. **A model-error term in the published error budget.** Currently absent.
3. **A test whose null hypothesis does not require a full model.** Black hole
   spectroscopy is closer to this, since [[black-hole-spectroscopy-programme]] compares two
   ringdown modes against each other and needs no inspiral model, though it has its own
   three problems.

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

Derived here [agent-generated-hypothesis]. The LISA fundamental physics white paper names
strong-field consistency tests as a target and does not analyse their model-error floor.
Derived here, not in the source: the correlation table, the two failure limits, the
`4 sigma` false deviation at `rho = 1000` from a `0.1 sigma` inconsistency today, and the
saturation of resolving power at `rho ~ (1-M)^(-1/2)`. The treatment of the two biases as
a simple difference assumes the mapping from progenitor to remnant parameters is locally
linear, the same assumption the test itself makes.

## Sources

Arun, K. G. *et al.* (2022). arXiv:2205.01597. Open access.
