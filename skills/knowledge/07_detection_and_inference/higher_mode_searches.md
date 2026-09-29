---
id: higher-mode-searches
title: Extrinsic parameters do not belong in a template bank
layer: 07_detection_and_inference
version: 0.1.0
maturity: provisional
primary_source: arXiv:2310.15233
source_equations: []
requires:
  - matched-filtering-optimality
  - detection-thresholds-and-coincidence
used_by:
  - search-pipeline-architecture
checks:
  - scripts/check_higher_modes.py
---

## Purpose

Nearly every template-based search uses only the `(2,2)` mode, losing sensitivity at
edge-on inclinations, asymmetric mass ratios and high total mass. Adding
`(iota, phi0)` to the bank costs about `100x`; filtering the `(2,2)`, `(3,3)` and
`(4,4)` modes separately costs `3x`, provided the ranking statistic triggers only on
physically allowed mode ratios.

## Core equations

An aligned-spin `(2,2)` bank samples four intrinsic parameters,
`[m1, m2, s1z, s2z]`. A bank whose templates are combinations of harmonics must
also sample inclination and reference phase, because those set how the modes add:

```
[ m1, m2, s1z, s2z, iota, phi0 ]              6 dimensions
```

Template count grows as `(1/delta)^D`, so two extra dimensions cost about `100x`,
`WB` Sec. I, which is `~10x` per dimension at typical spacing. The
matched-filtering cost rises by the same factor.

But `(iota, phi0)` are **extrinsic**. They leave the mode waveforms untouched and
only set coefficients:

```
h(iota, phi0)  =  sum_(l,m)  Y^(-2)_(l m)(iota, phi0)  h_(l m)
```

and the noise-weighted inner product is linear in the template, so

```
( d | h(iota, phi0) )  =  sum_(l,m)  Y^(-2)_(l m)(iota, phi0)  ( d | h_(l m) )
```

to machine precision over random orientations, using spin-weighted
harmonics whose orthonormality is checked first.

Checked in `scripts/check_higher_modes.py`: `check_dimensional_cost_scaling`, `check_harmonics_are_orthonormal`, `check_filtering_modes_separately_is_exact`.

## Inputs and output

**Input**: the whitened data stream, a bank over the four intrinsic parameters, and
normalized `(2,2)`, `(3,3)`, `(4,4)` waveforms stored at each bank point.
**Output**: three signal-to-noise timeseries per template, combined afterwards over
`(iota, phi0)`.

## The saving, and where it comes from

Filtering the modes separately loses nothing. `WB` stores the three normalized
modes at each 4D point and filters each against the data. The cost is `3x`, not
`100x`, a saving of `33x`, and the combination over
`(iota, phi0)` happens on the three timeseries, cheaply. The two-dimensional bank
expansion becomes a three-fold linear-algebra cost because the extra dimensions are
extrinsic.

Checked in `scripts/check_higher_modes.py`: `check_mode_by_mode_saving`.

## The constraint that makes it work

The coefficients trace a low-dimensional family: `(iota, phi0)` is
two-parameter, and the phase drops out of the mode *magnitudes*, so the achievable
amplitude ratios depend on `iota` alone. The three complex mode signal-to-noise
values live in a much larger space, so a generic triple corresponds to no physical
source: random unit triples sit far off the curve.

The ranking statistic therefore cannot add the three in quadrature. `WP` builds
statistics that trigger only on physically allowed combinations. Without that, noise
gains three degrees of freedom instead of one: a fixed threshold then
admits more than ten times the background, and restoring the false-alarm rate costs
extra threshold.

A higher-mode search that inflates the background more than the signal is a net
loss; `WP` names this as why naive higher-mode searches can underperform
`(2,2)`-only ones.

Checked in `scripts/check_higher_modes.py`: `check_physical_mode_ratios_are_a_measure_zero_surface`, `check_quadrature_sum_would_inflate_the_background`.

## How much higher modes actually matter

The suppression is a power law, not a fixed factor:

```
(3,3)/(2,2)  ~  1.449 iota           (4,4)/(2,2)  ~  1.775 iota^2
```

near face-on, so the `(3,3)` is down by `~700` at a milliradian but only `~7` at a
tenth of a radian, and the ratios grow by three orders of magnitude out to edge-on.
"Negligible face-on" depends on how face-on.

`WB` also bounds the return: the sensitive volume for asymmetric mass
ratios is much smaller than for equal-mass systems, so few extra events are expected.
The argument is that detecting even a few systems with `q <~ 1/5` constrains
formation channels, the question in
`skills/knowledge/08_black_hole_astrophysics/formation_channels.md`. This is a targeted
search, not a general sensitivity increase.

Checked in `scripts/check_higher_modes.py`: `check_mode_suppression_scales_as_a_power_of_inclination`, `check_higher_modes_matter_at_large_inclination`.

## Conventions

Only `m = +l` harmonic coefficients are compared in the checks; the observed strain
also carries `m = -l` terms, which does not affect the scalings asserted. Modes are
stored normalized, so relative amplitudes belong to the combination step and not
the bank.

## Failure modes

1. **Quoting `100x` as the unavoidable cost of higher modes.** It is the cost of the naive parametrization.
2. **Adding mode signal-to-noise values in quadrature.** Unconstrained combination inflates the background; only physically allowed ratios may be triggered on.
3. **Assuming more template degrees of freedom means more sensitivity.** They also mean more background, and the net can be negative.
4. **Storing unnormalized modes.** The relative amplitudes are orientation dependent.
5. **Sampling `(iota, phi0)` in an intrinsic bank.** They are extrinsic; that is the entire saving.
6. **Using a `(2,2)`-only background for a higher-mode search.** The background is template dependent and the mode combination changes it.
7. **Expecting higher modes to help face-on equal-mass systems.** They are suppressed as `iota` and `iota^2`.

## Boundary of this source

`WB` and `WP` give the bank construction and the pipeline. Not used here: the
marginalization algorithm over `(iota, phi0)`, described in a companion paper; the
empirical template-dependent background model, which makes the search
net-positive; band eraser; and the machine-learning components of `WB`, which
generate `(3,3)` and `(4,4)` from a given `(2,2)` and compress `(2,2)` geometric
banks. Precession and eccentricity, which `WP` names as the natural extensions of the
same idea, are outside both.

## Source

`WB`: Wadekar, D., Venumadhav, T., Mehta, A. K., Roulet, J., Olsen, S., Zackay, B.
*et al.* (2024). "New approach to template banks of gravitational waves with higher
harmonics." *Phys. Rev. D* **110**, 084035. arXiv:2310.15233v2. Open access.

`WP`: Wadekar, D., Venumadhav, T., Roulet, J., Mehta, A. K., Zackay, B. *et al.*
(2024). "New search pipeline for gravitational waves with higher-order modes using
mode-by-mode filtering." *Phys. Rev. D* **110**, 044063. arXiv:2405.17400v2.
Open access. Implementation: `https://github.com/JayWadekar/gwIAS-HM`.
