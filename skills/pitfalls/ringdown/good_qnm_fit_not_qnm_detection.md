---
id: good-qnm-fit-not-qnm-detection
title: An excellent quasinormal-mode fit is not a detection of the modes fitted
domain: ringdown
version: 0.1.0
severity: high
tempting_inference: Adding the first overtone substantially improves the ringdown fit, therefore the first overtone is present in the data.
requires: [inverse-problems-and-non-uniqueness, quasinormal-mode-definition, excitation-factors, black-hole-spectroscopy-programme]
software: [qnm, qnmfits, scri]
sources: [derived]
checks: scripts/check_ringdown_pitfalls.py
---

## Tempting inference

```
premise      a one-mode fit leaves residual R1
premise      adding the first overtone gives residual R2 < R1
conclusion   therefore the first overtone is present in the data
                       ^ R2 < R1 was guaranteed before any data were seen
```

## Why it is wrong

**Two independent reasons, and either alone is fatal.**

**The improvement is guaranteed.** With the frequencies fixed, fitting amplitudes is
linear least squares, and adding a mode is adding a column to the design matrix. The
residual is non-increasing by construction **[verified]**, whatever the data contain.
An improvement is therefore evidence of nothing at all.

**The basis is not complete.** [[quasinormal-mode-definition]] establishes that a mode
decaying in time diverges in space, so quasinormal modes are not normalisable and no
finite sum is a complete representation. **A superb reconstruction can be assembled from
components none of which was individually excited.**

## The demonstration

Fit a two-mode model to data containing **only** the fundamental plus noise, at a remnant
spin `a = 0.69`, averaged over `200` noise realisations: **[verified]**

| injected noise | recovered `|A_221|` | ratio |
|---|---|---|
| `1e-2` | `3.09e-3` | `0.31` |
| `1e-3` | `3.23e-4` | `0.32` |
| `1e-4` | `3.00e-5` | `0.30` |

**A fit to data with no overtone in it returns an overtone amplitude of `0.3` times the
noise, at every noise level.** So an overtone amplitude below roughly a third of the noise
is what the fit returns from nothing.

And the worst case is not a spurious small amplitude but a confident wrong answer: one
damped sinusoid fitted to a genuine two-mode ringdown reaches a residual of `5.8e-2`,
**unremarkable at signal-to-noise ratio `17`**, while recovering the frequency to `0.08 %`
and the damping rate wrong by `34 %` **[verified]**. A remnant mass read off that fit is
right and a remnant spin is badly wrong, **and the residual gives no hint which.**

## Symptoms

- Fitted amplitudes that move strongly with the fit start time. See
  [[overtone-start-time-dependence]].
- Overtone parameters strongly correlated with each other or with the fundamental.
- Bayes factors that swing with the amplitude prior, which is the signature of the data
  not constraining the amplitude.
- A reported amplitude comparable to or below the noise level.
- Improvement continuing as further overtones are added, with no stopping criterion.

## Correct practice

- **Compare models with the same number of free parameters**, or penalise parameters
  explicitly. A nested comparison against a smaller model measures flexibility.
- **Vary the start time** and report the stability, not the best value.
- Run injections: recover a known signal **without** the overtone and confirm the pipeline
  reports its absence.
- Quote the amplitude against the noise level, so a reader can apply the `0.3` threshold.
- Test identifiability directly through the conditioning of the fit, which is computable
  before the data arrive.

## Related

The mechanism is in [[inverse-problems-and-non-uniqueness]]. The observational status of
overtone detections is a null test in
`skills/negative_results/REGISTRY.md`, which is a different statement and should not be
conflated with this one: **this file is about what a fit can establish, that one is about
what has been seen.**

## Sources

Derived here, mode frequencies from `qnm` 0.4.4. Reproduced by
`scripts/check_ringdown_pitfalls.py`.
