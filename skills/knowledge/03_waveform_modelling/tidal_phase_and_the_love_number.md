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

Tidal effects enter the inspiral phase at fifth post-Newtonian order relative to the
leading term, yet are measured because the coefficient `(39/2) Lambda_tilde` is `7800`
for `Lambda_tilde = 400`, giving `0.92` radians accumulated from `20` to `1000 Hz`.

`skills/knowledge/04_black_holes/vanishing_tidal_love_numbers.md` establishes that a black hole
has zero Love number, which makes the tidal term a matter diagnostic rather than a
nuisance.

## Why a 5PN term survives

The leading tidal contribution to the frequency-domain phase carries the structure

```
dPsi_tidal / Psi_Newtonian  ~  - (39/2) Lambda_tilde  x^5
```

with `x = (pi M f)^(2/3)` the post-Newtonian expansion parameter and `Lambda_tilde` the
mass-weighted dimensionless tidal deformability. `x^5` suppresses the term and
`Lambda_tilde` compensates.

For a `2.7 M_sun` binary at `1000 Hz`, `x = 0.120` and `x^5 = 2.5e-5`. A vacuum 5PN
coefficient of order unity would be invisible. But

| `Lambda_tilde` | `(39/2) Lambda_tilde` |
|---|---|
| `100` | `1950` |
| `400` | `7800` |
| `1000` | `19500` |

The tidal coefficient is roughly eight thousand times natural size, and
`7800 x 2.5e-5 = 0.20`, a twenty-percent correction to the phase at the top of the band.
Accumulated from `20` to `1000 Hz` the tidal term contributes `0.92` radians for
`Lambda_tilde = 400` and `2.30` radians for `1000`.

A radian of phase is measurable at high signal-to-noise. Tidal deformability is
measurable because the coefficient is large, and the coefficient is large because a
neutron star is `1e5` times less compact than a black hole of the same mass.

The tidal term's size *relative to the leading phase* grows as `x^5 ~ f^(10/3)`, and the
tidal phase itself as `x^(5/2) ~ f^(5/3)`, so nearly all the information is at the top
of the band: the accumulated phase from `400` to `1000 Hz` exceeds that from `20` to
`400 Hz`. Binary-neutron-star tidal measurements are therefore limited by high-frequency
sensitivity rather than by signal duration, and the same event gives a much better
chirp mass than tidal deformability.

Checked in `scripts/check_tidal.py`: `check_the_suppression_is_real`, `check_the_coefficient_is_what_rescues_it`, `check_the_accumulated_phase_is_of_order_a_radian`, `check_the_information_is_all_at_high_frequency`.

## What NRTidal is

`NRTidal` is a closed-form additive tidal phase attached to a binary-black-hole baseline,
not a waveform model, which is why the same tidal description appears on `IMRPhenomD`,
`IMRPhenomX` and `SEOBNRv5_ROM` alike. This modularity matches the add-on extensions
catalogued in [[phenomenological-construction]].

`ADB`'s `NRTidalv3` improves on `v2` in four ways: more numerical-relativity calibration
data, higher mass ratios, a wider range of equations of state, and dynamical tidal
effects rather than adiabatic ones alone. It also uses the known post-Newtonian
mass-ratio dependence of the individual calibration parameters, building an exact limit
into the model rather than fitting through it.

`CRJ` supply the precessing binary-neutron-star models
`IMRPhenomXAS_NRTidalv2` and `IMRPhenomXP_NRTidalv2`, the first `IMRPhenomX` models with
matter, using the multibanding of [[multibanding-and-the-phase-curvature]] for speed and
double-spin precession for accuracy. Their headline is a null result: applied to
GW170817 and to simulated non-precessing signals with highly spinning components, the
new models "make a negligible difference in the results". The gain is efficiency and
available machinery, not a changed measurement.

`ARC` extend `NRTidalv3` to higher-order modes and attach it to `IMRPhenomXHM`,
`IMRPhenomXPHM` and `SEOBNRv5HM_ROM`. Higher modes matter for tidal systems where they
matter everywhere: asymmetric masses.

## Inputs and output

Input: component masses, spins, and the two dimensionless tidal deformabilities
`Lambda_1`, `Lambda_2`. Output: an additive phase. `Lambda` is defined per star and the
waveform measures a mass-weighted combination, so the individual values are not
separately measurable at current sensitivity, and `Lambda_tilde` is the quantity a
posterior is informative about.

## Assumptions and domain of validity

The `x^5` scaling is the leading tidal term; the models carry more, and the numbers here
establish the mechanism rather than the model's accuracy. The `2.7 M_sun`, `20` to
`1000 Hz` figures are for a GW170817-like system. Adiabatic tidal response assumes the
star's `f`-mode is far above the orbital frequency, which fails late in the inspiral and
is what dynamical tides in `NRTidalv3` address. `Lambda_tilde ~ 400` is representative,
not measured here.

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
4. **Using an adiabatic tidal description through the late inspiral.** `NRTidalv3`'s
   dynamical tides address this regime.
5. **Assuming a new tidal model changes a published measurement.** `CRJ` found a
   negligible difference on GW170817; efficiency was the gain.
6. **Attaching a tidal phase to a baseline outside its calibration.** `NRTidal` is
   calibrated as an additive term against particular baselines; the sum is not
   automatically valid for any pairing.
7. **Treating a non-zero `Lambda` posterior as evidence of matter.** A black hole has
   `Lambda = 0` exactly
   (`skills/knowledge/04_black_holes/vanishing_tidal_love_numbers.md`), so the test is
   meaningful, but the posterior at current sensitivity is prior-dominated for many
   events.

Checked in `scripts/check_tidal.py`: `check_a_black_hole_has_no_tidal_term`.

## Boundary of this source

`ADB` give the tidal phase and its calibration; `CRJ` and `ARC` give the model
combinations. None derives why a 5PN effect is measurable or quotes the accumulated
tidal phase in radians; both are computed here from the leading term. None covers the
equation-of-state inference the measurement feeds, which is
`skills/knowledge/08_black_hole_astrophysics/tov_equation_and_maximum_masses.md`, nor the
post-merger remnant, which is
`skills/knowledge/11_multimessenger/burst_sources_and_the_energy_distance_wall.md`.

## Source

Abac, A., Dietrich, T., Buonanno, A., Steinhoff, J. and Ujevic, M. (2024). "New and
Robust Gravitational-Waveform Model for High-Mass-Ratio Binary Neutron Star Systems with
Dynamical Tidal Effects." arXiv:2311.07456v2. Open access.

Colleoni, M., Ramis Vidal, F. A., Johnson-McDaniel, N. K., Dietrich, T., Haney, M. and
Pratten, G. (2025). "New gravitational waveform model for precessing binary neutron stars
with double-spin effects." arXiv:2311.15978v2. Open access.

Abac, A., Ramis Vidal, F. A., Colleoni, M., Puecher, A., Gonzalez, A. and Dietrich, T.
(2025). "Leveraging NRTidalv3 to develop gravitational waveform models with higher-order
modes for binary neutron star systems." arXiv:2507.15426v1. Open access.
See `references/sources.md`.
