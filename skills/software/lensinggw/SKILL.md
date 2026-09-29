---
name: lensinggw
description: >
  Simulates lensed gravitational waves in ground-based interferometers for arbitrary
  compact binaries and lens models, solving the lens equation for image positions, time
  delays, magnifications and Morse phases. Load this before simulating a lensed signal or
  reasoning about image multiplicity. Covers the geometric-optics assumption that bounds
  where it applies, the adaptive image search that is the hard part, and the Morse phase
  most treatments drop.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [lensing]
package: lensinggw
mapped_against: "lensingGW at commit 1e81393, 2021-05-19, read 2026-09-02"
repository: https://gitlab.com/gpagano/lensinggw
repository_access: public
pypi: https://pypi.org/project/lensinggw/
documentation: https://gpagano.gitlab.io/lensinggw/
related: [glworia, modwaveforms, gw_lensing, lalsuite, bilby]
knowledge:
  - knowledge/06_propagation_and_cosmology/wave_lensing_and_the_morse_phase.md
  - knowledge/06_propagation_and_cosmology/short_wave_expansion.md
  - knowledge/07_detection_and_inference/higher_mode_searches.md
  - knowledge/06_propagation_and_cosmology/cosmological_propagation_and_standard_sirens.md
---

# lensingGW

Pagano's `lensingGW` simulates lensed gravitational waves as they appear in ground-based
interferometers, for arbitrary compact binaries and arbitrary lens models. Given a source and
a lens, it solves the lens equation for the image positions and returns the time delays,
magnifications and Morse phases that turn one signal into several.

It works in geometric optics; [`../glworia/SKILL.md`](../glworia/SKILL.md) is the
wave-optics counterpart, and
`skills/knowledge/06_propagation_and_cosmology/wave_lensing_and_the_morse_phase.md`
establishes where the boundary sits.

## Links

| | |
|---|---|
| Repository | https://gitlab.com/gpagano/lensinggw |
| PyPI | https://pypi.org/project/lensinggw/ |
| Documentation | https://gpagano.gitlab.io/lensinggw/ |

## Entry point

```python
from lensinggw.solver.images import microimages

source_pos_x, source_pos_y, img_ra, img_dec, pixel_width = microimages(
    source_pos_x=..., source_pos_y=..., lens_model_list=..., kwargs_lens=..., ...)
```

Time delays, magnifications and Morse phases follow from the image positions.
`lensinggw/examples/` holds worked cases, including a binary point mass with and without a
macromodel.

## Conventions and traps

**Keep the Morse phase.**
`skills/knowledge/06_propagation_and_cosmology/wave_lensing_and_the_morse_phase.md`
establishes that an electromagnetic telescope measures intensity and cannot see it, while a
gravitational-wave detector measures the wave and can. A pipeline that keeps the time delay
and magnification and drops `n_j` discards the observable unique to this messenger.

**For a single dominant mode it is unmeasurable.** That file derives that the Morse phase
shifts every mode by the same `n pi/2`, so for a `(2,2)`-only waveform it is exactly
degenerate with the coalescence phase. `n = 1, 2, 3` become non-absorbable only once higher
modes are present. A lensing study using a dominant-mode approximant therefore cannot measure
the quantity it simulates; see
`skills/knowledge/07_detection_and_inference/higher_mode_searches.md`.

**Geometric optics fails when the wavelength approaches the lens scale.** The images become
a single diffracted wave rather than a set of copies, and the lens equation loses the
meaning the solver assumes, yet the solver still returns images. For a point mass the
transition is around `M_lens ~ 1e5` solar masses in the ground-based band, and below that
the wave-optics treatment is required.

**Image finding is adaptive and the resolution is a parameter.** `microimages` refines a
grid, and `pixel_width` is returned because the answer depends on it. A missed image raises
no warning: the code returns the images it found, not a statement that no more exist.

**Lens models follow `lenstronomy` conventions.** The `lens_model_list` and `kwargs_lens`
parameterisations, coordinate conventions and units are `lenstronomy`'s.

**The map describes a 2021 commit**, and the lensing literature has moved considerably since.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). In short: `solver/images.py` finds the images,
`solver/solver.py` holds the lens-equation machinery, `utils/` the conversions including the
observables derived from image positions, and `examples/` the worked cases.

## Falling back to exploration

This map describes commit `1e81393`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `lensinggw/examples/binary_point_mass.py`
first, then `solver/images.py`.

Probe: for a point-mass lens with a source close to the optical axis, confirm the two images
have Morse indices `n = 0` and `n = 1` and a time delay matching the analytic point-mass
formula. If the image count changes with the grid resolution, the search has not converged;
the adaptive refinement does not guarantee convergence.
