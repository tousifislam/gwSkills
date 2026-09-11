---
name: JaxNRSur
description: >
  Numerical-relativity surrogate waveforms reimplemented in JAX, NRHybSur3dq8 and NRSur7dq4,
  so a surrogate can be differentiated and batched. Load this when a gradient or a GPU batch
  of surrogate waveforms is needed. Covers what a direct JAX port shares with the original,
  how it differs from a neural emulator of the same model, and the data files it still needs.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling]
package: jaxnrsur
mapped_against: "JaxNRSur at commit 6839d7c, 2025-08-14, read 2026-09-02"
repository: https://github.com/kazewong/JaxNRSur
repository_access: public
pypi: none
documentation: repository README
related: [gwsurrogate, jax-nrsur7dq4-nn, ripple, jim, flowMC]
knowledge:
  - knowledge/03_waveform_modelling/surrogates_and_the_numerical_relativity_error_floor.md
  - knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md
  - knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md
  - knowledge/03_waveform_modelling/twisting_up_and_its_limits.md
---

# JaxNRSur

`JaxNRSur` reimplements the **numerical-relativity surrogates in JAX**: `NRHybSur3dq8` and
`NRSur7dq4`, with the empirical-interpolation predictors, splines and spin-weighted
harmonics that evaluating them requires.

**Two packages in this tree accelerate `NRSur7dq4` and they do different things.** This one
is a **direct port**: the same empirical interpolation, the same fit data, evaluated in JAX.
[`../jax-nrsur7dq4-nn/SKILL.md`](../jax-nrsur7dq4-nn/SKILL.md) is a **neural emulator**, a
network trained to reproduce the model's output. **The port inherits the original's accuracy
exactly; the emulator adds an approximation error of its own**, and which you want depends
on whether you need the model or a fast approximation of it.

## Links

| | |
|---|---|
| Repository | https://github.com/kazewong/JaxNRSur |
| PyPI | not on PyPI, install from the repository |
| Documentation | repository README |

## Entry point

```python
from jaxnrsur.NRSur7dq4 import NRSur7dq4Model
model = NRSur7dq4Model()
h = model.get_waveform(time, params)
```

`NRHybSur3dq8.py` is the aligned-spin counterpart.

## Conventions and traps

**Enable double precision.** Same as every JAX package here: `jax_enable_x64` before use, or
the surrogate's quoted accuracy is not what you are getting.
`skills/knowledge/03_waveform_modelling/surrogates_and_the_numerical_relativity_error_floor.md`
records that the best surrogates now sit at a mismatch near `2e-5`, which single precision
cannot represent meaningfully across a long waveform.

**The parameter box is inherited unchanged.** `NRSur7dq4` covers mass ratio up to `4` and
spin magnitudes to `0.8`; `NRHybSur3dq8` reaches mass ratio `8` in three dimensions.
**A port does not extend a box**, and
`skills/knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md`
derives why those limits exist: `2.85` training points per dimension in seven dimensions,
on the largest catalogue ever assembled. Outside the box the interpolant extrapolates
smoothly and wrongly.

**Fit data are still required and are not in the repository.** `DataLoader.py` fetches or
loads the surrogate's HDF5 coefficients, the same data
[`../gwsurrogate/SKILL.md`](../gwsurrogate/SKILL.md) uses. **A fresh environment needs the
data before it can produce a waveform.**

**`EIMPredictor.py` is the mechanism worth reading.** Empirical interpolation is what makes
a surrogate fast: a small set of nodes reconstructs the whole waveform.
`skills/knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md`
covers it, and reading the two together is the quickest way to understand what a surrogate
is doing.

**Precession is handled by the same twisting construction as the original**, so
`skills/knowledge/03_waveform_modelling/twisting_up_and_its_limits.md` applies unchanged,
including that a rotation cannot change `ell`.

**Agreement with `gwsurrogate` is a claim to verify, not an assumption.** It is an
independent implementation of a published model.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `NRSur7dq4.py` and `NRHybSur3dq8.py` are
the models, `EIMPredictor.py` and `PolyPredictor.py` the interpolation, `Spline.py` and
`Kernels.py` the numerics, `Harmonics.py` the spin-weighted harmonics, and `DataLoader.py`
the coefficient files.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `6839d7c`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`src/jaxnrsur/EIMPredictor.py` for the mechanism, then the model file you intend to use.

A good probe: evaluate `NRSur7dq4` here and in `gwsurrogate` at the same parameters and
compute the mismatch in double precision. **It should sit far below the model's own quoted
error**; anything larger is a port discrepancy rather than a modelling one.
