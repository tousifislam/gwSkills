---
name: modwaveforms
description: >
  Lensed and modified waveforms packaged for bilby parameter estimation: multiple strongly
  lensed images with the Morse phase, fold and cusp caustics under the stationary phase
  approximation, and a point lens in wave optics. Load this before running inference on a
  lensed signal. Covers why the Morse phase needs higher modes to be measurable at all, and
  the caustic forms that a two-image model cannot represent.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [lensing, parameter_estimation]
package: modwaveforms
mapped_against: "modwaveforms at commit ff71786, 2025-10-07, read 2026-09-02"
repository: https://github.com/ezquiaga/modwaveforms
repository_access: public
pypi: none
documentation: repository README and examples/
related: [lensinggw, glworia, gw_lensing, bilby, lalsuite]
knowledge:
  - knowledge/06_propagation_and_cosmology/wave_lensing_and_the_morse_phase.md
  - knowledge/07_detection_and_inference/higher_mode_searches.md
  - knowledge/03_waveform_modelling/stationary_phase_and_the_time_domain_families.md
  - knowledge/01_fundamentals/geometric_optics_regime.md
---

# modwaveforms

Ezquiaga's `modwaveforms` supplies **lensed waveforms in a form bilby can sample**. Three
families ship: one and two strongly lensed images including the **Morse phase**, **fold and
cusp caustics** treated under the stationary phase approximation, and a **point lens in
wave optics**.

It is the inference-facing member of the lensing group in this tree.
[`../lensinggw/SKILL.md`](../lensinggw/SKILL.md) finds images,
[`../glworia/SKILL.md`](../glworia/SKILL.md) computes the wave-optics amplification factor,
[`../gw_lensing/SKILL.md`](../gw_lensing/SKILL.md) gives the rates, and this one turns a
lensing configuration into a template.

## Links

| | |
|---|---|
| Repository | https://github.com/ezquiaga/modwaveforms |
| PyPI | not on PyPI, install from the repository |
| Documentation | repository README and `examples/` |

## Entry point

```python
from modwaveforms import geomoptics, waveoptics

hp, hc = geomoptics.two_images_BBH(...)     # bilby-compatible source model
hp, hc = waveoptics.pointlens(...)
```

`geomoptics.py` and `fdsm.py` carry `one_image_BBH`, `two_images_BBH`, `fold_caustic` and
`cusp_caustic`; `waveoptics.py` carries `pointlens` and the Laguerre machinery it needs.

## Conventions and traps

**The Morse phase is unmeasurable with a dominant-mode waveform, and this package is where
that bites.**
`skills/knowledge/06_propagation_and_cosmology/wave_lensing_and_the_morse_phase.md` derives
it: the Morse phase shifts **every** mode by the same `n pi/2`, so for a `(2,2)`-only signal
it is **exactly degenerate with the coalescence phase** and cannot be measured. Only with
higher modes present do `n = 1, 2, 3` become non-absorbable. **So running these lensed
models with a dominant-mode approximant produces a posterior on a parameter the data cannot
constrain**, and the prior will fill it.

**The type II image is a Hilbert transform, not a sign flip.** That file records that
`n = 2` gives `-1` times the original, which does look like a sign, while `n = 1` gives the
Hilbert transform of the type I waveform. **A model that implements the Morse phase as a
constant phase rotation of a real time series is implementing the wrong operation** for the
odd case.

**Caustics are a third thing, not a limit of the two-image case.** Near a fold or cusp the
magnification formally diverges and the stationary-phase treatment changes form, which is
why `fold_caustic` and `cusp_caustic` are separate functions rather than parameter choices.
**A two-image model evaluated near a caustic is outside its own derivation.**

**And the stationary phase approximation is the assumption underneath the geometric family.**
`skills/knowledge/03_waveform_modelling/stationary_phase_and_the_time_domain_families.md`
records where the simplest form of it fails, including at turning points, which is exactly
the caustic situation.

**Wave optics is a separate module for a separate regime.** `waveoptics.pointlens` is not a
refinement of `geomoptics`; below the lens mass where the wavelength becomes comparable to
the Schwarzschild scale there are no separate images to count. See
`skills/knowledge/01_fundamentals/geometric_optics_regime.md`.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `geomoptics.py` and `fdsm.py` hold the
image and caustic models, `waveoptics.py` the point-lens amplification, `utils/point_mass.py`
the lens itself, and `examples/` the bilby usage.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `ff71786`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`modwaveforms/geomoptics.py`, which is short and shows exactly how the Morse phase is
applied, then `waveoptics.py`.

A good probe: generate a type II image with a dominant-mode approximant and with a
higher-mode one, and try to recover the Morse index in each. **It should be unrecoverable in
the first case**, and if the sampler returns a confident value there, it is reporting the
prior.
