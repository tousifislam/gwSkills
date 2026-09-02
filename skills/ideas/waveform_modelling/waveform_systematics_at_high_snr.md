---
id: waveform-systematics-at-high-snr
title: A model that is unbiased today is biased at forty sigma at LISA signal-to-noise, without changing
domain: waveform_modelling
version: 0.1.0
status: open
maturity: established-open-problem
origin_type: white-paper
statement_strength: community-consensus
question: At what signal-to-noise ratio does waveform model error stop being negligible and start dominating, and how does that threshold move when events are combined?
requires: [bayesian-parameter-estimation-and-the-fisher-matrix, waveform-accuracy-requirements, hierarchical-population-inference, testing-strategy-and-theory-requirements]
possible_routes: [reduce model error, marginalise over model error, restrict to sources where the error is known, cross-model consistency as a veto]
software: [bilby, cogwheel, pycbc, gwfast]
sources: [arXiv:2311.01300, arXiv:2306.13745]
checks: scripts/check_systematics.py
---

## Question

**Model error does not depend on the signal-to-noise ratio and the statistical error does.
Where do they cross?**

## Why it matters

This is the single fact that makes waveform accuracy a science-limiting issue rather than
a technical one, and it applies to **every** next-generation instrument, not only LISA.
Cosmic Explorer reaches the same regime from the opposite direction: nearby sources at
enormous signal-to-noise ratio rather than distant ones at cosmological distance.

## The size of the gap

**Systematic bias is a property of the model. Statistical error is a property of the
noise.** For a fixed model, the bias `dtheta_sys` in a parameter does not change when the
source gets louder, while the statistical width goes as `sigma ~ 1/rho`
([[bayesian-parameter-estimation-and-the-fisher-matrix]]). So

```
dtheta_sys / sigma   ~   rho
```

**Bias measured in standard deviations grows linearly with signal-to-noise ratio.**
Take a model whose error is exactly at the threshold of visibility today, `1 sigma` at
`rho = 25`: **[verified]**

| `rho` | bias in units of `sigma` |
|---|---|
| `25` | `1.0` |
| `100` | `4.0` |
| `1000` | **`40`** |

**A model that is perfectly adequate today is wrong by forty standard deviations at LISA
signal-to-noise, having not changed at all.** The model did not get worse. The error bar
got smaller, and the bias stayed where it was.

**Stacking makes it worse again.** Combining `N` events shrinks the combined statistical
error as `1/sqrt(N)` while a *common* model error, which is what a shared waveform family
produces, does not shrink at all: **[verified]**

```
dtheta_sys / sigma_combined   ~   rho sqrt(N)
```

At `rho = 1000` and `N = 10` that is **`126 sigma`**. This is the exact reason
[[waveform-accuracy-requirements]] carries a population criterion `1/(N_s rho^2)` alongside
the single-source one, and **why averaging over events is not a defence: the noise averages
down and the model error does not.** The same argument governs
[[hierarchical-population-inference]], where every event is analysed with the same family.

**The crossing point.** Setting `dtheta_sys / sigma = 1` for a model with mismatch
`1 - M` gives `rho_crossover ~ 1/sqrt(1 - M)` **[verified]**, which is
[[waveform-accuracy-requirements]] read backwards. **For the numerical-relativity floor of
`1e-4`, the crossover is at `rho = 100`.** Ground-based detections are below it. LISA's
massive black hole binaries are an order of magnitude above it, and Cosmic Explorer's
loudest events will be too.

## What is missing

1. **The bias, per parameter, per model.** The scaling above says bias grows as `rho`; it
   does not say how large it is for any particular model, and that depends on the direction
   of the model error in parameter space relative to the degeneracies.
2. **A way to tell model error from new physics.** Both appear as a residual. See
   [[testing-strategy-and-theory-requirements]], which is where this becomes fatal rather
   than merely inconvenient.
3. **A defensible way to marginalise.** See [[waveform-error-marginalization]].

## Possible routes

| Route | Cost |
|---|---|
| Reduce model error to `1e-7` | [[lisa-waveform-accuracy-gap]]: a factor of `1000` |
| Marginalise over model error | Loses measurement precision, by an amount nobody has quantified |
| Analyse only sources where the error is known | Discards the loudest events, which are the science |
| Disagreement between families as a veto | Bounds the error from below only, and correlated families will agree while both being wrong |

**The last row is the standard practice and it is the weakest of the four**, because two
models calibrated to the same simulations share their error.

## How you would know you succeeded

Injecting a signal drawn from a source of truth outside the model family, recovering it at
`rho = 1000`, and finding every parameter within its stated uncertainty. Nobody has an
external source of truth at that accuracy, which is why this is
[[lisa-waveform-accuracy-gap]] again.

## Epistemic status

That waveform systematics must not bias parameter estimation at high signal-to-noise
ratio, for sources up to `rho` of several thousand, is the white paper's
[**community-consensus**], and Cosmic Explorer's submission makes the corresponding
statement for ground-based instruments. **The `dtheta_sys/sigma ~ rho` scaling, the `40`
and `126`, and `rho_crossover ~ (1-M)^(-1/2)` with its value of `100` at the
numerical-relativity floor are derived here.**

## Sources

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. **Open access.**
Sec. 3.2.3.

Evans, M. *et al.* (2023). *Cosmic Explorer: A Submission to the NSF MPSAC ngGW
Subcommittee*. arXiv:2306.13745. **Open access.**
