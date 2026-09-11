---
name: gw_lensing
description: >
  Computes the strong-lensing optical depth, the rate of lensed events and the magnification
  bias for several lens models, which is the population-level question the waveform codes do
  not answer. Load this before quoting a lensed-event rate or interpreting a lensing search's
  null result. Covers magnification bias, which decides whether a lensed event is detectable
  at all, and the lens model dependence that dominates the answer.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [lensing, populations]
package: gw_lensing
mapped_against: "gw_lensing at commit c37fac2, 2026-07-13, read 2026-09-02"
repository: https://github.com/ezquiaga/gw_lensing
repository_access: public
pypi: none
documentation: repository README and examples/
related: [lensinggw, glworia, modwaveforms, gwpopulation, CHIMERA]
knowledge:
  - knowledge/06_propagation_and_cosmology/wave_lensing_and_the_morse_phase.md
  - knowledge/06_propagation_and_cosmology/cosmological_propagation_and_standard_sirens.md
  - knowledge/08_black_hole_astrophysics/merger_rate_densities.md
  - knowledge/07_detection_and_inference/hierarchical_population_inference.md
---

# gw_lensing

Ezquiaga's `gw_lensing` answers the **population** question the other lensing packages do
not: how often does strong lensing happen, what is the optical depth, and what rate of
lensed events should a survey expect.

**Magnification bias is the reason this is not a small correction.** A lensed source is
magnified, so it is detectable from further away, so the lensed population is drawn from a
larger volume than the unlensed one. **The observed lensed fraction is therefore not the
intrinsic lensing probability**, and the ratio depends on the steepness of the source
population, which is
`skills/knowledge/08_black_hole_astrophysics/merger_rate_densities.md`.

## Links

| | |
|---|---|
| Repository | https://github.com/ezquiaga/gw_lensing |
| PyPI | not on PyPI, install from the repository |
| Documentation | repository README and `examples/` |

## Entry point

```python
from gw_lensing.optical_depth import sis_optical_depth, sie_optical_depth, point_mass_optical_depth
from gw_lensing.lens_population import number_halos
```

`examples/fiducial_universe_gwtc3.py` and `fiducial_universe_gwtc4.py` are complete worked
calculations against real catalogues and are the fastest way in.

## Conventions and traps

**The lens model dominates the answer.** Three are supplied: singular isothermal sphere,
singular isothermal ellipsoid, and point mass. Their optical depths differ substantially,
and the ellipticity in `sie` changes the image multiplicity as well as the cross-section.
**A quoted lensed-event rate is a statement about an assumed lens population**, and the
spread across models is the honest uncertainty.

**Optical depth and rate are different quantities and are easy to conflate.** The optical
depth is a probability per source at a given redshift; the rate folds in the merger rate
density and the redshift distribution. **The second inherits every uncertainty of
`skills/knowledge/08_black_hole_astrophysics/merger_rate_densities.md`**, which
`skills/ideas/astrophysics/massive_black_hole_seeds.md` derives is a product of a formation
model and a delay distribution, so constraining it constrains neither factor.

**Magnification bias cuts both ways and the sign is not obvious.** It raises the detectable
lensed fraction, and it also means the lensed population is systematically at higher
redshift and lower intrinsic mass than the unlensed one. **A lensed candidate whose inferred
parameters look ordinary is therefore the surprising case**, not the reassuring one.

**A magnified source has a biased distance.** Without knowing the magnification, the
inferred luminosity distance is wrong by `sqrt(mu)`, which propagates straight into any
siren measurement. `skills/ideas/cosmology/standard_sirens.md` derives that the siren
programme's systematic floor arrives at the same event count as its precision target, and
unrecognised lensing is one of the contributions.

**The halo population is an input.** `lens_population/number_halos.py` takes a halo mass
function and a cosmology; changing either changes the optical depth without changing
anything about gravitational waves.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `optical_depth/` holds one module per
lens model, `lens_population/number_halos.py` the halo counting, `utils/` the cosmology,
lensing and gravitational-wave helpers including a JAX utilities module, and `examples/` two
complete catalogue calculations.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `c37fac2`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`examples/fiducial_universe_gwtc3.py` first, since it is a complete calculation with every
assumption visible, then the optical-depth module for the lens model you intend to use.

A good probe: compute the optical depth for the singular isothermal sphere and the point
mass at the same redshift and compare. **The difference is the lens-model systematic**, and
it belongs beside any rate this package produces.
