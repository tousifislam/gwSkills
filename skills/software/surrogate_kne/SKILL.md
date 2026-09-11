---
name: surrogate_kne
description: >
  Ristic and Kedia's Gaussian process surrogates for Wollaeger and Korobkin kilonova
  radiative transfer, giving multiband light curves against time and viewing angle for four
  ejecta parameters under four wind morphologies. Load this before inferring ejecta
  properties from a kilonova, and note that the reported uncertainty is the fit uncertainty
  at a stored angle and time, not the model uncertainty.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [multimessenger]
package: surrogate_kne
mapped_against: "surrogate_kne at commit 9935024, 2023-06-01, read 2026-09-02"
repository: https://github.com/markoris/surrogate_kne
repository_access: public
pypi: none
documentation: none
related: [kilonovanet, gwsurrogate, RIFT, bilby, gwpy]
knowledge:
  - knowledge/11_multimessenger/kilonova_surrogates_and_the_ejecta_tension.md
  - knowledge/11_multimessenger/opacity_composition_and_the_kilonova_colour.md
  - knowledge/11_multimessenger/kilonova_timescales_and_the_opacity_split.md
  - knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md
---

# surrogate_kne

Gaussian process surrogates for kilonova light curves, developed by Marko Ristic and tuned
to reproduce `SuperNu` radiative transfer simulations by Ryan Wollaeger and Oleg Korobkin.
**Multiband output against time and viewing angle, assuming axisymmetry.**

Companion papers: Kedia, Ristic, O'Shaughnessy *et al.* (2023), *Phys. Rev. Research* **5**,
013168, arXiv:2211.04363; and Ristic, O'Shaughnessy *et al.* (2023), *Phys. Rev. Research*
**5**, 043106. Data also on Zenodo, record `7335961`.

`skills/knowledge/11_multimessenger/kilonova_surrogates_and_the_ejecta_tension.md` is the
knowledge file: these surrogates were built because **ejecta properties inferred from
kilonova light curves disagreed with those from the gravitational-wave signal and numerical
relativity**, and varying the wind morphology is how that disagreement was probed.

## Links

| | |
|---|---|
| Repository | https://github.com/markoris/surrogate_kne |
| PyPI | not on PyPI |
| Documentation | none; the four tutorial notebooks are it |

## Entry point

There is no installable package. `python/` holds three short modules and the notebooks
drive them:

| Notebook | Shows |
|---|---|
| `model_prediction_tutorial` | Multiband output at an arbitrary point, **with uncertainty bands** |
| `model_prediction_tutorial_modularized` | The same, refactored |
| `compare_training_data_tutorial` | Predictions against the underlying simulations |
| `compare_training_data_tutorial_magnitude` | The same in magnitudes rather than luminosity |
| `compare_training_data_tutorial_wavelength` | Prediction at a **new** broadband filter between the sampled ones |
| `time_angle_interpolation` | Interpolation in time and angle against neighbouring simulations |

## The four models are four assumptions, not four resolutions

```
surrogate_data/
  2021_Wollaeger_TorusPeanutWind1/
  2021_Wollaeger_TorusPeanutWind2/
  2021_Wollaeger_TorusSphericalWind1/
  2021_Wollaeger_TorusSphericalWind2/
```

**Torus-Peanut against Torus-Spherical is the wind outflow morphology; Wind1 against Wind2
is the outflow composition.** The dynamical ejecta component is held fixed across all four.
`skills/knowledge/11_multimessenger/opacity_composition_and_the_kilonova_colour.md` records
why composition sets colour, so these are not interchangeable and **choosing one is a
physics assumption that propagates straight into the inferred ejecta masses.**

## Conventions and traps

**The parameters are `(m_d, v_d, m_w, v_w)`**, dynamical ejecta mass and velocity and wind
mass and velocity, with the inspected model covering `m_d, m_w` in `[0.001, 0.1]` solar
masses and `v_d, v_w` in `[0.05, 0.3]` in units of `c`. **Outside that box the surrogate is
undefined, not merely inaccurate.**

**Each stored Gaussian process is fitted at one angle and one time.** The tree is
`surrogate_data/<model>/theta<NN>deg/t_<T>_days/`, with `6` angles (`0, 30, 45, 60, 75, 90`
degrees) and `264` time points, so **`6336` Gaussian processes across the four models**.

**This is the most important trap in the package.** The uncertainty band a Gaussian process
reports is the interpolation uncertainty **in the ejecta parameters and wavelength, at that
stored angle and time**. Interpolating across angle and time happens afterwards, in
`kn_interp_angle` and the `time_angle_interpolation` notebook. **That step contributes error
which is not in the band.** Quoting the band as the model uncertainty understates it.

**The Gaussian process input is five-dimensional, not four.** `model_X.dat` carries
`(m_d, v_d, m_w, v_w, wavelength)` and `450` distinct ejecta points times `9` wavelengths
gives `4050` training rows. **Wavelength is interpolated inside the Gaussian process**,
which is what makes `compare_training_data_tutorial_wavelength` able to predict a filter
between the sampled ones. Whether that is trustworthy at a new filter is exactly what that
notebook is for.

**Training density is `450^(1/4) = 4.61` points per ejecta dimension.**
`skills/knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md`
gives `2.85` for the largest waveform surrogate, so this is comparatively well sampled and
still sparse. **[verified]** that the ejecta sampling is space-filling rather than a product
grid: `229` distinct `m_d` values across `450` points.

**`off_sample_data/` is the validation set and it is the right thing to use.** Predictions
compared against simulations that were not in training is the only honest accuracy figure,
and the repository ships them. **Use it before trusting a corner of the box.**

**Models are stored as exported scikit-learn Gaussian processes**, `model_X.dat`,
`model_y.dat`, `model_alpha.dat` and `model.json`, written and read by
`save_sklearn_gp.py`. **The export is deliberate**: it avoids pickling, so the models load
across scikit-learn versions. `load_gp` reconstructs, `predict` evaluates.

**`lums_to_mags` handles the error conversion too**, and luminosity errors do not transform
linearly into magnitude errors. Use the provided function rather than converting by hand.

**Last commit 2023-06-01**, and the README's own top line points back at this repository as
"another link", suggesting it was assembled from more than one source. Treat the notebooks
as the specification.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `9935024`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): run
`model_prediction_tutorial` first, then read `python/kn_interp_angle.py`, because angle
interpolation is where the uncertainty accounting stops.

A good probe: predict a light curve at an `off_sample_data` point and compare the residual
against the Gaussian process uncertainty band. **If the residual routinely exceeds the band,
the band is measuring the wrong thing**, which is what the angle and time interpolation
outside the Gaussian process would produce.
