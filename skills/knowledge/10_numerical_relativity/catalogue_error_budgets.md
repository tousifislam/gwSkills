---
id: catalogue-error-budgets
title: Three catalogues, three numerical methods, three error structures
layer: 10_numerical_relativity
version: 0.1.0
maturity: provisional
primary_source: arXiv:1904.04831
source_equations: []
requires:
  - waveform-extraction-and-the-error-budget
  - initial-data-and-junk-radiation
used_by: []
checks:
  - scripts/check_catalogues.py
---

## Purpose

`waveform_extraction_and_the_error_budget.md` gives the **structure** of numerical
error and deliberately quotes no magnitudes. **This file quotes them**, from the
catalogue papers themselves, because a user comparing a model against numerical
relativity needs to know what the reference's own uncertainty is.

The headline is not a number. **It is that the three public catalogues use different
numerical methods, so their errors are not the same kind of thing.**

## The three, side by side

| | **SXS** | **RIT** | **MAYA** |
|---|---|---|---|
| code | SpEC | LazEv | Maya, an Einstein Toolkit fork |
| method | **spectral** | finite differencing | finite differencing |
| infrastructure | own | Cactus / Carpet | Cactus / Carpet |
| convergence | **exponential** | ~4th order | **measured 2.12 to 2.94** |
| simulations | 2018 | 1881 | second catalogue |

**Spectral methods converge exponentially; finite differencing converges at the
scheme's order.** **[verified]** as a qualitative difference: at any refinement factor
an exponential scheme eventually beats a polynomial one by an unbounded margin.

**So "numerical relativity error" is not one quantity.** A statement calibrated on SXS
accuracy does not transfer to a finite-differencing catalogue, and the difference is
in the method rather than in the effort.

## SXS

From `Boyle`, for 2018 configurations, 1426 spin-precessing, mass ratios 1 to 10 and
spins to 0.998:

| Quantity | Uncertainty |
|---|---|
| **truncation error, as a waveform mismatch** | **`~1e-4`** |
| remnant mass | **0.03%** (90th percentile) |
| remnant spin | **0.1%** (90th percentile) |

**Spin is quoted about three times less precisely than mass** **[verified]**, which is
the usual ordering: the remnant spin is harder to measure from a horizon than the mass.

`Boyle` notes the remnant figures are **about an order of magnitude better than
analytical models** for remnant properties, which is the quantitative justification
for `skills/knowledge/04_black_holes/final_mass_and_spin.md` fitting numerical relativity
rather than the reverse.

Waveform length: median **39 cycles** of the `(2,2)` mode, from **7.0** to **351.3**.
**[verified]** as a range spanning a factor of 50, which matters because a short
waveform cannot be hybridized as far down in frequency.

`Boyle` is explicit that applications **should use the waveforms extrapolated to future
null infinity**, the `waveform_extraction_and_the_error_budget.md` distinction, and
that gauge effects remain even after extrapolation.

## The trap this creates

**`1e-4` is below the default mismatch floor of the standard tool.**

`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md` establishes that
`pycbc.filter.match` has a discrete time-grid floor of about `1.7e-3` at default
settings. **[verified]**: that floor is **17 times larger** than the SXS truncation
error it would be used to measure.

**So a mismatch computed against SXS at default settings cannot see the catalogue's
own numerical error at all**, it is measuring the time grid. Sub-sample interpolation
lowers the floor to `~2.3e-5`, which is below `1e-4` and can resolve it.

**[verified]** further: the indistinguishability criterion `mismatch < 1/(2 rho^2)`
reaches `1e-4` at `rho = 71`. **Below that signal-to-noise, SXS truncation error is
irrelevant; above it, the catalogue is the limiting factor rather than the model being
tested.**

## RIT

From `Healy & Lousto`, 1881 simulations including 446 precessing, mass ratios to
`1/128`, spins to 0.95, and **824 eccentric**:

| Quantity | Uncertainty |
|---|---|
| horizon quantities (remnant mass, spin) | fourth-order convergent |
| **radiatively computed quantities** (recoil velocity, peak luminosity) | **typical error 5%** |

**That gap is the point.** Horizon-evaluated quantities are local and clean; quantities
obtained from the radiation must survive extraction, and their error is two orders of
magnitude larger. **[verified]** as a contrast: 5% against SXS's 0.03% remnant mass is a
factor of 170.

**Waveforms are extrapolated to future null infinity and corrected for centre-of-mass
drift**, the same two corrections SXS applies.

`Healy & Lousto` also report direct comparison against SXS, finding "excellent
agreement, convergence towards each others results and matching of individual modes up
to `l = 5`." **That cross-catalogue agreement is worth more than either catalogue's
internal error estimate**, for the reason
`the_2005_breakthrough.md` gives about independent methods.

## MAYA

From `Ferguson`, filling gaps deliberately: 55 high mass ratio (`q >= 4`), 48
precessing, 92 eccentric, seven both.

**Measured convergence order: 2.12 to 2.94.** Not assumed, measured, and **it is not
the formal order of the scheme**, which is the honest way to report a
finite-differencing code.

And a systematic that is easy to miss: `Ferguson` finds that **windowing and tapering
choices change mismatches by up to `~1e-3`**.

**[verified]**: that is **ten times** SXS's truncation error. **The convention used to
compute a mismatch dominates the numerical error of the waveform being compared.**
`mismatch_in_practice.md` makes the same point for `f_low` and the power spectral
density; here it appears as the tapering window.

MAYA quotes mismatches at `M_total = 100 M_sun` from `30 Hz`, **stated, as they must
be**, since a mismatch without its band is not a number.

## How to use this

1. **Check the extraction method before comparing across catalogues.** All three
   extrapolate to null infinity, but the underlying convergence differs.
2. **Use sub-sample interpolation** for any mismatch near `1e-4`.
3. **Quote the band and window.** They move the answer by more than the numerical
   error does.
4. **Distinguish horizon from radiative quantities.** RIT's 5% on recoil is not a
   defect; it is a different measurement.
5. **Above `rho ~ 70` the catalogue is your error floor**, not the model.

## Assumptions and domain of validity

1. **These are the numbers each collaboration reports for the release cited.** Later
   releases differ, and per-simulation errors vary widely about the quoted typical
   values.
2. **"Typical" and "90th percentile" are distribution statements.** Individual
   simulations, especially at high spin or extreme mass ratio, are worse.
3. **The SXS `1e-4` is a truncation mismatch**, which is the convergence term only. The
   other three sources in `waveform_extraction_and_the_error_budget.md` are additional.
4. **Convergence orders are measured over a specific refinement range** and need not
   hold outside it.
5. **Eccentric and precessing configurations are generally less well resolved** than
   quasi-circular non-precessing ones in every catalogue.

## Failure modes

1. **Quoting "numerical relativity error" as one number.** Three methods, three error
   structures.
2. **Measuring a `1e-4` mismatch at default `match` settings.** The floor is `1.7e-3`.
3. **Comparing catalogues without matching the mismatch convention.** Tapering alone
   moves it by `1e-3`.
4. **Treating RIT's 5% recoil error as a general accuracy claim.** It applies to
   radiative quantities; horizon quantities are far better.
5. **Assuming a formal convergence order.** MAYA measures 2.12 to 2.94 for a scheme
   whose formal order is higher.
6. **Using raw rather than extrapolated waveforms.** `Boyle` says explicitly not to.
7. **Ignoring the catalogue error floor at high signal-to-noise.** Above `rho ~ 70` it
   dominates the comparison.
8. **Assuming a short waveform can be hybridized like a long one.** The catalogue
   spans 7 to 351 cycles.

## Boundary of this source

These are the error summaries the catalogue papers state, not independent
verification. Not used: the simulation tables, parameter coverage plots, the specific
convergence studies in the cited appendices, remnant fitting formulae, or the
applications each paper presents. Per-simulation metadata, which is what an actual
comparison needs, lives in the catalogues themselves.

## Source

Boyle, M. *et al.* (SXS Collaboration) (2019). "The SXS Collaboration catalog of binary
black hole simulations." *Class. Quantum Grav.* **36**, 195006. arXiv:1904.04831v2.
**Open access.** https://www.black-holes.org/waveforms

Healy, J. and Lousto, C. O. (2022). "Fourth RIT binary black hole simulations catalog:
Extension to eccentric orbits." *Phys. Rev. D* **105**, 124010. arXiv:2202.00018.
**Open access.** http://ccrg.rit.edu/~RITCatalog

Ferguson, D. *et al.* (2023). "Second MAYA Catalog of Binary Black Hole Numerical
Relativity Waveforms." arXiv:2309.00262. **Open access.**
