---
id: remnant-surrogates
title: An order of magnitude over the fitting formulae, and error bars that most fits do not carry
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Varma et al. (2019), arXiv:1809.09125; Da Re et al. (2025), arXiv:2503.09569
source_equations: []
requires:
  - surrogates-and-the-numerical-relativity-error-floor
used_by: []
checks:
  - scripts/check_surrogates.py
---

## Purpose

`skills/knowledge/04_black_holes/final_mass_and_spin.md` uses remnant fitting formulae and
records that they are fits to numerical relativity rather than derivations.
`skills/knowledge/10_numerical_relativity/catalogue_error_budgets.md` records that the
simulations' own remnant quantities are quoted to `0.03 %` in mass and `0.1 %` in spin,
"about an order of magnitude better than analytical remnant models". **This file is what
closed that order of magnitude**, and the three things a remnant surrogate supplies that
a fitting formula does not.

## The gain

`VGS` interpolate remnant mass, spin and recoil in the full 7-dimensional precessing
parameter space with Gaussian process regression, over `q <= 2`, `|chi| <= 0.8`, and
report errors "lower than those of existing fitting formulae **by at least an order of
magnitude**", with improvement also in the extrapolated region at higher mass ratio and
spin. An aligned-spin companion reaches `q <= 8`.

**That order of magnitude is exactly the one layer 10 records as separating the
simulations from the analytical models.** So the remnant surrogate did not beat the
simulations; it stopped throwing away what they already contained, which is the same
saturation statement as [[surrogates-and-the-numerical-relativity-error-floor]].

## Three things a fit does not give

**Error estimates.** `VGS` provide them "for all fitted quantities, which can be
consistently incorporated into current and future gravitational-wave parameter-estimation
analyses". Gaussian process regression returns a variance as well as a mean, so the
uncertainty is a model output rather than something the user must guess. **A remnant
prediction without an uncertainty cannot be propagated into a posterior**, and the fits
in `final_mass_and_spin.md` do not carry one.

**Freedom from a reference-frequency ambiguity.** Precessing spins evolve, so a fit built
on aligned-spin simulations and applied to a precessing system requires the user to
decide at what frequency the spins are defined. Being trained directly on precessing
simulations, `VGS` state their fits "are free from ambiguities regarding the initial
frequency at which precessing quantities are defined". **That ambiguity is a silent
systematic**, not an error bar, and it is removed by construction rather than bounded.

**Direction, not only magnitude.** `VGS` model the remnant spin and kick **directions**.
The kick direction is what determines whether a remnant is retained by its host, so it is
the astrophysically consequential half, and `skills/knowledge/08_black_hole_astrophysics/`
depends on it.

## The kick is the hard one

Recoil is a small residual of nearly cancelling momentum fluxes, so it is the quantity
where modelling errors show first. [[equatorial-asymmetry-and-the-recoil]] establishes
that a waveform model imposing the mode-symmetry relation predicts **exactly zero**
out-of-plane recoil, and that computing the asymmetric modes took `SEOBNRv5PHM`'s median
recoil error from `70 %` to `1 %`.

**A remnant surrogate sidesteps that entirely**, because it interpolates the recoil
extracted from the simulations rather than integrating it from a modelled waveform. That
is the general advantage of the approach stated in its sharpest case: **the quantity most
sensitive to a waveform model's structural assumptions is the one a surrogate obtains
without making any.**

## Extending past the training set, deliberately

`BGV` build `NRSur7dq4EmriRemnant`, extending remnant surrogates to extreme mass ratios.
This is the one place in the family where extrapolation is the point rather than the
failure mode, and it works because the extreme-mass-ratio limit is **known analytically**
rather than guessed: the remnant of a test-mass inspiral is the primary, plus the
test mass's energy and angular momentum at the innermost stable orbit. **The surrogate
is anchored at both ends and interpolates between**, which is the same design principle
[[effective-one-body-foundations]] identifies as why the EOB map works.

## What else the remnant carries

`DMS` model something remnant fits do not describe at all: **the Bondi-Metzner-Sachs
transformation** mapping the binary's inspiral frame to the remnant's canonical rest
frame, over `(q, chi_1z, chi_2z)` with `q <= 8`, again with Gaussian process regression.

**Mass, spin and kick are not a complete description of the final state.** The
supertranslation content, which is where the memory lives, is a separate piece of
information, and
[[hybridisation-and-the-length-of-a-simulation]] records that it is lost by the
extraction scheme most simulations use. A remnant characterized only by three numbers has
had a symmetry group's worth of structure dropped.

`TCV`'s neural-network version, `NRSur7dq4Remnant_NN`, reaches **comparable** accuracy,
and its contribution is a systematic strategy for choosing architecture and training-set
size rather than a better model.

## Inputs and output

Input: mass ratio and two spin vectors at a reference point in the inspiral. Output:
remnant mass, spin vector, kick vector, and an uncertainty on each. **The output frame
matters**: spins and kicks are vectors, and `DMS` exist because even the frame the
remnant is at rest in is a modelled quantity.

## Assumptions and domain of validity

`q <= 2` and `|chi| <= 0.8` for the 7-dimensional precessing model, `q <= 8` for the
aligned-spin one and for the BMS model. The order-of-magnitude improvement is against the
fitting formulae available in 2019. The Gaussian-process error estimate is an
interpolation uncertainty and does not include the simulations' own error, which layer 10
gives as `0.03 %` and `0.1 %`.

## Conventions

Remnant quantities in the source frame. Kick magnitudes conventionally in km/s. `VGS`
denotes Varma, Gerosa, Stein et al.; `BGV` Boschini, Gerosa, Varma et al.; `DMS` Da Re,
Mitman, Stein et al.; `TCV` Thomas, Chatziioannou, Varma & Field.

## Failure modes

1. **Using a remnant prediction without its uncertainty.** The surrogate supplies one;
   the fitting formulae in `skills/knowledge/04_black_holes/final_mass_and_spin.md` do not.
2. **Applying an aligned-spin fit to a precessing system without fixing the reference
   frequency.** That is the ambiguity the precessing-trained model removes.
3. **Quoting a kick magnitude without a direction.** The direction decides retention,
   which is the astrophysical question.
4. **Reading the order-of-magnitude gain as a claim about physics.** It is the gap
   between the simulations and the fits, now closed.
5. **Treating mass, spin and kick as a complete final state.** The BMS transformation is
   separate information and is not in them.
6. **Extrapolating the 7-dimensional model past `q = 2` casually.** `BGV` extrapolate
   deliberately, anchored on an analytically known limit; that is a different operation.
7. **Adding the interpolation uncertainty to nothing else.** The simulations carry their
   own error, and layer 10 quantifies it.

## Boundary of this source

`VGS` build the fits and quote the improvement; `DMS` and `BGV` extend them. **None of
them connects the order-of-magnitude gain to the published simulation error budget, and
none notes that a remnant surrogate avoids the structural assumption that makes waveform
models predict zero out-of-plane recoil**; both are set out here from layers 03, 04 and
10. The papers do not treat the astrophysical use of the kick distribution, which is
`skills/knowledge/08_black_hole_astrophysics/`.

## Source

Varma, V., Gerosa, D., Stein, L. C., Hébert, F. and Zhang, H. (2019). "High-accuracy
mass, spin, and recoil predictions of generic black-hole merger remnants."
arXiv:1809.09125v2. **Open access.**

Da Re, G., Mitman, K., Stein, L. C., Scheel, M. A., Teukolsky, S. A. *et al.* (2025).
"Modeling the BMS transformation induced by a binary black hole merger."
arXiv:2503.09569v1. **Open access.**

Boschini, M., Gerosa, D., Varma, V. *et al.* (2023). arXiv:2307.03435v2. Thomas, L. M.,
Chatziioannou, K., Varma, V. and Field, S. E. (2025). arXiv:2501.16462v2.
**Both open access.** See `references/sources.md`.
