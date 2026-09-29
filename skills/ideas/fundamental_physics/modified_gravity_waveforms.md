---
id: modified-gravity-waveforms
title: Constraints exist on coefficients of theories that have no waveform, and the tightest ones come from the weakest field
domain: fundamental_physics
version: 0.1.0
status: open
maturity: established-open-problem
origin_type: white-paper
statement_strength: community-consensus
question: What is being constrained when a beyond-GR coefficient is bounded, given that no complete merger waveform exists in any alternative theory?
requires: [parametrized-post-einsteinian-framework, testing-strategy-and-theory-requirements, binary-pulsar-tests, eob-beyond-general-relativity, pn-order-counting, environmental-effects-in-waveforms]
possible_routes: [numerical relativity in specific theories, effective field theory expansions with a small coupling, beyond-GR EOB, theory-agnostic bounds with honest interpretation]
software: [lalsuite, bilby, teobresums]
sources: [arXiv:2205.01597, arXiv:2311.01300]
checks: scripts/check_ppe_leverage.py
---

## Question

A ppE bound is a bound on a phase coefficient. When is it a bound on a theory?

## Why it matters

[[testing-strategy-and-theory-requirements]] establishes the requirement: mapping a
measured coefficient onto a theory needs that theory's prediction through merger, and
almost no alternative theory has one. The field therefore produces bounds on parameters
whose translation into physics is pending, which is not how they are usually reported.

## The size of the gap

**Where the constraining power is.** A ppE term modifies the phase by a power of frequency
at PN order `b`. [[pn-order-counting]] gives the structure, and the leverage comes from
the range of frequency over which the term varies relative to the general-relativistic
phase. Over a band from `f_low` to `f_high`, the discriminating power of a term at order
`b` scales as the span, so

| effect | PN order | strongest where |
|---|---|---|
| Dipole radiation | `-1` | low frequency, long inspiral |
| Tidal deformability | `+5` | high frequency, near merger |
| Ringdown deviations | merger | the last few cycles |

The most-quoted beyond-GR constraint, on dipole radiation, is a negative-PN effect, so it
is best measured in the weakest field available. Binary pulsars have a field strength
`v/c ~ 1e-3` and an observation baseline of decades, which is why [[binary-pulsar-tests]]
still sets the tightest dipole bounds although gravitational-wave detections probe far
stronger fields. This follows from the PN order of the deviation, not from sensitivity.

**Overlap with the environment.** [[environmental-effects-in-waveforms]] establishes that
environmental effects also enter at negative PN order, with dipole radiation at `-1` PN
coinciding exactly with an environmental term of `gamma = -2`. A dipole bound from a
source in a gas disc is a bound on the sum of two effects.

Checked in `scripts/check_ppe_leverage.py`: `check_negative_orders_get_their_leverage_from_low_frequency`,
`check_a_binary_pulsar_has_the_longer_baseline`, `check_tidal_terms_get_their_leverage_from_the_other_end`.

## What is missing

1. **Merger waveforms in any alternative theory.** [[eob-beyond-general-relativity]]
   records what exists, which is inspiral and specific theories. The merger carries most
   of the signal-to-noise ratio, is where a modification would be largest, and has no
   prediction.
2. **A statement of what a ppE bound excludes.** Without item 1, a bound constrains the
   region of theory space where the inspiral parameterisation is valid, which is not the
   region where a modification would be most visible.
3. **The circularity with waveform accuracy.**
   [[waveform-systematics-at-high-snr]] establishes that general-relativistic model error
   produces a bias growing linearly in signal-to-noise ratio. A beyond-GR search looks for
   a residual, and model error is a residual, so at `rho = 1000` a general relativity
   waveform error at today's acceptable level appears as a `40 sigma` deviation. The
   constraint on new physics saturates at the accuracy of the null hypothesis, and
   loudness does not improve it further.

Item 3 is the binding one, and it is derived rather than reported: the reachable bound on
any beyond-GR parameter is set by [[lisa-waveform-accuracy-gap]], not by the detector.

Checked in `scripts/check_ppe_leverage.py`: `check_a_gr_test_saturates_at_the_gr_model_error`.

## Possible routes

- **Numerical relativity in specific theories**, which exists for a few and is the only
  route to item 1.
- **Effective field theory with a small coupling**, giving perturbative corrections to a
  GR waveform, which is tractable and restricts the theories reachable.
- **Beyond-GR EOB**, extending [[eob-beyond-general-relativity]] through merger.
- **Theory-agnostic bounds, reported with their domain of validity**, which costs nothing
  and is not current practice.

## How you would know you succeeded

A bound on a named theory's coupling constant derived from a waveform valid through
merger in that theory, with the general-relativistic model error included in the error
budget. No published constraint currently satisfies both clauses.

## Epistemic status

The need for beyond-GR predictions of accuracy comparable to general-relativistic
templates is the white papers' [community-consensus], as is the observation that most
beyond-GR models remain at early stages. Derived here, not in the sources: the comparison
of where each PN order gets its leverage, the point that binary pulsars outperform mergers
on dipole radiation because of its negative PN order, the overlap with environmental
effects at the same order, and the saturation of beyond-GR constraints at the
general-relativistic model error.

## Sources

Arun, K. G. *et al.* (2022). arXiv:2205.01597. Open access.

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. Open access. Sec. 6.
