---
name: jaxqualin
description: >
  Agnostic ringdown fitting in JAX: quasinormal modes with fixed, free or mixed
  frequencies, variable projection for the amplitudes, and stability-based mode selection
  across start times. Load this before extracting modes from a ringdown, or before
  believing an extracted one. Covers the free-frequency fit that is the agnostic move, and
  the start-time stability criterion that is the package's answer to a fit that cannot fail.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [ringdown_and_remnants]
package: jaxqualin
mapped_against: "jaxqualin at commit f30c5c9, 2026-02-19, read 2026-09-02"
repository: https://github.com/mhycheung/jaxqualin
repository_access: public
pypi: https://pypi.org/project/jaxqualin/
documentation: https://mhycheung.github.io/jaxqualin/
related: [qnm, qnmfits, ringdown, scri, sxs, glworia]
knowledge:
  - knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md
  - knowledge/04_black_holes/quasinormal_mode_definition.md
  - knowledge/04_black_holes/kerr_qnm_spectrum.md
  - knowledge/04_black_holes/excitation_factors.md
---

# jaxqualin

Cheung's `jaxqualin` fits ringdown waveforms with quasinormal modes using **fixed, free, or
mixed frequencies**, with JAX-accelerated nonlinear least squares, variable projection for
the linear amplitudes, and **stability-based mode selection across varying fit start
times**.

**This repository has three files about the ways that exercise goes wrong**, and this
package is built around the same problem.
`skills/knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md` derives
that a nested linear fit **cannot get worse**, that a two-mode fit to single-mode data
returns an overtone amplitude of `0.3` times the noise, and that the conditioning degrades
by `21` between the peak and `t_0 = 20 M`.
`skills/pitfalls/ringdown/good_qnm_fit_not_qnm_detection.md` and
`skills/pitfalls/ringdown/overtone_start_time_dependence.md` state those as traps.

## Links

| | |
|---|---|
| Repository | https://github.com/mhycheung/jaxqualin |
| PyPI | https://pypi.org/project/jaxqualin/ |
| Documentation | https://mhycheung.github.io/jaxqualin/ |

## Entry point

```python
from jaxqualin.qnmode import mode, mode_free, KerrModel, long_str_to_qnms
from jaxqualin.fit import ...
```

Modes are named by strings, `long_str_to_lmnxs` and `str_to_mode` parse them, and the model
classes are `QNMModel`, `KerrModel`, `model_mode` for fixed frequencies and
`model_mode_free` for free ones.

## Conventions and traps

**`mode_free` is the agnostic fit and it is the point of the package.** Fixing the
frequencies to Kerr values and fitting only amplitudes is the linear problem whose failure
modes layer 07 derives. **Letting the frequencies float instead asks the data what is there**,
which is a genuinely different question and a much harder optimisation. `mode` and
`mode_free` are not two settings of one thing.

**Variable projection is what makes the free fit tractable.** The amplitudes enter linearly
and the frequencies nonlinearly, so VARPRO eliminates the linear parameters analytically and
optimises only over the frequencies. The same technique appears in
[`../gw_eccentricity/SKILL.md`](../gw_eccentricity/SKILL.md)'s rational fitter, and for the
same reason.

**Stability across start times is the package's substitute for a significance.** A mode is
accepted if its recovered frequency and amplitude persist as the fit start time varies.
**That is a real criterion and it is not a detection statistic.** Note the caution
`skills/pitfalls/ringdown/overtone_start_time_dependence.md` derives: instability with start
time can be conditioning rather than physics, and **a badly conditioned fit can be stably
wrong**, so stability is necessary and not sufficient.

**Custom modes exist so that nonlinear modes can be fitted.** `custom_mode` and
`custom_mode_list` allow frequencies that are not Kerr quasinormal modes, which is how
quadratic modes at sums of linear frequencies are searched for.
`skills/ideas/fundamental_physics/black_hole_spectroscopy_programme.md` records why those
are attractive: a sum frequency is far from either parent, so it is **well separated by
construction**, unlike the first overtone which sits `2.2 %` from the fundamental.

**Enable double precision in JAX.** As with every JAX package in this tree, the default is
`float32` and a ringdown fit at that precision will not support the conclusions being drawn
from it.

**Fitted amplitudes depend on the start time by construction**, which
`skills/knowledge/04_black_holes/excitation_factors.md` establishes independently of any
code. The package exposes that dependence rather than hiding it, which is the right design
and puts the interpretation on the user.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `qnmode.py` holds the mode and model
classes and the string parsing, `fit.py` the fitting, `selection.py` the stability-based
mode selection, `postprocess.py` and `plot.py` the results, and `data.py` the waveform
loading.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `f30c5c9`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`jaxqualin/qnmode.py` for the mode model, then `selection.py`, because the selection
criterion is the scientific content.

A good probe: fit a **single-mode** synthetic ringdown plus noise with a two-mode free
model, and check what the second mode does. **It should be rejected by the stability
criterion**, and layer 07 predicts that if it is not rejected its amplitude will sit near
`0.3` times the noise. Running that before trusting any extracted mode is the cheapest
available calibration of the whole pipeline.
