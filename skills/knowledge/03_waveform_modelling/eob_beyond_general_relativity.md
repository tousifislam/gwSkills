---
id: eob-beyond-general-relativity
title: The remnant moves the ringdown ten to a hundred times more than the modified spectrum does
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Julié, Pompili & Buonanno (2024), arXiv:2406.13654
source_equations: []
requires:
  - seobnrv5-construction
used_by: []
checks:
  - scripts/check_beyond_gr.py
---

## Purpose

`skills/knowledge/09_tests_of_general_relativity/testing_strategy_and_theory_requirements.md`
distinguishes generic parametrized tests from theory-specific ones and records that the
second requires a waveform model in the theory. `JPB` build one for
Einstein-scalar-Gauss-Bonnet, and find that the corrected remnant mass and spin shift
the ringdown frequency one to two orders of magnitude more than the corrected
quasi-normal-mode spectrum.

## What was built

`JPB` take `SEOBNRv5PHM` and add Einstein-scalar-Gauss-Bonnet corrections to five
separate places:

| Ingredient | Why it is separate |
|---|---|
| the EOB Hamiltonian | conservative dynamics |
| metric and scalar energy fluxes | scalar radiation is a new channel |
| the gravitational-wave modes | amplitude corrections |
| the quasi-normal-mode spectrum | ringdown frequencies and damping |
| the remnant mass and spin | what the ringdown frequencies are measured in units of |

This is the first complete inspiral-merger-ringdown model in a beyond-GR theory. The
fifth entry dominates the ringdown shift, and a naive construction would omit it.

## The result

`JPB` find that changes in the ringdown frequency from the corrected final mass and
spin are one to two orders of magnitude larger than those from the corrected
quasi-normal-mode spectrum.

This follows from dimensional analysis. A Kerr quasi-normal frequency is

```
omega  =  f(chi) / M_f
```

so a fractional change in the remnant mass moves the frequency by the same fraction with
unit gain:

```
d omega / omega  =  - dM_f / M_f  +  (dln f / dln chi) (dchi / chi)
```

Against `qnm` 0.4.4 at `chi = 0.69`, the mass sensitivity is exactly `-1` by
construction, and the spin sensitivity is `+0.56`. The mass enters with unit gain,
while the direct spectral correction is a modification of `f(chi)` itself, suppressed
by whatever small coupling the theory carries. `JPB` measure the two to differ by one
to two orders of magnitude.

Checked in `scripts/check_beyond_gr.py`: `check_the_ringdown_is_unit_gain_in_the_remnant_mass`,
`check_the_dimensional_argument_holds_across_the_spin_range`,
`check_the_remnant_channel_dominates_the_spectral_one`.

For theory-specific ringdown tests, a test that modifies the quasi-normal-mode spectrum
but keeps general relativity's remnant fit misses the dominant effect, and will report
a bound one to two orders of magnitude weaker than the data supports. The remnant fit is the piece most likely to be
reused unmodified, because
`skills/knowledge/04_black_holes/final_mass_and_spin.md` records that it is a numerical-relativity
fit rather than a derivation, and a numerical-relativity fit in one theory is not
available in another.

This also sharpens what `skills/knowledge/04_black_holes/black_hole_spectroscopy.md` measures.
Spectroscopy tests consistency between the inspiral-inferred remnant and the ringdown
frequencies. The sensitivity of that test to a modification of gravity runs mostly
through the remnant channel, not through the spectrum, the reverse of how the test is
usually motivated.

## The bound, and where it can go

From Bayesian analysis of GW190412, GW190814 and GW230529_181500:

```
sqrt(alpha_GB)  <~  0.31 km   at 90% confidence
```

`JPB` state this could improve by an order of magnitude from a single "golden" system
with next-generation ground-based detectors. An order of magnitude in `sqrt(alpha_GB)`
is two orders in `alpha_GB`, which has dimensions of length squared, so an improvement
factor must state which quantity is meant.

Checked in `scripts/check_beyond_gr.py`: `check_the_coupling_bound_is_quoted_on_the_square_root`.

## Marginalizing over what is not known

`JPB` add nuisance parameters to marginalize over the uncertainty in the merger
morphology. In general relativity the merger is fixed by numerical-relativity
calibration, and in
Einstein-scalar-Gauss-Bonnet there are no simulations to calibrate against across the
parameter space, so the merger is a modelling uncertainty rather than a modelled
quantity. A constraint derived this way is a constraint after marginalizing over an
assumed uncertainty model, which is weaker and more defensible than one that ignores it.

## Inputs and output

Input: binary parameters and the theory's coupling. Output: inspiral-merger-ringdown
modes in the theory. The output is a theory-specific test only if all five
ingredients are corrected; correcting a subset produces a model that is neither
general relativity nor the theory.

Checked in `scripts/check_beyond_gr.py`: `check_the_five_ingredients_are_not_optional`.

## Assumptions and domain of validity

Einstein-scalar-Gauss-Bonnet only, at the order in the coupling the corrections were
derived to, which is a small-coupling expansion and therefore cannot probe the strongly
modified regime. The remnant corrections are analytic estimates, not fits to simulations
in the theory, and `JPB` say so. The bound comes from three events chosen for their
asymmetry, so it reflects those systems' sensitivities rather than a catalogue average.

## Conventions

`alpha_GB` is the Gauss-Bonnet coupling with dimensions of length squared, so bounds are
conventionally quoted on `sqrt(alpha_GB)` in kilometres. `chi` is the dimensionless
remnant spin. `JPB` denotes Julié, Pompili & Buonanno.

## Failure modes

1. **Modifying the quasi-normal-mode spectrum and keeping the general-relativity remnant
   fit.** Misses the dominant channel by one to two orders of magnitude.
2. **Quoting an improvement factor without saying whether it is on `alpha_GB` or
   `sqrt(alpha_GB)`.** They differ by a square.
3. **Reading a theory-specific bound as a generic one.** It constrains this theory at
   this order, and
   `skills/knowledge/09_tests_of_general_relativity/parametrized_post_einsteinian_framework.md`
   records why generic constraints do not map onto named theories without a translation.
4. **Assuming the inspiral drives the bound.** The ringdown channel is where the remnant
   correction acts, and it acts with unit gain.
5. **Treating the nuisance parameters as a weakness.** Omitting them would produce a
   tighter bound that is not supported, because the merger is uncalibrated in this
   theory.
6. **Extrapolating the small-coupling expansion.** The construction is perturbative in
   the coupling and says nothing about theories far from general relativity.
7. **Assuming the same hierarchy holds in every theory.** The unit gain of the remnant
   mass is universal; the size of the theory's remnant correction relative to its
   spectral correction is not, and must be checked theory by theory.

## Boundary of this source

`JPB` build the model, observe the hierarchy and place the bound. Derived here, not in
`JPB`: the hierarchy from the unit sensitivity of the ringdown frequency to the remnant
mass, and the design rule for other theories. The paper
covers one theory; the numerical-relativity simulations that would calibrate the merger
in it do not exist, which is the limitation the nuisance parameters exist to absorb.
Scalar radiation's effect on the inspiral is included but its detectability is not
assessed separately.

## Source

Julié, F.-L., Pompili, L. and Buonanno, A. (2024). "Inspiral-merger-ringdown waveforms
in Einstein-scalar-Gauss-Bonnet gravity within the effective-one-body formalism."
arXiv:2406.13654v1. Open access. Quasi-normal-mode sensitivities computed with
`qnm` 0.4.4. See `references/sources.md`.
