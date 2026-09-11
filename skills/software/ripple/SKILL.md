---
name: ripple
description: >
  Differentiable frequency-domain waveforms in JAX, TaylorF2 through IMRPhenomD and
  IMRPhenomPv2, written so a likelihood built on them can be differentiated and jit
  compiled. Load this when a gradient of a waveform is needed. Covers the single-precision
  default that quietly ruins a long waveform, and what "differentiable" costs in coverage.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling, parameter_estimation]
package: ripple
mapped_against: "ripple at commit 41a64d4, 2024-04-29, read 2026-09-02"
repository: https://github.com/kazewong/ripple
repository_access: public
pypi: none
documentation: repository README
related: [jim, flowMC, JaxNRSur, jax-nrsur7dq4-nn, lalsuite]
knowledge:
  - knowledge/03_waveform_modelling/phenomenological_construction.md
  - knowledge/02_binary_dynamics/taylor_approximants.md
  - knowledge/03_waveform_modelling/stationary_phase_and_the_time_domain_families.md
  - knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md
---

# ripple

Wong and collaborators' `ripple` reimplements frequency-domain waveform models in **JAX**,
so that a likelihood built on them is **differentiable and `jit`-compilable**. It ships
`TaylorF2`, `IMRPhenomD` and `IMRPhenomPv2`.

**Differentiability is the whole point and it is not a performance feature.** It is what
allows gradient-based samplers ([`../flowMC/SKILL.md`](../flowMC/SKILL.md)), analytic Fisher
matrices, and optimisation over waveform parameters. A LALSuite waveform cannot supply a
gradient without finite differences, and
`skills/ideas/data_analysis/high_snr_parameter_estimation.md` derives why finite differences
on a waveform become delicate as the signal-to-noise ratio rises.

## Links

| | |
|---|---|
| Repository | https://github.com/kazewong/ripple |
| PyPI | not on PyPI, install from the repository |
| Documentation | repository README |

## Entry point

```python
from ripple.waveforms import IMRPhenomD
hp, hc = IMRPhenomD.gen_IMRPhenomD_hphc(frequencies, params, f_ref)
```

`ripple/waveforms/` holds one module per model, with `_utils` companions carrying the fits
and coefficients.

## Conventions and traps

**Enable double precision before anything else.**
```python
from jax import config; config.update("jax_enable_x64", True)
```
JAX defaults to `float32`. A compact-binary phase accumulated over thousands of cycles in
single precision will not agree with LALSuite and will not support a mismatch claim.
**This is the single most common way to get quietly wrong answers from any JAX waveform
package**, and it applies equally to `JaxNRSur`, `jim` and `jaxqualin`.

**Reimplementation means the reference is LALSuite, and agreement is a claim to check.**
These are independent implementations of published models, so **verify against
`lalsimulation` at the parameters you care about** rather than assuming. That comparison is
also the honest way to establish how much double precision matters for your case.

**The model coverage is deliberately small.** Three models against LALSuite's dozens, and no
eccentricity, no numerical-relativity surrogate, no higher modes beyond what the models
carry. **Differentiability was bought by rewriting, so coverage grows one model at a
time.** [`../JaxNRSur/SKILL.md`](../JaxNRSur/SKILL.md) is the surrogate counterpart.

**`IMRPhenomD_QNMdata.py` carries the ringdown fits.** Those are the same
final-mass-and-spin and quasinormal fits layer 04 covers, embedded as coefficients. If a
remnant convention question arises, it is answered there rather than in the waveform module.

**The reference frequency is a parameter and it is a convention.** `f_ref` sets where the
spins and the phase are defined; mixing conventions between packages is the trap the
`surfinBH` and `jax-nrsur7dq4-nn` maps record for the precessing case.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `waveforms/` holds one module per model
with `_utils` companions, `noise.py` the noise curves, `constants.py` the units, and
`typing.py` the array types.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `41a64d4`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`src/ripple/waveforms/IMRPhenomD.py` alongside
`skills/knowledge/03_waveform_modelling/phenomenological_construction.md`, since the code is
the ansatz that file describes.

A good probe: generate `IMRPhenomD` here and in `lalsimulation` at the same parameters and
compute the mismatch, **first in single precision and then in double**. The difference
between those two numbers is the argument for the `x64` flag, and it is more persuasive than
being told.
