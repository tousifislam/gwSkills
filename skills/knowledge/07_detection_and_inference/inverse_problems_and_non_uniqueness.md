---
id: inverse-problems-and-non-uniqueness
title: A fit that is good is not a decomposition that is right, and the overtone pair proves it
layer: 07_detection_and_inference
version: 0.1.0
maturity: provisional
primary_source: derived; conditioning from standard numerical linear algebra, mode frequencies computed with qnm
source_equations: []
requires:
  - quasinormal-mode-definition
  - kerr-qnm-spectrum
  - excitation-factors
  - bayesian-parameter-estimation-and-the-fisher-matrix
  - matched-filtering-optimality
used_by:
  - kilonova-surrogates-and-the-ejecta-tension
checks: scripts/check_non_uniqueness.py
---

## Purpose

**A low residual identifies a model that fits. It does not identify the mechanism that
produced the data.** That sentence is easy to agree with and hard to act on, so this file
makes it quantitative on the case where it bites hardest in this field: fitting a sum of
damped sinusoids to a ringdown.

The same structure governs symbolic regression, template-bank fitting and every agentic
"discover the equation" workflow, which is why it sits in the inference layer rather than
with black holes.

## The mechanism is conditioning, not statistics

Fitting a ringdown as `h(t) = SUM_n A_n exp(-i omega_n t)` with the frequencies fixed is a
**linear** least-squares problem for the amplitudes, with design matrix
`M[i,n] = exp(-i omega_n t_i)`. Everything below follows from the condition number of that
matrix, `kappa(M)`, which bounds how much a relative error in the data is amplified into
the recovered amplitudes.

**Two modes that are close in frequency and different in damping make `M` nearly
singular**, and the near-singularity is not fixed by better data.

## The overtone pair, and why the start time matters

Computed at a remnant spin `a = 0.69` with mode frequencies from `qnm`, over a window of
`50 M` beginning at `t_0`: **[verified]**

| `t_0` | `kappa` for `(2,2,0)+(2,2,1)` | `kappa` for `(2,2,0)+(3,3,0)` | ratio |
|---|---|---|---|
| `0` | `4.35` | `1.67` | `2.6` |
| `10 M` | `17.9` | `1.67` | `10.7` |
| `20 M` | **`91.8`** | `1.67` | `54.9` |
| `30 M` | `474` | `1.68` | `283` |

**The overtone fit degrades by a factor of `21` between `t_0 = 0` and `t_0 = 20 M`, and
the harmonic fit does not degrade at all**, changing by `1.00` over the same range
**[verified]**.

The reason is a damping time, not a frequency. The overtone damps at
`tau = 4.07 M` against the fundamental's `12.32 M` **[verified]**, so by `t_0 = 20 M` the
overtone has decayed through five of its own damping times and there is almost nothing
left of it to constrain. **The fit is then asking the data a question the data can no
longer answer, and it returns an answer anyway.**

**This is the quantitative content of the ringdown start-time problem.**
[[excitation-factors]] records that fitted amplitudes depend on where the fit begins;
the table above says by how much and why, and it says that the dependence is specific to
mode pairs that are close in frequency rather than a general property of ringdown fitting.

## A spurious amplitude is proportional to the noise

Fit a two-mode model to data containing **only** the fundamental. The recovered overtone
amplitude is not zero. Averaged over `200` noise realisations at each level:
**[verified]**

| injected noise | mean recovered `|A_221|` | ratio |
|---|---|---|
| `1e-2` | `3.09e-3` | `0.31` |
| `1e-3` | `3.23e-4` | `0.32` |
| `1e-4` | `3.00e-5` | `0.30` |

**A fit to data with no overtone in it returns an overtone amplitude of about `0.3` times
the noise level, at every noise level.** So a measured overtone amplitude is evidence of
an overtone only if it exceeds roughly a third of the noise, and quoting one without that
comparison states a fitting artefact as a measurement.

**And the residual can never rise.** Adding a mode to a nested linear fit is adding a
column to `M`, so the residual is non-increasing by construction **[verified]**.
**An improved fit from an added overtone is therefore guaranteed and carries no
information**, which is [[quasinormal-mode-definition]]'s non-completeness result arriving
from the direction of linear algebra rather than of spectral theory.

## The worst case: a good fit with the wrong physics

Take a genuine two-mode ringdown, `(2,2,0)` plus `0.7` of `(2,2,1)`, and fit it with a
**single** damped sinusoid of free frequency and damping. The best such fit has
**[verified]**

```
residual        5.8e-2          reachable at signal-to-noise ratio about 17
frequency       0.52780         true 220 is 0.52822,  wrong by 0.08 %
damping rate    0.10896         true 220 is 0.08116,  wrong by 34 %
```

**The wrong model recovers the frequency to better than a part in a thousand and the
damping time to `34 %`.** That asymmetry is the whole lesson. A remnant mass inferred from
the frequency would be right; a remnant spin inferred from the quality factor would be
badly wrong; and **the residual gives no hint**, because `5.8e-2` is an unremarkable fit
at the signal-to-noise ratios where ringdown analyses are actually performed.

## Inputs and output

Input: a set of basis functions and a data window. Output: amplitudes, plus a condition
number that says how much to believe them. **The condition number is computable before
any data arrive**, because it depends only on the basis and the window, which makes it a
design tool rather than a diagnostic.

## Assumptions and domain of validity

The frequencies are held fixed, which makes the amplitude problem linear; a fit that also
varies the frequencies is worse conditioned, not better. The noise is taken white and
Gaussian, so the numbers above are the optimistic case. The windows are uniform in time
with `800` samples; the condition numbers are insensitive to the sample count and strongly
sensitive to the start time, which is the point.

## Conventions

`kappa` is the ratio of largest to smallest singular value of the complex design matrix.
Times are in units of the remnant mass `M`; `qnm` returns dimensionless `M omega` with
`Im(omega) < 0` for a decaying mode, following
[[quasinormal-mode-definition]]. The residual quoted is the two-norm of the difference
divided by the two-norm of the data.

## Failure modes

1. **Reading an improved residual as a detection.** Nested fits improve by construction.
   The comparison that carries information is against a model with the same number of free
   parameters, not against a smaller one.
2. **Quoting an overtone amplitude without the noise level.** Below about `0.3` times the
   noise it is what a fit returns from data containing no overtone at all.
3. **Fitting late and trusting the amplitudes.** At `t_0 = 20 M` the overtone pair is
   conditioned `55` times worse than a harmonic pair, and at `30 M` it is `283` times
   worse.
4. **Assuming a good fit constrains every parameter equally.** The single-mode fit above
   gets the frequency right to `0.08 %` and the damping wrong by `34 %`, so which
   parameter you read off decides whether you are right.
5. **Treating conditioning as a numerical detail.** It is the physics: two modes close in
   frequency and different in damping are hard to separate for the same reason
   `skills/ideas/fundamental_physics/black_hole_spectroscopy_programme.md` derives that
   the overtone is `26` times harder to resolve than the harmonic.
6. **Carrying the conclusion to symbolic regression unchanged.** There the basis is not
   fixed and the search is non-linear, so non-uniqueness is worse, not better; the linear
   case here is a lower bound on the problem.

## Boundary of this source

**This file establishes non-uniqueness for a fixed linear basis and says nothing about
how to fix it.** Bayesian model selection with an explicit parameter penalty, physically
motivated amplitude priors, and joint fits across events are all responses, and none is
evaluated here. The numbers are for one remnant spin and one window family; the scalings
are general and the values are not.

It also does not address whether the overtones are physically present in any real signal,
which is an observational question that
`skills/negative_results/REGISTRY.md` records as an open null test rather than a settled
one.

## Source

Derived here. The mode frequencies were computed with `qnm` 0.4.4 at `a = 0.69`
(Stein, L. C., *JOSS* **4**, 1683), and the conditioning argument is standard numerical
linear algebra. The non-completeness result it complements is
[[quasinormal-mode-definition]], anchored on Berti, Cardoso & Starinets (2009),
arXiv:0905.2975. **Open access.**

The framing as a reusable negative result, rather than as a remark about ringdowns, comes
from the internal gwSkills negative-result field guide, Sec. 7, which named
inverse-problem non-uniqueness as a gap this repository did not cover.
