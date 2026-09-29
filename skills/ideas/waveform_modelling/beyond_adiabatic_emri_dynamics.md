---
id: beyond-adiabatic-emri-dynamics
title: Transient resonances are seven orders of magnitude larger than the term everyone is computing
domain: waveform_modelling
version: 0.1.0
status: open
maturity: established-open-problem
origin_type: white-paper
statement_strength: community-identified-opportunity
question: How should transient resonances, the secondary spin and the transition to plunge be included, given that resonances sit between adiabatic and post-adiabatic order rather than beyond them?
requires: [kerr-geodesics-and-the-carter-constant, orbital-precession-and-the-carrier-phase, second-order-self-force-waveforms, innermost-circular-orbit]
possible_routes: [resonance-crossing matched asymptotics, numerical evolution through resonance, statistical marginalisation over resonance jumps, including secondary spin at post-adiabatic order]
software: [FastEMRIWaveforms, KerrGeoPy, bhptoolkit]
sources: [arXiv:2311.01300]
checks: scripts/check_emri_phasing.py
---

## Question

What else enters an EMRI phase at or above post-adiabatic order, and is any of it larger
than post-adiabatic order itself?

## Why it matters

[[second-order-self-force-waveforms]] establishes a two-term hierarchy and a programme to
complete it. That hierarchy is missing an entry larger than one of its terms.

## The size of the gap

A generic Kerr orbit is triperiodic: radial, polar and azimuthal
([[kerr-geodesics-and-the-carter-constant]]). When the radial and polar frequencies pass
through a ratio of small integers, the orbit-averaging that defines adiabatic order fails.
The inspiral crosses such a resonance in finite time, and the phase acquires a jump.

The standard scaling of that jump is `eps^(-1/2)`. In the hierarchy:

| contribution | order | `eps = 1e-5` | `eps = 1e-3` |
|---|---|---|---|
| adiabatic | `eps^-1` | `1e5` rad | `1e3` rad |
| resonance crossing | `eps^-1/2` | `316` rad | `31.6` rad |
| post-adiabatic | `eps^0` | `1` rad | `1` rad |
| omitted after post-adiabatic | `eps^1` | `1e-5` rad | `1e-3` rad |

By exponent arithmetic alone, the resonance term is `316` times larger than the
post-adiabatic term and `3e7` times larger than what post-adiabatic order neglects.

Second-order self-force is an expensive, well-organised programme to compute a term of
order `1` radian, while a term of order `300` radians is handled by an approximation
nobody would accept for the smaller one. The ordering is standard; the consequence drawn
here is that resonances are larger than the post-adiabatic programme, not a correction
to it.

Checked in `scripts/check_emri_phasing.py`: `check_resonances_exceed_the_term_being_computed`,
`check_the_ordering_holds_at_every_mass_ratio`.

## What else sits at post-adiabatic order

**The spin of the secondary.** A `10` solar mass black hole orbiting a `1e6` solar mass
one contributes to the phase at `O(eps^0)`, the same order as the second-order self-force.
An EMRI waveform that includes 2SF and neglects the secondary spin is therefore
inconsistent at its own order.

**The transition to plunge.** The two-timescale expansion assumes the inspiral is slow
compared with an orbit. Near the innermost stable orbit ([[innermost-circular-orbit]])
that separation degrades, and the expansion stops converging in the regime that carries
the most signal-to-noise ratio.

## What is missing

1. **Which resonances are crossed, for which orbits.** This depends on the full inspiral
   trajectory, so it cannot be tabulated independently of the source parameters.
2. **The jump's magnitude, not just its scaling.** `eps^(-1/2)` fixes how it grows; the
   coefficient depends on the orbital phase at crossing, which is effectively a random
   variable set by initial conditions.
3. **How to handle the last point in inference.** If the jump depends on an unmeasurable
   phase, it may have to be marginalised rather than modelled, the conclusion
   [[waveform-error-marginalization]] reaches from a different direction.

## Possible routes

- **Matched asymptotics across the crossing**, joining adiabatic evolution on either side.
- **Direct numerical evolution through the resonance**: expensive but definitive, and
  usable to calibrate the above.
- **Marginalise over the jump.** Treat the crossing phase as a nuisance parameter. Cheap,
  at the cost of measurement precision on everything correlated with it.
- **Include the secondary spin at post-adiabatic order**: bookkeeping rather than new
  theory, and not yet standard.

## How you would know you succeeded

An EMRI waveform that crosses a resonance and agrees with direct numerical evolution to
better than `1e-2` rad through the crossing, for an adversarially chosen crossing phase.

## Epistemic status

Resonances, secondary spin and the plunge transition are named as challenges by the white
paper [community-identified-opportunity], and the `eps^(-1/2)` scaling is standard.
Derived here, not in the white paper: the single table of all four contributions, and the
conclusion that the resonance term exceeds the post-adiabatic term by `316`, inverting the
field's allocation of effort.

## Sources

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. Open access.
Sec. 4.3.3.4 on transient resonances, Sec. 4.3.5 on remaining challenges.
