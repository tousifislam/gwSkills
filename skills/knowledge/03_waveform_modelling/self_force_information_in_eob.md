---
id: self-force-information-in-eob
title: One formalism now spans mass ratios from one to fifty thousand, and the small-ratio end feeds the large
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: van de Meent et al. (2026), arXiv:2303.18026; Leather, Buonanno & van de Meent (2025), arXiv:2505.11242
source_equations: []
requires:
  - seobnrv5-construction
  - modelling-approach-domains
used_by: []
checks:
  - scripts/check_seobnrv5.py
---

## Purpose

[[modelling-approach-domains]] assigns the extreme-mass-ratio corner to gravitational
self-force and the comparable-mass corner to effective-one-body. Information now flows
both ways: self-force results feed production comparable-mass models, and EOB models
serve extreme-mass-ratio systems. One of these crossings is a test of the EOB map, since
a quantity that was not calibrated improved.

## Direction one: self-force into the comparable-mass model

`vdM` calibrate new parameters in the `SEOBNRv5HM` mode amplitudes against second-order
gravitational self-force multipolar energy-flux data for quasi-circular non-spinning
binaries. The claimed gains are in the energy flux against numerical relativity at mass
ratios `1:1` to `1:20`.

`vdM` also report that once the conservative dynamics is calibrated, the model with 2GSF
information reproduces the numerical-relativity binding energy *more accurately than
before*, without the binding energy having been used in the calibration. Self-force
information entered the dissipative sector and a conservative quantity improved.

This is a consistency test: a model can be tuned to match what it is calibrated against,
but not what it was not. `vdM` call it a check on "the consistency and naturalness
of the EOB approach"; the EOB map carries the information rather than absorbing error
into calibration parameters. The same logic appears in
`skills/knowledge/02_binary_dynamics/first_law_and_self_force_comparison.md`, where self-force
independently validated dimensional regularization.

The 2GSF information is non-spinning only, but `vdM` note that the improved binding
energy and flux carry over to the spinning models, because they enter through the
non-spinning sector those models are built on.

## Direction two: the model built from self-force outwards

`LBvdM` invert the construction. `SEOBNR-GSF` is a non-spinning
inspiral-merger-ringdown model whose Hamiltonian is GSF-informed rather than
post-Newtonian-informed, and they state it is the first complete IMR waveform model
built primarily from self-force results. Two findings:

1. It outperforms full 2GSF inspiral waveforms in the intermediate-to-comparable mass
   regime, outside the regime where the 2GSF calculation converges. This is the EOB
   resummation claim that [[effective-one-body-foundations]] makes about the
   post-Newtonian series.
2. Its median mismatch against SXS numerical relativity is comparable to `SEOBNRv5`'s,
   not better. It reaches that accuracy by a different route, so agreement between the
   two is evidence about the formalism rather than about either calibration. `LBvdM`
   isolate the ingredient with a post-Newtonian-informed variant, `SEOBNR-GSF-PN`, and
   find the numerical GSF information gives significant improvement.

## Direction three: EOB down into the extreme-mass-ratio regime

`AGNB` extend `TEOBResumS-Dali` to extreme mass ratios with aligned spins on both bodies
and eccentricity, using a flux accurate to `3PN` in the comparable-mass terms hybridized
with test-particle terms to `22PN` relative order. Their headline:

```
q = 5e4,  m2 = 10 M_sun:  EOB against 2GSF dephasing <~ 1 rad over ~1 yr
```

One radian over a year at `q = 5e4` is the standard extreme-mass-ratio requirement, met
by a formalism designed for comparable masses. The enabling change was including the
`l = 9` and `l = 10` modes in the flux: accuracy was limited by mode content, not by the
dynamics, as [[seobnrv5-construction]] also finds at the other end of the mass-ratio
range.

`ANML` continue the programme with a spinning secondary, comparing gauge choices for the
gyro-gravitomagnetic functions `G_S`, `G_S*`. Allowing those functions to depend on the
azimuthal momentum, rather than only on inverse radius and radial momentum, lets the
exact spinning-particle-on-Kerr expression be used as a prefactor and brings the EOB
spin contribution closer to the self-force one. The physics is gauge invariant, but the
gauge choice determines what exact information can be built in.

`NBFvdMK` push the test-mass limit itself with `SEOB-TML`, replacing explicit mode
summation by a quadrupole-factorized prescription that maps the total flux, horizon
absorption included, onto a single `(2,2)` baseline, and replacing next-to-quasicircular
corrections with a phenomenological ansatz. The residuals are largest for retrograde
configurations.

## What this collectively means

A single framework now covers `q = 1` to `q = 5e4`, four and a half decades, with
different information sources feeding it at different ends and each end testing the
other. The domain table in [[modelling-approach-domains]] should be read as a statement
about *where information originates*, not about which model to use.

The remaining separation is content: spin, eccentricity and precession are each
available at some mass ratios and not others, and the models above are non-spinning,
aligned-spin or quasi-circular in various combinations.

## Inputs and output

Input, in the crossing direction that matters most: 2GSF multipolar energy fluxes for
quasi-circular non-spinning binaries. Output: calibrated mode-amplitude parameters.
The fluxes are numerical data, not closed-form expressions, so the calibration inherits
their coverage and error bars.

## Assumptions and domain of validity

The 2GSF input is non-spinning and quasi-circular. The binding-energy consistency check
is at mass ratios `1:1` to `1:20`. The `1` radian per year figure is for one
configuration, `q = 5e4` with `m2 = 10 M_sun`, and extreme-mass-ratio accuracy
requirements are themselves stated to an order of magnitude. `SEOBNR-GSF` is non-spinning
throughout.

## Conventions

`q = m1/m2 >= 1`. "2GSF" is second-order gravitational self-force; "1GSF" first order.
`vdM` denotes van de Meent et al.; `LBvdM` Leather, Buonanno & van de Meent; `AGNB`
Albertini, Gamba, Nagar & Bernuzzi; `ANML` Albertini, Nagar, Mathews &
Lukes-Gerakopoulos; `NBFvdMK` Nishimura, Buonanno, Faggioli, van de Meent & Khanna.

## Failure modes

1. **Treating the binding-energy agreement as a calibration success.** The binding
   energy was not calibrated, which is why the agreement is evidence.
2. **Assuming a model informed by 2GSF is valid only where 2GSF is.** `SEOBNR-GSF`
   beats the 2GSF inspiral waveforms in the comparable-mass regime through resummation.
3. **Reading "comparable median mismatch to `SEOBNRv5`" as a null result.** Two
   independent routes to the same accuracy constrain the formalism more than either alone.
4. **Using the `1` radian per year figure as a general extreme-mass-ratio guarantee.**
   It is one quasi-circular configuration; the spinning and eccentric sectors are less tested.
5. **Assuming gauge choices in the spin sector are immaterial.** They determine which
   exact expressions can be inserted; in `ANML` one choice is measurably closer to self-force.
6. **Expecting mode content to be a detail.** Adding `l = 9` and `l = 10` to the flux
   met the extreme-mass-ratio requirement, and higher modes limit `SEOBNRv5HM` at the
   comparable-mass end.
7. **Carrying the non-spinning 2GSF gains into a strongly spinning configuration
   uncritically.** They enter through the non-spinning sector and carry over only in
   the sense `vdM` state.

## Boundary of this source

These papers supply the crossings and their measured accuracy. None states that the
mass-ratio axis has ceased to be partitioned by formalism, and none compares the
mode-content limitation at the two ends of the range; both are observed here. The
self-force calculations themselves are outside all of them;
`skills/knowledge/04_black_holes/` carries black-hole perturbation theory but not self-force
regularization. Spinning 2GSF fluxes do not exist yet, and every result above inherits
that gap.

## Source

van de Meent, M., Buonanno, A., Mihaylov, D. P., Ossokine, S., Pompili, L., Warburton,
N., Pound, A., Wardell, B., Durkan, L. and Miller, J. (2026). "Enhancing the SEOBNRv5
effective-one-body waveform model with second-order gravitational self-force fluxes."
arXiv:2303.18026v2. Open access.

Leather, B., Buonanno, A. and van de Meent, M. (2025). "Inspiral-merger-ringdown
waveforms with gravitational self-force results within the effective-one-body
formalism." arXiv:2505.11242v2. Open access.

Albertini, A., Gamba, R., Nagar, A. and Bernuzzi, S. (2024). arXiv:2310.13578v2.
Albertini, A., Nagar, A., Mathews, J. and Lukes-Gerakopoulos, G. (2024).
arXiv:2406.04108v1. Nishimura, N., Buonanno, A., Faggioli, G., van de Meent, M. and
Khanna, G. (2026). arXiv:2603.05601v1. All open access.
See `references/sources.md`.
