---
id: the-direct-wave-and-what-bob-explains
title: A sum of quasinormal modes is not the whole merger, and what is left over is what BOB was describing
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Kankani et al. (2026), arXiv:2603.15474
source_equations: []
requires:
  - backwards-one-body
  - light-ring-and-the-eikonal-correspondence
used_by: []
checks:
  - scripts/check_bob.py
---

## Purpose

`skills/knowledge/04_black_holes/black_hole_spectroscopy.md` treats the post-merger signal as a
sum of quasinormal modes and records that the modes are not a complete set, so an
`N`-overtone fit is not a projection. **This file is what sits in the gap**, and it turns
out to be the thing [[backwards-one-body]] was modelling without knowing it.

## The empirical puzzle

BOB reproduces the merger-ringdown accurately **near the peak**, where a quasinormal-mode
sum does badly, and it does so with far fewer parameters. `KBM` state the problem
plainly: "the physical origin of BOB's remarkable accuracy near the waveform peak remains
unclear."

**That is the right question to ask of a parameter-free model.** A calibrated model that
fits well has explained nothing; a model with nothing fitted that fits well is either
lucky or right, and the difference is worth chasing.

## Two answers, in order

**First, the `sech` comes out of the poles.** Using the Pöschl-Teller potential, for which
the quasinormal spectrum is known in closed form, `KBM` show that the quasinormal pole
contributions **produce the hyperbolic-secant amplitude profile** that
[[backwards-one-body]] derives from the null congruence. Two routes, one answer: the
geodesic-congruence argument and the pole structure of an exactly solvable potential agree.

**Second, and this is the substantive part, BOB captures what the poles leave behind.**
Rational filters remove quasinormal content from a waveform without fitting anything, and
applying them to both BOB and numerical-relativity waveforms shows that BOB "naturally
captures the direct wave component of the merger radiation".

The **direct wave** is a distinct non-quasinormal contribution, identified through those
filters. `skills/knowledge/04_black_holes/black_hole_spectroscopy.md` records the reason such a
thing must exist: quasinormal modes are not a complete set, because a mode decaying in
time necessarily blows up in space, so "it is in general impossible to represent regular
initial data on the spacetime as a sum of QNMs". **The direct wave is a name for the
residual that incompleteness guarantees.**

**So the puzzle resolves as a category correction.** BOB was never a quasinormal-mode
model that happened to work early. It describes a different component, one that a mode
sum cannot represent at all, and its advantage near the peak is where that component
dominates. That also explains why the two descriptions agree at late times: BOB's
amplitude "approaches that of the fundamental QNM", as it must, once the direct wave has
decayed.

## What the direct wave's frequency tracks

`KBM` use BOB's analytic form to probe the direct wave across parameter space, and find:

| | |
|---|---|
| **not** correlated with | the remnant's **horizon frequency**, even at high spin |
| strongly correlated with | the **news frequency at the time of peak news amplitude** |

**The negative result is the informative one.** The horizon frequency is the natural
guess for a quantity set by the remnant, and it is wrong. The direct wave instead
remembers the *source* at the moment of peak emission, which is consistent with it being
radiation that reached the observer directly rather than being reflected and re-emitted by
the curvature potential.

That is also the picture [[backwards-one-body]] is built on: `McW`'s account has most of
the pre-merger emission reflected by the curvature potential, with a distinct component
sourced at the light ring. **A frequency that tracks the news at peak rather than the
horizon is what that account predicts.**

## Why this matters beyond BOB

**A ringdown test that fits a mode sum is fitting an incomplete basis**, and the residual
is not noise: it is a physical component with its own frequency, which correlates with a
source property rather than a remnant property.
`skills/knowledge/09_tests_of_general_relativity/` and
`skills/knowledge/04_black_holes/black_hole_spectroscopy.md` both depend on separating remnant
information from source information, and the direct wave crosses that line.

**And it sharpens what "adding overtones improves the fit" means.** Layer 04 records that
overtones improve a ringdown fit generically. Part of what they are improving is the
representation of a component that is not a mode at all, which is the strongest available
argument for treating overtone counts as fit quality rather than as detections.

## Inputs and output

Input: a waveform, and a rational filter tuned to the remnant's quasinormal frequencies.
Output: the non-quasinormal residual. **The filter requires the remnant's frequencies and
nothing else**, which is what makes it fit-free and therefore usable as evidence.

## Assumptions and domain of validity

The Pöschl-Teller demonstration is for an exactly solvable potential, not for Kerr; it
establishes that the `sech` profile can arise from pole structure, not that it does so in
the same way for a real remnant. The direct-wave identification uses rational filters,
whose output depends on which modes are filtered. The parameter-space study is through
BOB's analytic form, so it inherits BOB's assumptions and is a study of the model's direct
wave alongside numerical relativity's.

## Conventions

News is `hdot`. "Direct wave" is the non-quasinormal component isolated by rational
filtering. The horizon frequency is the remnant's, not the source's. `KBM` denotes
Kankani et al.; `McW` McWilliams.

## Failure modes

1. **Treating the post-merger signal as a mode sum plus noise.** The residual is a
   physical component with a frequency that correlates with a source property.
2. **Reading the Pöschl-Teller result as a derivation for Kerr.** It shows the mechanism
   is available, not that it operates identically.
3. **Assuming the direct wave carries remnant information.** It does not track the horizon
   frequency, which is the paper's negative result.
4. **Counting overtones as detections.** Part of what an added overtone fits is a
   component that is not a mode; layer 04 carries the completeness argument.
5. **Expecting BOB and a mode sum to be alternatives.** They describe different
   components and agree at late times because the direct wave has decayed by then.
6. **Applying a rational filter without stating which modes were removed.** The residual
   is defined by the filter.
7. **Using this to argue BOB is a quasinormal-mode model.** It is not, and that is the
   file's conclusion.

## Boundary of this source

`KBM` establish the `sech` from Pöschl-Teller poles, identify BOB with the direct wave by
rational filtering, and characterize the direct wave's frequency correlations. **They do
not connect the direct wave to the quasinormal incompleteness theorem, which is what
guarantees such a component exists**; that connection is drawn here from layer 04. The
paper does not treat precessing or eccentric systems, does not quantify the direct wave's
contribution to a ringdown test's systematic error, and works within BOB's own
assumptions when surveying parameter space.

## Source

Kankani, A. *et al.* (2026). "Direct Waves in Black-Hole Binary Mergers: Insights from the
Backwards One Body Model." arXiv:2603.15474. **Open access.** The quasinormal
incompleteness result is `skills/knowledge/04_black_holes/black_hole_spectroscopy.md`.
See `references/sources.md`.
