---
id: pulsar-timing-residuals-and-noise
title: The timing model absorbs the signal, and 13/3 comes from Peters
layer: 07_detection_and_inference
version: 0.1.0
maturity: provisional
primary_source: nanograv/pulsar_timing_school
source_equations: []
requires:
  - hellings-downs-correlation
  - circular-orbital-decay
used_by: []
checks:
  - scripts/check_pulsar_timing.py
---

## Purpose

A pulsar timing array does not measure strain. It measures **arrival times**, and
everything else is inference. This file records the generative model those arrival
times are fitted with, the reason that fit is dangerous, and where the background's
predicted spectral index comes from.

## The residual, and what has already been removed

Analysis is done not on times of arrival but on **residuals**:

```
dtau  =  tau_obs  -  tau_det( xi_est )
```

the difference between observed arrival times and a deterministic **timing model**
evaluated at estimated parameters: spin frequency and its derivative, astrometric
position, proper motion, parallax, and binary parameters where applicable.
Linearizing about `xi_est` gives a **design matrix** `M` whose columns are the timing
model basis functions, and the model is marginalized over.

**This is where the danger lives.** The timing model basis functions are themselves
slow functions of time: a quadratic in spin-down, an annual sinusoid from position and
parallax, a linear term from proper motion. **A gravitational-wave background is also
a slow function of time.** So the fit that removes the timing model **also removes
signal power**, at precisely the frequencies a PTA is most sensitive to.

**[verified]**: projecting a red timeseries orthogonally to a quadratic design matrix
removes most of its low-frequency power while leaving high frequencies intact.
**The marginalization is not optional and it is not free**; it is a frequency-dependent
filter applied before anything else, and every sensitivity statement must be made
after it.

## The noise budget

The residual is modelled as a sum:

| Component | Character |
|---|---|
| `tau_WN` | white noise, but **not** a single variance: per-observation errors, plus jitter and scaling factors |
| `tau_RN` | red noise, low-frequency and autoregressive, **intrinsic to the pulsar** |
| `tau_GW` | the background, red and **common** to all pulsars |

**Intrinsic red noise and a gravitational-wave background have the same character in
a single pulsar.** They are distinguished only by the angular correlation of
`hellings_downs_correlation.md`, which is why that file's distinction between a common
red process and a detection is the whole subject.

`SKAO` adds that many noise processes are **chromatic**, depending on radio frequency,
which is what allows dispersion-measure variations from the interstellar medium to be
separated from gravitational waves. **The gravitational-wave signal is achromatic.**

## The power law, and where 13/3 comes from

Red processes are modelled as power laws. In the teaching materials,

```
S(f)  =  ( A^2 yr^3 / (12 pi^2 T) ) ( f yr )^(-gamma) ,      gamma = 3 - 2 alpha
```

with `alpha` the strain spectral index, `h_c ~ f^alpha`. **For a background from
circular, gravitational-wave-driven massive black hole binaries, `alpha = -2/3` and
`gamma = 13/3`.** **[verified]** as an exact rational.

**That number is derivable from what layer 02 already has**, and the derivation is
short enough to be worth carrying **[verified]**:

1. Binaries spend `dt/df ~ f^(-11/3)` per frequency interval, from Peters' circular
   decay in `skills/knowledge/02_binary_dynamics/circular_orbital_decay.md`.
2. Each contributes `h ~ M_c^(5/3) f^(2/3) / d`.
3. So `h_c^2 ~ h^2 f (dN/df) ~ f^(4/3) f f^(-11/3) = f^(-4/3)`, giving
   `h_c ~ f^(-2/3)`.
4. Timing residuals integrate the strain twice, so `S ~ h_c^2 / f^3 ~ f^(-13/3)`.

**So `gamma = 13/3` is not a fitting convention. It is Peters' formula, observed in
the nanohertz band.** A measured index differing from `13/3` is evidence that the
population is not purely circular and gravitational-wave driven, which is exactly how
PTAs constrain environmental coupling and eccentricity in massive black hole binaries,
the question in
`skills/knowledge/08_black_hole_astrophysics/massive_black_hole_binaries.md`.

The `1/(12 pi^2)` prefactor is the same one appearing in
`stochastic_background_detection.md`'s `S_gw = (3 H_0^2/10 pi^2) f^-3 Omega_gw`;
**both are the standard conversion between a characteristic strain and a timing or
strain power spectral density.**

## Assumptions and domain of validity

1. **Linearized timing model.** Valid when the initial parameter estimates are close;
   otherwise the design matrix is not a good basis.
2. **Gaussian noise**, with the covariance structure `C = N + T B T^T`.
3. **A single power law** over the observing band. Real spectra may turn over at low
   frequency where binary environments dominate.
4. **`gamma = 13/3` assumes circular, gravitational-wave-driven binaries.**
   Eccentricity and environmental coupling both flatten the spectrum at low frequency.
5. **Achromaticity** distinguishes gravitational waves from dispersion-measure
   variations; a noise process that is achromatic by accident is not separable.
6. **A finite observing span `T`** sets the lowest accessible frequency `1/T`, and the
   power law is normalized against it.

## Failure modes

1. **Quoting a sensitivity without accounting for timing-model marginalization.** The
   fit removes low-frequency power before any search runs.
2. **Treating the timing model as a nuisance that can be fitted and forgotten.** It is
   a frequency-dependent filter on the signal.
3. **Reading intrinsic red noise as a background.** In one pulsar they are
   indistinguishable; only the angular correlation separates them.
4. **Treating white noise as one variance per pulsar.** It carries per-observation
   errors, jitter and scaling parameters.
5. **Assuming `gamma = 13/3` when fitting.** Fixing it discards the very information
   that constrains binary environments and eccentricity.
6. **Ignoring chromaticity.** Dispersion-measure variations are red and would
   otherwise be mistaken for signal.
7. **Extrapolating a single power law below `1/T`.** Nothing constrains it there.

## Boundary of this source

The teaching repository presents the generative model, the likelihood and the power
law as worked exercises. It does not derive the timing model itself, treat solar-wind
or dispersion-measure modelling quantitatively, cover the low-frequency spectral
turnover from binary environments, or address the computational cost of the full
covariance. `SKAO` describes the noise processes and the observing strategy without
reproducing the formalism. No current amplitude or index measurements are quoted here.

## Source

NANOGrav, `pulsar_timing_school`, https://github.com/nanograv/pulsar_timing_school,
`materials/pulsar_data_analysis/pulsar_timing_demo.ipynb` and
`materials/cit-busyweek/day2`, `day4`. The power-law spectral density is implemented
in `materials/cit-busyweek/day4/day4funcs.py`.

Shannon, R. M. *et al.* (2026). "The SKAO Pulsar Timing Array." arXiv:2607.03059v1.
**Open access.**

The `gamma = 13/3` derivation is assembled here from Peters' circular decay in
`skills/knowledge/02_binary_dynamics/`, not transcribed.
