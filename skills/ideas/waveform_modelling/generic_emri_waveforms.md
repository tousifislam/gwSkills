---
id: generic-emri-waveforms
title: EMRI waveforms must be generic, accurate to a radian over a hundred thousand cycles, and fast enough to sample
domain: waveform_modelling
version: 0.1.0
status: partially-addressed
maturity: active-research
origin_type: white-paper
statement_strength: community-consensus
question: Can one model be generic in spin, eccentricity and inclination, accurate over a hundred thousand cycles, and fast enough for stochastic sampling, when each requirement alone is achievable and no model has two?
requires: [kerr-geodesics-and-the-carter-constant, teukolsky-equation, second-order-self-force-waveforms, beyond-adiabatic-emri-dynamics, empirical-interpolation-and-reduced-order-quadrature]
possible_routes: [precomputed amplitude grids with online interpolation, GPU evaluation, reduced-order modelling of the trajectory, neural amplitude interpolation]
software: [FastEMRIWaveforms, bhptoolkit, KerrGeoPy, BHPTutils]
sources: [arXiv:2311.01300]
checks: scripts/check_emri_phasing.py
---

## Question

**Can accuracy, generality and speed be had at once for a source that spends `1e4` to
`1e5` orbits in band?**

## Why it matters

EMRIs are the reason to want a millihertz detector. **They measure the multipole structure
of a massive black hole to fractional accuracy `1e-6` to `1e-4`**, which is not approached
by any other observation of any kind. That precision is the direct consequence of the cycle
count, and so is the difficulty: **the same `1e5` cycles that make the measurement possible
make the waveform hard.**

## The size of the gap

**The cycle count sets everything.** With `N ~ 1e5` cycles, coherence demands the phase be
right to much better than a radian across all of them, which is a fractional frequency
accuracy of `1/(2 pi N) = 1.6e-6` **[verified]**. **The same `1e5` is why the multipole
measurement reaches `1e-6`.** They are one number seen from two sides, and no model gets
one without paying for the other.

Now the three requirements, and what each costs.

| Requirement | Set by | Status |
|---|---|---|
| **Generic** in `(a, e, x)` plus secondary spin | astrophysics: EMRIs form eccentric and inclined | 2SF exists for `a = 0, e = 0` only |
| **Accurate** to `<< 1` rad over `1e5` cycles | the coherence argument above | post-adiabatic suffices, and is incomplete |
| **Fast** enough to sample | inference, see below | `FastEMRIWaveforms` achieves it, adiabatically |

**Speed is a hard requirement, not a convenience.** A stochastic sampler needs of order
`1e6` likelihood evaluations for one source. At `0.1` s per waveform that is
**`1.2` days for a single EMRI** **[verified]**, and the parameter space has enough
structure that `1e6` is optimistic. The white paper's stated requirement, that waveform
generation must enable parameter estimation over vast phase spaces, is this arithmetic.

**The three requirements are individually met and jointly unmet.** That is the actual
state of the field, and it is worth stating in that form because it identifies the problem
as one of combination rather than of any single missing capability.

## What is established

- [[kerr-geodesics-and-the-carter-constant]]: three frequencies, hence a triple mode sum.
- [[teukolsky-equation]]: the amplitudes come from separating it mode by mode.
- [[empirical-interpolation-and-reduced-order-quadrature]]: the machinery that makes
  precomputed-amplitude models fast is the same machinery used for comparable-mass
  surrogates.
- [[beyond-adiabatic-emri-dynamics]]: what enters the phase besides the self-force.

## What is missing

**The generic case at post-adiabatic order, evaluable in under a second.** Concretely:

1. **Amplitudes for generic orbits**, on a grid dense enough to interpolate to `1e-3`
   relative accuracy, in the four dimensions the orbit and the primary spin require.
2. **A trajectory at post-adiabatic order** for those same orbits, which is
   [[second-order-self-force-waveforms]].
3. **Both, in one code, fast.** `FastEMRIWaveforms` demonstrates that the speed is
   attainable with precomputed amplitudes and GPU evaluation. It does not yet carry the
   physics of item 2 across the parameter space of item 1.

## Possible routes

- **Precompute amplitudes, interpolate online.** The established route, and the one that
  makes the memory footprint rather than the arithmetic the constraint as dimensions grow.
- **GPU evaluation of the mode sum.** Buys two to three orders of magnitude and does not
  reduce the amount that has to be precomputed.
- **Reduced-order modelling of the trajectory** rather than the waveform, which is where
  the sequential cost actually is.
- **Neural interpolation of amplitudes.** Note the warning
  [[the-dimensionality-wall-in-surrogate-training]] records from the comparable-mass case:
  a neural surrogate bought comparable accuracy, not more coverage.

## How you would know you succeeded

A generic Kerr EMRI waveform, eccentric and inclined, post-adiabatic, agreeing with a
direct Teukolsky-based calculation to `1e-2` rad over `1e5` cycles, generated in under a
second on one GPU. Every published model today satisfies a strict subset.

## Epistemic status

The cycle counts, the `1e-6` to `1e-4` parameter accuracy and the speed requirement are the
white paper's [**community-consensus**]. **The `1.6e-6` fractional frequency accuracy, the
observation that it and the multipole precision are the same number, and the `1.2` days per
source are derived here.** The `0.1` s per waveform is an assumption stated so the
conclusion can be rescaled, not a measured figure.

## Sources

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. **Open access.**
Sec. 2.2.1 to 2.2.3, Sec. 3.3, Sec. 5.
