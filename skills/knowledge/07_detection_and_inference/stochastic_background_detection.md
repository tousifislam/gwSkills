---
id: stochastic-background-detection
title: A search whose sensitivity grows as the fourth root of time
layer: 07_detection_and_inference
version: 0.1.0
maturity: provisional
primary_source: arXiv:0903.0338
source_equations: ["133", "134"]
requires:
  - matched-filtering-optimality
  - detection-thresholds-and-coincidence
used_by: []
checks:
  - scripts/check_thresholds.py
---

## Purpose

Everything else in this layer assumes a **modelled** signal: matched filtering needs
a template, and the whole apparatus of `bayesian_parameter_estimation_and_the_fisher_
matrix.md` needs `h(theta)`. **A stochastic background has no template**, and the
repository has so far covered it only through the CMB route in
`skills/knowledge/01_fundamentals/cmb_and_inflationary_background.md`. This file supplies
the direct detection method, and the price paid for having no template.

## What is being measured

A superposition of unresolvable sources appears in a detector as **noise**, Gaussian
by the central limit theorem. It is conventionally described not by an amplitude but
by an energy density normalized to closure, `SS` Eq. (133):

```
rho_c = 3 H_0^2 / (8 pi G)          Omega_gw := ( d rho_gw / rho_c ) / d ln f
```

**[verified]**: `rho_c = 8.6e-27 kg/m^3` for `H_0 = 67.7`. `Omega_gw` is the fraction
of closure density in waves between `f` and `e f`. **A scale-free source gives a
power law, and inflation predicts a flat `Omega_gw`.**

The strain noise this induces, `SS` Eq. (134):

```
S_gw(f) = ( 3 H_0^2 / (10 pi^2) ) f^-3 Omega_gw(f)
```

**The `f^-3` is worth decomposing**, and `SS` does: **two powers** from converting
energy to squared strain, **one power** because `Omega_gw` is an energy per unit
*logarithmic* frequency. **[verified]** as a dimensional bookkeeping identity.

**Consequence: a flat `Omega_gw` is a steeply red strain spectrum.** A background
that is scale-free in energy is overwhelmingly a low-frequency signal in a detector,
which is why pulsar timing arrays, at nanohertz, are competitive with ground-based
instruments at 100 Hz despite vastly worse strain sensitivity.

## Cross-correlation, and its cost

With no template, `SS`'s move is to **use the noise in one detector as the filter for
another**. The common gravitational-wave component correlates; the instrumental
noises do not. Cross-correlating two detectors of identical noise density over
bandwidth `df` for time `T` reduces the output spectral noise density by
`(T df)^(1/2)`, so the detectable **amplitude** improves as `(T df)^(1/4)`.

**Compare with matched filtering, where signal-to-noise grows as `T^(1/2)`**, the
random-walk result verified in `matched_filtering_optimality.md`. The gap is severe
**[verified]**:

| amplitude gain | matched filtering | cross-correlation |
|---|---|---|
| `2x` | `T x 4` | `T x 16` |
| `10x` | `T x 100` | **`T x 10000`** |

**To buy a factor of ten in amplitude sensitivity, a stochastic search needs a
hundred times longer than a modelled search does.** That single exponent explains why
stochastic upper limits improve so slowly across observing runs while compact-binary
catalogues grow quickly.

**The fourth root is the price of having no template**, and it is not a technological
limitation.

## The separation tension

Cross-correlation has an optimum baseline, and both ends are bad:

- **Too far apart**: only waves with wavelength larger than the separation, or
  arriving perpendicular to it, contribute coherently. Since instrumental noise rises
  at low frequency, widely separated detectors lose the band where coherence
  survives.
- **Too close**: `SS` names the Hanford pair, two detectors in the same vacuum
  system, which suffer **common environmental and control-system noise**. Correlated
  instrumental noise is indistinguishable from a correlated signal.

**So the method's central assumption, uncorrelated instrumental noise, fails exactly
in the configuration that would maximize the signal.** This is the same product-rule
assumption that `detection_thresholds_and_coincidence.md` relies on for coincidence,
failing for the same reason, and here it is not a caveat but the design constraint.

## Assumptions and domain of validity

1. **Gaussian and stationary background**, justified by the central limit theorem
   only if sources genuinely overlap. A background of a few loud sources is not
   Gaussian.
2. **Isotropy.** `SS` Eq. (134) is for an isotropic background; an anisotropic one
   requires a directional analysis.
3. **Uncorrelated instrumental noise between detectors.** The load-bearing
   assumption, and the hardest to verify.
4. **Unpolarized background**, implicit in the strain conversion.
5. **Identical noise spectra** in the two detectors, for the quoted scaling.
6. **The geometric factor is not given.** `SS` describes the coherence loss with
   separation qualitatively; the overlap reduction function that quantifies it is not
   written down here. **The Hellings-Downs curve is now in
   `hellings_downs_correlation.md`.**

## Failure modes

1. **Expecting `T^(1/2)` improvement.** Stochastic sensitivity grows as `T^(1/4)` in
   amplitude; forecasts built on the wrong exponent are badly optimistic.
2. **Quoting a strain limit without the `f^-3`.** A flat `Omega_gw` and a flat `S_gw`
   are entirely different spectra.
3. **Using co-located detectors and assuming independent noise.** The failure mode
   the method cannot self-diagnose.
4. **Applying the isotropic formula to a directional search.**
5. **Assuming a background is Gaussian because it is unresolved.** It needs many
   overlapping sources, not merely unmodelled ones.
6. **Comparing `Omega_gw` limits across frequencies without care.** It is a per-log-
   frequency quantity, so band matters.
7. **Treating an astrophysical confusion background as noise to be removed.** For one
   search it is a foreground; for another it is the signal.

## Boundary of this source

`SS` defines `Omega_gw`, gives the strain conversion and the cross-correlation
scaling, and describes the separation tension qualitatively. It does not derive the
overlap reduction function, give the optimal filter for the cross-correlation
statistic, cover anisotropic or non-Gaussian backgrounds, or address separating an astrophysical
foreground from a cosmological background.

## Source

Sathyaprakash, B. S. and Schutz, B. F. (2009). "Physics, Astrophysics and Cosmology
with Gravitational Waves." *Living Reviews in Relativity* **12**, 2. arXiv:0903.0338.
**Open access.** Secs. 4.7.3, 8.1, 8.1.1, Eqs. (133), (134).
