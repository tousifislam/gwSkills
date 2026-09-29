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

A low residual identifies a model that fits, not the mechanism that produced the data.
For a ringdown fitted as a sum of damped sinusoids, the design-matrix condition number
`kappa` of the `(2,2,0)+(2,2,1)` pair grows by a factor of `21` between `t_0 = 0` and
`t_0 = 20 M`, and a fit to data with no overtone returns an overtone amplitude of about
`0.3` times the noise.

The same structure governs symbolic regression, template-bank fitting and every agentic
"discover the equation" workflow.

## The mechanism is conditioning, not statistics

Fitting a ringdown as `h(t) = SUM_n A_n exp(-i omega_n t)` with the frequencies fixed is a
**linear** least-squares problem for the amplitudes, with design matrix
`M[i,n] = exp(-i omega_n t_i)`. Everything below follows from the condition number of that
matrix, `kappa(M)`, which bounds how much a relative error in the data is amplified into
the recovered amplitudes.

Two modes that are close in frequency and different in damping make `M` nearly
singular, and better data do not remove the near-singularity.

## The overtone pair, and why the start time matters

Computed at a remnant spin `a = 0.69` with mode frequencies from `qnm`, over a window of
`50 M` beginning at `t_0`:

| `t_0` | `kappa` for `(2,2,0)+(2,2,1)` | `kappa` for `(2,2,0)+(3,3,0)` | ratio |
|---|---|---|---|
| `0` | `4.35` | `1.67` | `2.6` |
| `10 M` | `17.9` | `1.67` | `10.7` |
| `20 M` | `91.8` | `1.67` | `54.9` |
| `30 M` | `474` | `1.68` | `283` |

The overtone fit degrades by a factor of `21` between `t_0 = 0` and `t_0 = 20 M`, and
the harmonic fit does not degrade, changing by `1.00` over the same range.

The cause is the damping time, not the frequency. The overtone damps at
`tau = 4.07 M` against the fundamental's `12.32 M`, so by `t_0 = 20 M` the
overtone has decayed through five of its own damping times and there is almost nothing
left of it to constrain.

This quantifies the ringdown start-time problem.
[[excitation-factors]] records that fitted amplitudes depend on where the fit begins;
the table gives the size of the dependence and shows it is specific to
mode pairs that are close in frequency rather than a general property of ringdown fitting.

Checked in `scripts/check_non_uniqueness.py`: `check_the_damping_times`, `check_the_conditioning_table`, `check_the_overtone_degrades_and_the_harmonic_does_not`.

## A spurious amplitude is proportional to the noise

Fit a two-mode model to data containing only the fundamental. The recovered overtone
amplitude is not zero. Averaged over `200` noise realisations at each level:

| injected noise | mean recovered `|A_221|` | ratio |
|---|---|---|
| `1e-2` | `3.09e-3` | `0.31` |
| `1e-3` | `3.23e-4` | `0.32` |
| `1e-4` | `3.00e-5` | `0.30` |

A fit to data with no overtone returns an overtone amplitude of about `0.3` times
the noise level, at every noise level. A measured overtone amplitude is evidence of
an overtone only if it exceeds roughly a third of the noise, and quoting one without that
comparison states a fitting artefact as a measurement.

The residual can never rise. Adding a mode to a nested linear fit is adding a
column to `M`, so the residual is non-increasing by construction.
An improved fit from an added overtone is therefore guaranteed and carries no
information; this is [[quasinormal-mode-definition]]'s non-completeness result reached
from linear algebra rather than spectral theory.

Checked in `scripts/check_non_uniqueness.py`: `check_a_spurious_amplitude_tracks_the_noise`, `check_nested_fits_cannot_get_worse`.

## The worst case: a good fit with the wrong physics

Take a two-mode ringdown, `(2,2,0)` plus `0.7` of `(2,2,1)`, and fit it with a
**single** damped sinusoid of free frequency and damping. The best such fit has

```
residual        5.8e-2          reachable at signal-to-noise ratio about 17
frequency       0.52780         true 220 is 0.52822,  wrong by 0.08 %
damping rate    0.10896         true 220 is 0.08116,  wrong by 34 %
```

The wrong model recovers the frequency to better than a part in a thousand and the
damping time only to `34 %`. A remnant mass inferred from the frequency would be right;
a remnant spin inferred from the quality factor would be badly wrong; and the residual
gives no hint, because `5.8e-2` is an unremarkable fit at the signal-to-noise ratios
where ringdown analyses are performed.

Checked in `scripts/check_non_uniqueness.py`: `check_one_mode_mimics_two_with_the_damping_wrong`, `check_the_residual_is_unremarkable_at_realistic_loudness`.

## Inputs and output

Input: a set of basis functions and a data window. Output: amplitudes, plus a condition
number that says how much to believe them. The condition number is computable before
any data arrive, because it depends only on the basis and the window.

## Assumptions and domain of validity

The frequencies are held fixed, which makes the amplitude problem linear; a fit that also
varies the frequencies is worse conditioned, not better. The noise is taken white and
Gaussian, so the numbers above are the optimistic case. The windows are uniform in time
with `800` samples; the condition numbers are insensitive to the sample count and strongly
sensitive to the start time.

## Conventions

`kappa` is the ratio of largest to smallest singular value of the complex design matrix.
Times are in units of the remnant mass `M`; `qnm` returns dimensionless `M omega` with
`Im(omega) < 0` for a decaying mode, following
[[quasinormal-mode-definition]]. The residual quoted is the two-norm of the difference
divided by the two-norm of the data.

## Failure modes

1. **Reading an improved residual as a detection.** Nested fits improve by construction; the informative comparison is against a model with the same number of free parameters, not a smaller one.
2. **Quoting an overtone amplitude without the noise level.** Below about `0.3` times the noise it is what a fit returns from data containing no overtone at all.
3. **Fitting late and trusting the amplitudes.** At `t_0 = 20 M` the overtone pair is conditioned `55` times worse than a harmonic pair, and at `30 M` it is `283` times worse.
4. **Assuming a good fit constrains every parameter equally.** The single-mode fit above gets the frequency right to `0.08 %` and the damping wrong by `34 %`.
5. **Treating conditioning as a numerical detail.** Two modes close in frequency and different in damping are hard to separate for the same reason `skills/ideas/fundamental_physics/black_hole_spectroscopy_programme.md` derives that the overtone is `26` times harder to resolve than the harmonic.
6. **Carrying the conclusion to symbolic regression unchanged.** There the basis is not fixed and the search is non-linear, so non-uniqueness is worse; the linear case here is a lower bound on the problem.

## Boundary of this source

Non-uniqueness is established here for a fixed linear basis, with no remedy.
Bayesian model selection with an explicit parameter penalty, physically
motivated amplitude priors, and joint fits across events are all responses, and none is
evaluated here. The numbers are for one remnant spin and one window family; the scalings
are general and the values are not.

Whether the overtones are physically present in any real signal is an observational
question that `skills/negative_results/REGISTRY.md` records as an open null test rather
than a settled one.

## Source

Derived here. The mode frequencies were computed with `qnm` 0.4.4 at `a = 0.69`
(Stein, L. C., *JOSS* **4**, 1683), and the conditioning argument is standard numerical
linear algebra. The non-completeness result it complements is
[[quasinormal-mode-definition]], anchored on Berti, Cardoso & Starinets (2009),
arXiv:0905.2975. Open access.

The framing as a reusable negative result follows the internal gwSkills negative-result
field guide, Sec. 7.
