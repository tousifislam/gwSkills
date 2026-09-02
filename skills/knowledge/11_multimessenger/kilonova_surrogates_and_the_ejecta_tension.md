---
id: kilonova-surrogates-and-the-ejecta-tension
title: A free blue component always improves the fit, which is why the ejecta tension needed better simulations rather than more parameters
layer: 11_multimessenger
version: 0.1.0
maturity: provisional
primary_source: arXiv:2211.04363
secondary_sources: ["arXiv:2204.00285", "10.1103/PhysRevResearch.5.043106"]
source_equations: []
requires:
  - opacity-composition-and-the-kilonova-colour
  - kilonova-timescales-and-the-opacity-split
  - inverse-problems-and-non-uniqueness
  - the-parametric-fit-is-the-remaining-free-choice
used_by: []
checks:
  - scripts/check_kilonova_surrogates.py
---

## Purpose

`opacity_composition_and_the_kilonova_colour.md` and
`kilonova_timescales_and_the_opacity_split.md` establish the physics: a lanthanide-rich
component is red and slow, a lanthanide-free one is blue and fast, and the two are one
formula at two opacities. **Fitting that picture to an observed kilonova is a separate
problem**, and it is where layer 03's surrogate machinery meets layer 11's physics. This
file is about what that fit can and cannot establish.

## Why a surrogate is needed at all

Radiative transfer simulations of kilonova spectra are expensive, and parameter estimation
needs millions of evaluations. **This is the same problem, with the same solution, as
`empirical_interpolation_and_reduced_order_quadrature.md` describes for waveforms**: build a
model that reproduces the simulations and can be sampled.

Two architectures are in use, and they are the same pair that
`surrogates_for_exotic_compact_objects.md` distinguishes:

| Approach | Code | Structure |
|---|---|---|
| **Gaussian process** | `surrogate_kne` | One GP per viewing angle and time, interpolating the ejecta parameters and wavelength |
| **Conditional variational autoencoder** | `KilonovaNet` | One neural network from parameters to a whole spectrum |

**The Gaussian process choice is the one `the_parametric_fit_is_the_remaining_free_choice.md`
records as sufficient**, where an automated search over roughly a hundred regression models
found Gaussian process regression with radial basis kernels adequate for waveform
surrogates. The same answer appears here independently.

## The training density is better than the waveform case

**[verified]** from the shipped surrogate data. One `surrogate_kne` model carries `450`
distinct four-parameter ejecta points, in `(m_d, v_d, m_w, v_w)`, each evaluated at `9`
broadband wavelengths, giving `4050` Gaussian process training rows:

```
450 ^ (1/4)  =  4.61 points per ejecta dimension
```

against `1528^(1/7) = 2.85` for `NRSur7dq4` in
`the_dimensionality_wall_in_surrogate_training.md`. **Kilonova surrogates are less
dimensionally starved than binary black hole ones**, because four parameters is a much
smaller space than seven, not because more simulations were run.

**[verified]** that the sampling is space-filling rather than gridded: `m_d` takes `229`
distinct values across `450` points, so it is nearly one value per point. **A product grid
at this density would give four or five values per axis.** At `4.61` points per dimension a
product grid would waste most of them, and the data shows the design avoided that.

## What the surrogate does not interpolate

**Viewing angle and time are handled by storing separate models, not by interpolating
jointly.** `surrogate_kne` ships `6` angles and `264` time points for each of `4` ejecta
morphologies, which is **`6336` stored Gaussian processes**, with interpolation across angle
and time applied afterwards.

**That is a modelling choice with a cost.** The uncertainty a Gaussian process reports is
the uncertainty of the fit *at its own angle and time*, and it does not include the error of
the interpolation between them. **The reported error bands are therefore not the model
error**, which is the same distinction `the_parametric_fit_is_the_remaining_free_choice.md`
draws between fit residual and waveform error.

## The tension the surrogates were built to address

**Ejecta properties inferred from kilonova light curves have been in tension with those
computed from the gravitational-wave signal and numerical relativity.** `K23` states this
as the motivation for building a broader family of surrogates, varying the assumed wind
outflow morphology and composition while holding the dynamical ejecta component fixed.

The result is careful and worth quoting in shape rather than in number: the surrogates
**help alleviate the discrepancy** while **illustrating the impact of systematic modelling
uncertainties**, and the paper urges further investigation rather than declaring the tension
resolved.

**The reading is that part of the tension was never a physical disagreement.** Two
morphology assumptions that fit the same data equally well but return different ejecta
masses mean the ejecta mass was never as well measured as its error bar suggested.

## The free blue component, and why a better fit proves nothing

`R23` examines the effect of adding a **phenomenological blue component** when fitting
AT2017gfo spectra. **"Phenomenological" means it is fitted, not simulated**, and that
changes what an improved fit is worth.

`inverse_problems_and_non_uniqueness.md` derives the general result for ringdown overtones:
**adding a component to a nested fit cannot make the residual rise.** A kilonova spectral
fit with an added blue component has exactly that structure.

**[verified]** by construction, on data containing **no** blue component at all:

| quantity | value |
|---|---|
| mean `delta chi^2` from `2` free blue parameters | **`1.99`** |
| theoretical expectation | `p = 2` |
| `delta chi^2` ever negative | **never** |
| `95th` percentile from noise alone | `5.9` |
| `99th` percentile from noise alone | `8.8` |

**A spurious blue component buys `delta chi^2 = 2` on average and reaches `6` five percent
of the time, with no blue emission present.** So an improved fit is the expected behaviour
of adding parameters, not evidence that the component is physical. **The question a
phenomenological component must answer is whether it improves the fit by more than free
parameters do for free**, and that threshold is a calculation, not an impression.

**This is the same trap as the ringdown overtone**, which
`skills/pitfalls/ringdown/good_qnm_fit_not_qnm_detection.md` records, appearing in a
different layer with different physics and identical structure.

## Assumptions and domain of validity

1. **The simulations are axisymmetric and two-dimensional.** The surrogates inherit that,
   and no asymmetric morphology is representable regardless of how well the surrogate
   interpolates.
2. **The dynamical ejecta component is held fixed** in `K23`'s family, so the exploration is
   of wind morphology and composition only.
3. **`450` points in four dimensions is `4.61` per dimension**, better than the waveform
   case and still sparse. The corners of the ejecta box are as under-sampled as ever, and
   `skills/pitfalls/surrogate_modeling/mean_error_hides_worst_case.md` applies unchanged.
4. **`KilonovaNet` is trained on three published model sets**, Bulla's BNS and BHNS grids
   and Kasen's BNS grid. **A surrogate cannot be more right than the radiative transfer it
   was trained on**, and those grids differ from each other.
5. **The `delta chi^2` figures above are for two added linear parameters** on Gaussian
   errors. A real blue component is nonlinear in its parameters and correlated across
   wavelength, which makes the effective count and the threshold larger, not smaller.
6. **Nothing here says the blue component is absent.** Layer 11 gives independent physical
   reasons to expect one. The statement is only that fit improvement alone does not
   establish it.

## Failure modes

1. **Reading an improved fit from an added component as detection of that component.** It
   cannot get worse, and it improves by about the number of parameters added.
2. **Quoting a Gaussian process error band as the model uncertainty.** It excludes the
   interpolation across angle and time, which is done outside the Gaussian process.
3. **Treating the ejecta-property tension as purely physical.** Part of it is morphology
   assumption, which is what varying the morphology demonstrated.
4. **Comparing ejecta masses from surrogates trained on different simulation sets** as
   though they were the same measurement.
5. **Using a surrogate outside its ejecta box**, `m_d` and `m_w` in `[0.001, 0.1]` and
   `v_d`, `v_w` in `[0.05, 0.3]` for the model inspected here.
6. **Assuming an axisymmetric surrogate can represent an asymmetric outflow.**
7. **Forgetting that viewing angle is inferred jointly.**
   `the_distance_inclination_degeneracy_and_alert_vetting.md` records the degeneracy that
   makes it hard, and the kilonova angle and the gravitational-wave inclination are the
   same angle.
8. **Reading "alleviates the tension" as "resolves the tension".** `K23` explicitly does
   not claim that.

## Boundary of this source

This file takes the surrogate family, the motivating tension and the AT2017gfo parameter
estimation from `K23`; the blue-component question from `R23`; and the autoencoder
architecture from `L22`. Not used: the radiative transfer physics of the underlying
simulations, the detailed AT2017gfo posteriors, the r-process abundance-pattern constraint,
and the network training procedure.

## Source

`K23`: Kedia, A., Ristic, M., O'Shaughnessy, R., Yelikar, A. B., Wollaeger, R. T. *et al.*
(2023). "Surrogate light curve models for kilonovae with comprehensive wind ejecta outflows
and parameter estimation for AT2017gfo." *Physical Review Research* **5**, 013168.
arXiv:2211.04363v2. **Open access.**

`R23`: Ristic, M., O'Shaughnessy, R., Villar, V. A., Wollaeger, R. T., Korobkin, O.,
Fryer, C. L., Fontes, C. J. and Kedia, A. (2023). "Interpolated kilonova spectra models:
Examining the effects of a phenomenological, blue component in the fitting of AT2017gfo
spectra." *Physical Review Research* **5**, 043106. **Open access.**

`L22`: Lukosiute, K., Raaijmakers, G., Doctor, Z., Soares-Santos, M. and Nord, B. (2022).
"KilonovaNet: Surrogate Models of Kilonova Spectra with Conditional Variational
Autoencoders." *MNRAS* **516**, 1137. arXiv:2204.00285v1. **Open access preprint.**

The nested-fit result is
`skills/knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md`,
derived there independently.

Software: `skills/software/surrogate_kne/` and `skills/software/kilonovanet/` map the two
codes.
