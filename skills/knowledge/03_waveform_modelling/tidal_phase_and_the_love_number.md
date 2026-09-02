---
id: tidal-phase-and-the-love-number
title: A 5PN effect is measurable because its coefficient is eight thousand times natural size
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Abac et al. (2024), arXiv:2311.07456; Colleoni et al. (2025), arXiv:2311.15978
source_equations: []
requires:
  - phenomenological-construction
  - tov-equation-and-maximum-masses
used_by: []
checks:
  - scripts/check_tidal.py
---

## Purpose

Tidal effects enter the inspiral phase at **fifth post-Newtonian order relative to the
leading term**, which by the ordinary logic of the post-Newtonian expansion should put
them far below anything measurable. They are measured. **The resolution is a number, and
this file computes it.**

`skills/knowledge/04_black_holes/vanishing_tidal_love_numbers.md` establishes that a black hole
has zero Love number, which is what makes the tidal term a matter diagnostic rather than
a nuisance. This file is what a waveform model does with it.

## Why a 5PN term survives

The leading tidal contribution to the frequency-domain phase carries the structure

```
dPsi_tidal / Psi_Newtonian  ~  - (39/2) Lambda_tilde  x^5
```

with `x = (pi M f)^(2/3)` the post-Newtonian expansion parameter and `Lambda_tilde` the
mass-weighted dimensionless tidal deformability. **The `x^5` is the suppression and
`Lambda_tilde` is the escape.**

For a `2.7 M_sun` binary at `1000 Hz`, `x = 0.120` and `x^5 = 2.5e-5` **[verified]**. A
vacuum 5PN coefficient of order unity would be invisible. But

| `Lambda_tilde` | `(39/2) Lambda_tilde` |
|---|---|
| `100` | `1950` |
| **`400`** | **`7800`** |
| `1000` | `19500` |

**[verified]**. **The tidal coefficient is roughly eight thousand times natural size**,
and `7800 x 2.5e-5 = 0.20`, a twenty-percent correction to the phase at the top of the
band. Accumulated from `20` to `1000 Hz` the tidal term contributes **`0.92` radians for
`Lambda_tilde = 400`** and `2.30` radians for `1000` **[verified]**.

**A radian of phase is measurable at high signal-to-noise**, and that is the whole
story: tidal deformability is measurable not because the effect is large in the
post-Newtonian counting but because the coefficient is enormous, and it is enormous
because a neutron star is `1e5` times less compact than a black hole of the same mass.

**The frequency dependence is the reason for the observational strategy.** The tidal
term's size *relative to the leading phase* grows as `x^5 ~ f^(10/3)`, and the tidal
phase itself as `x^(5/2) ~ f^(5/3)` **[verified]**, so essentially all the information is
at the top of the band: the accumulated phase from `400` to `1000 Hz` exceeds that from
`20` to `400 Hz` **[verified]**. That is why binary-neutron-star tidal measurements are limited by high-frequency
sensitivity rather than by signal duration, and why the same event gives a much better
chirp mass than tidal deformability.

## What NRTidal is

`NRTidal` is not a waveform model. It is a **closed-form additive tidal phase** attached
to a binary-black-hole baseline, which is why the same tidal description appears bolted
onto `IMRPhenomD`, `IMRPhenomX` and `SEOBNRv5_ROM` alike. That modularity is the
family's structural feature, in the same spirit as the bolt-on extensions catalogued in
[[phenomenological-construction]].

`ADB`'s `NRTidalv3` improves on `v2` in four ways: more numerical-relativity calibration
data, higher mass ratios, a wider range of equations of state, and **dynamical tidal
effects** rather than adiabatic ones alone. It also uses the known post-Newtonian
mass-ratio dependence of the individual calibration parameters, which is the same
discipline as building an exact limit into a model rather than fitting through it.

`CRJ` supply the precessing binary-neutron-star models
`IMRPhenomXAS_NRTidalv2` and `IMRPhenomXP_NRTidalv2`, the first `IMRPhenomX` models with
matter, using the multibanding of [[multibanding-and-the-phase-curvature]] for speed and
double-spin precession for accuracy. **Their honest headline is a null result**: applied
to GW170817 and to simulated non-precessing signals with highly spinning components, the
new models "make a negligible difference in the results". They say so, and the value is
in the efficiency and in having the machinery ready, not in a changed measurement.

`ARC` extend `NRTidalv3` to **higher-order modes** and attach it to `IMRPhenomXHM`,
`IMRPhenomXPHM` and `SEOBNRv5HM_ROM`. Higher modes matter for tidal systems in the same
place they matter everywhere: asymmetric masses.

## Inputs and output

Input: component masses, spins, and the two dimensionless tidal deformabilities
`Lambda_1`, `Lambda_2`. Output: an additive phase. **`Lambda` is defined per star and the
waveform measures a mass-weighted combination**, so the individual values are not
separately measurable at current sensitivity, and `Lambda_tilde` is the quantity a
posterior is informative about.

## Assumptions and domain of validity

The `x^5` scaling is the leading tidal term; the models carry more, and the numbers here
establish the mechanism rather than the model's accuracy. The `2.7 M_sun`, `20` to
`1000 Hz` figures are for a GW170817-like system. Adiabatic tidal response assumes the
star's `f`-mode is far above the orbital frequency, which fails late in the inspiral and
is what dynamical tides in `NRTidalv3` address. `Lambda_tilde ~ 400` is representative,
not measured here; the measurement is what the models exist for.

## Conventions

`Lambda = (2/3) k_2 (R c^2 / G m)^5` is the dimensionless tidal deformability of one
star, `Lambda_tilde` the mass-weighted binary combination. `x = (pi M f)^(2/3)`. `ADB`
denotes Abac, Dietrich, Buonanno et al.; `CRJ` Colleoni, Ramis Vidal,
Johnson-McDaniel et al.; `ARC` Abac, Ramis Vidal, Colleoni et al.

## Failure modes

1. **Dismissing the tidal term because it is 5PN.** The post-Newtonian order counts
   powers of `x`, not the size of the coefficient, and here the coefficient is `~1e4`.
2. **Quoting a constraint on `Lambda_1` from a single event.** The waveform constrains a
   mass-weighted combination; individual deformabilities require assumptions relating
   them.
3. **Analysing a binary neutron star with a band that stops at a few hundred hertz.**
   The tidal information scales as `f^(10/3)` and is almost all above that.
4. **Using an adiabatic tidal description through the late inspiral.** That is what
   `NRTidalv3`'s dynamical tides exist for.
5. **Assuming a new tidal model changes a published measurement.** `CRJ` found a
   negligible difference on GW170817 and said so; efficiency was the gain.
6. **Attaching a tidal phase to a baseline outside its calibration.** `NRTidal` is
   calibrated as an additive term against particular baselines; the sum is not
   automatically valid for any pairing.
7. **Treating a non-zero `Lambda` posterior as evidence of matter.** A black hole has
   `Lambda = 0` exactly
   (`skills/knowledge/04_black_holes/vanishing_tidal_love_numbers.md`), so the test is
   meaningful, but the posterior at current sensitivity is prior-dominated for many
   events.

## Boundary of this source

`ADB` give the tidal phase and its calibration; `CRJ` and `ARC` give the model
combinations. **None of them derives why a 5PN effect is measurable, and none quotes the
accumulated tidal phase in radians**; both are computed here from the leading term. None
of these papers covers the equation-of-state inference the measurement feeds, which is
`skills/knowledge/08_black_hole_astrophysics/tov_equation_and_maximum_masses.md`, nor the
post-merger remnant, which is
`skills/knowledge/11_multimessenger/burst_sources_and_the_energy_distance_wall.md`.

## Source

Abac, A., Dietrich, T., Buonanno, A., Steinhoff, J. and Ujevic, M. (2024). "New and
Robust Gravitational-Waveform Model for High-Mass-Ratio Binary Neutron Star Systems with
Dynamical Tidal Effects." arXiv:2311.07456v2. **Open access.**

Colleoni, M., Ramis Vidal, F. A., Johnson-McDaniel, N. K., Dietrich, T., Haney, M. and
Pratten, G. (2025). "New gravitational waveform model for precessing binary neutron stars
with double-spin effects." arXiv:2311.15978v2. **Open access.**

Abac, A., Ramis Vidal, F. A., Colleoni, M., Puecher, A., Gonzalez, A. and Dietrich, T.
(2025). "Leveraging NRTidalv3 to develop gravitational waveform models with higher-order
modes for binary neutron star systems." arXiv:2507.15426v1. **Open access.**
See `references/sources.md`.
