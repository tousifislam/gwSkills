---
id: nonlinear-memory
title: The non-linear memory effect
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: []
requires: [tails-and-hereditary-integrals, pn-order-counting]
used_by: []
checks: scripts/check_pn_structure.py
---

## Purpose

Describe the one post-Newtonian effect whose formal order and whose actual size
disagree by two and a half PN orders, in the dangerous direction.

## The effect

Gravitational waves themselves carry energy, and that energy radiates. The
non-linear memory is the gravitational radiation produced by the gravitational
radiation, interpreted as the emission by the gravitons themselves, following the
formulas for emission by massless particles. [`B` Sec. 1.2.2, after Braginsky and
Thorne, Christodoulou, Thorne]

It takes the form of a **simple anti-derivative of an instantaneous term**.

## The order it enters, and the order it matters

**It originates at 2.5PN in the wave generation formalism.** But it is hereditary,
and `B` states the consequence directly:

> Because of the cumulative effect of integration over the whole past, the memory
> term, though originating from 2.5PN order, finally contributes in the waveform
> at Newtonian order.

[`B` Sec. 1.2.2, after Wiseman and Will, Arun et al.]

**A 2.5PN effect that contributes at 0PN.** This is the sharpest example in the
whole PN framework of why formal order counting is not a reliable guide to
magnitude, and it is the counterpart to [[effacement-and-tidal-effects]], where a
5PN effect is an 11 percent correction.

## What it looks like

- The amplitude **grows on a radiation-reaction timescale**, not an orbital one.
- It is **nearly constant over one orbital period**.
- It is therefore **essentially a zero-frequency, DC effect**.

So it appears as a slowly accumulating offset in the strain rather than an
oscillation, and the detector's response to it is suppressed precisely because
ground-based instruments are insensitive at zero frequency. **It is a large
waveform contribution that is hard to observe**, which is a different statement
from a small one.

## In the flux it is instantaneous

Because the memory is an anti-derivative of an instantaneous term, the energy flux,
which involves the **time derivative** of the waveform, sees the instantaneous
term back again. [`B` Sec. 1.2.2] **The memory is hereditary in the waveform and
instantaneous in the flux.**

This is why an energy-balance calculation can miss it entirely while a waveform
calculation cannot. A code that computes the phase from the flux and then
reconstructs the amplitude will not produce the memory.

## Computing it

In principle the memory contribution must be computed using **a model for the past
evolution of the binary**, since it integrates over the whole history. [`B`
Sec. 1.2.2] That makes it, like the tails of
[[tails-and-hereditary-integrals]], impossible to evaluate from the
instantaneous state.

## Failure modes

1. **Ranking the memory by its 2.5PN label.** It contributes at Newtonian order in
   the waveform.
2. **Assuming a small waveform contribution because it is unobserved.** It is
   large and at zero frequency, which is where detectors are least sensitive.
3. **Expecting the memory in a waveform reconstructed from the flux.** The flux
   sees it as instantaneous; the memory lives in the waveform.
4. **Evaluating it from instantaneous orbital elements.** It needs the past
   history.
5. **Confusing it with the linear memory** from unbound masses; this is the
   non-linear, radiation-sourced effect.
6. **Assuming it averages away over an orbit.** It is nearly constant over an
   orbit, which is the opposite.

## Boundary of this source

`B` Sec. 2.4.4 gives the derivation. The high-PN-order computation for
inspiralling binaries is attributed there to Favata, and the detectability of
memory, including stacking across events, is outside this paper.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Secs. 1.2.2 and 2.4.4.
