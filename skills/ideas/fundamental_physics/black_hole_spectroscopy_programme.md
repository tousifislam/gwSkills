---
id: black-hole-spectroscopy-programme
title: The two routes to a second ringdown mode fail for opposite reasons, and the overtone is twenty-six times harder to resolve
domain: fundamental_physics
version: 0.1.0
status: partially-addressed
maturity: active-research
origin_type: white-paper
statement_strength: community-consensus
question: Which second quasinormal mode should a no-hair test use, when the well-separated one is weakly excited and the strongly excited one is barely separated?
requires: [black-hole-spectroscopy, kerr-qnm-spectrum, excitation-factors, spherical-harmonic-modes, multipolar-no-hair-test, spectral-instability-and-echoes, final-mass-and-spin]
possible_routes: [higher harmonics from asymmetric binaries, overtones with controlled start times, joint fits across many events, nonlinear quadratic modes]
software: [qnm, qnmfits, scri, sxs]
sources: [arXiv:2205.01597, arXiv:2311.01300]
checks: scripts/check_spectroscopy.py
---

## Question

**A no-hair test needs two modes. Which two, and what does each cost?**

## Why it matters

[[black-hole-spectroscopy]] establishes the principle: every quasinormal frequency of a
Kerr black hole is fixed by its mass and spin, so measuring two of them overdetermines the
system and tests the hypothesis. **The principle is unambiguous and the practice comes down
to a choice between two bad options**, which is not obvious from the principle.

## The size of the gap

Computed with `qnm` at `a = 0.69`, the spin of a typical equal-mass remnant
([[final-mass-and-spin]]). **[verified]** by running:

| mode | `M omega_R` | quality factor | separation from `(2,2,0)` |
|---|---|---|---|
| `(2,2,0)` | `0.5282` | `3.25` | |
| **`(2,2,1)`** overtone | `0.5165` | `1.05` | **`2.2 %`** |
| **`(3,3,0)`** harmonic | `0.8372` | `5.03` | **`58.5 %`** |
| `(4,4,0)` | `1.1339` | `6.70` | `114.7 %` |
| `(2,1,0)` | `0.4530` | `2.75` | `14.2 %` |

Two damped sinusoids separate when their frequency difference exceeds the linewidth, so
the signal-to-noise ratio needed scales as `1/(domega tau)`. Taking the ratio, which
removes the unknown coefficient: **resolving the first overtone is `26` times harder than
resolving the `(3,3,0)` harmonic** **[verified]**.

**So use the harmonic. Except that the harmonic is not there.** The `(3,3)` amplitude
scales with the mass asymmetry and **vanishes identically for an equal-mass
non-spinning binary** ([[spherical-harmonic-modes]]). The strongly excited second mode is
badly separated, and the well separated second mode is weakly excited, **and which failure
you get is set by the mass ratio of the source, not by anything the analyst controls.**

| `q` | `(3,3)` relative excitation `~ (m1-m2)/M` | which route works |
|---|---|---|
| `1.0` | `0` | overtone only |
| `1.5` | `0.20` | marginal |
| `4.0` | `0.60` | harmonic |

**[verified]**. **This is the actual structure of the problem**, and it explains why the
field's ringdown claims have concentrated on overtones for near-equal-mass events despite
the overtone being the harder measurement.

## The third difficulty, which is not about resolution

[[spectral-instability-and-echoes]] establishes that the Kerr spectrum is **unstable**:
small perturbations far from the black hole move the overtones substantially while barely
moving the fundamental. **The overtone is therefore both the hardest mode to resolve and
the one whose predicted frequency is least robust.** A no-hair test built on it is testing
the least stable prediction with the least resolvable measurement.

Together with [[excitation-factors]], which establishes that excitation amplitudes depend
on the start time of the fit, **the overtone route has three independent problems and the
harmonic route has one**. That comparison is the useful output of this file.

## What is missing

1. **A start-time-independent overtone amplitude.** See [[excitation-factors]].
2. **Quadratic modes as a third option.** Nonlinear ringdown modes at sums of linear
   frequencies have been identified in simulations and are not weakly excited at
   comparable mass. **They are well separated by construction**, since a sum frequency is
   far from either parent, and they are not yet part of the standard test.
3. **A joint analysis over many events.** Each event is weak; the no-hair hypothesis is
   shared. This is the same structure as [[hierarchical-population-inference]], and it
   inherits the warning of [[waveform-systematics-at-high-snr]]: a common model error does
   not average down.

## How you would know you succeeded

Two modes measured in one event with the inferred mass and spin consistent between them,
where the second mode's identification does not depend on the fit start time. The last
clause has been the sticking point.

## Epistemic status

Black hole spectroscopy and the no-hair test are named by the LISA fundamental physics
white paper [**community-consensus**]. **The mode frequencies and quality factors were
computed by running `qnm` at `a = 0.69`, and the separations, the factor of `26`, the
excitation table, and the argument that the two routes fail for opposite reasons set by
the source's mass ratio are derived here.** The `1/(domega tau)` resolvability scaling
carries an `O(1)` coefficient that cancels in the ratio, which is why the ratio is quoted
and the absolute critical signal-to-noise ratio is not.

## Sources

Arun, K. G. *et al.* (2022). arXiv:2205.01597. **Open access.**

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. **Open access.** Sec. 2.7.
