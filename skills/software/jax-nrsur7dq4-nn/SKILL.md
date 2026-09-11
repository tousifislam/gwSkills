---
name: jax-nrsur7dq4-nn
description: >
  JAX neural-network emulator of the NRSur7dq4 precessing surrogate, jit and vmap
  compatible, with a bilby parameter-estimation layer and a GPU-resident likelihood
  server. Load this when you need many NRSur7dq4 waveforms rather than one, or when
  moving a precessing analysis onto a GPU. Covers the parameter ordering and spin
  frame, the reference-frequency spin solvers that are the subtle part, the model
  weights that are not bundled, and the fact that it is not yet on PyPI.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling, machine_learning, parameter_estimation]
package: jax_nrsur7dq4_nn
mapped_against: "jax-nrsur7dq4-nn 0.1.0, commit 94b4686, 2026-07-29, read 2026-09-02"
repository: https://github.com/mpuerrer/jax-nrsur7dq4-nn
repository_access: public
pypi: none
documentation: repository README
related: [gwsurrogate, BHPTNRSurrogate, gwModels, bilby, lalsuite]
knowledge:
  - knowledge/03_waveform_modelling/surrogates_and_the_numerical_relativity_error_floor.md
  - knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md
  - knowledge/03_waveform_modelling/twisting_up_and_its_limits.md
  - knowledge/12_machine_learning/neural_posterior_estimation_in_practice.md
---

# jax-nrsur7dq4-nn

Pürrer's `jax-nrsur7dq4-nn` **emulates `NRSur7dq4` with trained neural networks in
JAX**, so the model becomes `jit`- and `vmap`-compatible and thousands of waveforms can
be evaluated in one GPU kernel. The README reports about `5` times faster than the
original per waveform on CPU, and far more when batched on GPU.

**Read what it is and is not.** `NRSur7dq4` is the seven-dimensional precessing
surrogate whose training set is `1528` simulations, which
`skills/knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md`
shows is `2.85` points per dimension. **This package makes that model faster. It does
not extend its box**, and the same file records the general version of that point: a
neural surrogate buys comparable accuracy and speed, not more coverage. The parameter
range, the accuracy and the mass-ratio limit of `NRSur7dq4` are inherited unchanged.

`skills/ideas/waveform_modelling/faster_high_accuracy_waveforms.md` is where this sits
in the argument: emulation is an acceleration whose accuracy cost is a parameter-space
fit error, which is the expensive kind rather than the cheap kind.

## Links

| | |
|---|---|
| Repository | https://github.com/mpuerrer/jax-nrsur7dq4-nn |
| PyPI | not on PyPI, install from the repository |
| Documentation | repository README |

**[verified]** 2026-09-02: the README says `pip install jax-nrsur7dq4-nn`, and **no
such project exists on PyPI** under that name or its normalisations. Install from the
repository instead. Extras named in the README are `[gpu]`, `[pe]` and `[dev]`; `[pe]`
pulls in `bilby`, `gwsurrogate` and `lalsuite`.

## Entry point

```python
from jax_nrsur7dq4_nn import NRSur7dq4NNModel
import jax.numpy as jnp

model = NRSur7dq4NNModel(M_total_Msun=60.0, dist_mpc=400.0)
params = jnp.array([1.5, 0.1, 0.0, 0.3, -0.1, 0.0, 0.2])   # q, chiA xyz, chiB xyz
hp, hc = model(params)
```

Three interfaces, in order of how much control they give:

| | |
|---|---|
| `NRSur7dq4NNModel` | physical strain on a physical time grid, SI units |
| `NRSur7dq4NNModelGeometric` | geometric units, time in `M`, dimensionless strain |
| `generate_waveform` | one-shot, returns `(times_s, hp, hc)`, optional `f_low` cut |

## Conventions and traps

**The parameter vector is `[q, chiAx, chiAy, chiAz, chiBx, chiBy, chiBz]`**, seven
numbers, spins as Cartesian components. Getting the order wrong produces a valid
waveform for a different binary.

**The spins are specified at the start of the waveform, not at a reference
frequency.** This is the subtle part of the package and the reason `fref.py` and
`forward_remap.py` exist. `find_input_spins_at_fref`, `find_input_spins_at_fref_Hz` and
`find_input_spins_at_tref` solve for the input spins that give requested spins at a
reference frequency or time, by Newton iteration in pure JAX.
**A precessing analysis that passes reference-frequency spins straight in as input
spins is analysing a different system**, and the error grows with how much the spins
precess, so it is smallest exactly where it is easiest to miss.

**Amplitude convention follows gwsurrogate and LALSuite**, which the README states
explicitly. That makes it directly comparable with [`../gwsurrogate/SKILL.md`](../gwsurrogate/SKILL.md),
and it is worth confirming rather than assuming when comparing against anything else.

**Model weights are not in the repository.** They are resolved from the environment
variable `JAX_NRSUR7DQ4_NN_H5`, or from a directory under the user's home. **A fresh
environment will not produce a waveform until the weights are fetched**, and the
failure is a file-not-found rather than anything about physics.

**The core and the parameter-estimation layer have different dependencies.** The core
needs only `jax`, `equinox`, `h5py`, `lineax` and `jaxtyping`. Importing
`jax_nrsur7dq4_nn.pe` requires the `[pe]` extra, which pulls in `bilby`, `gwsurrogate`
and `lalsuite`. Keep them separate: the point of the core is the small dependency
surface.

**Enable double precision in JAX.** JAX defaults to single precision, and a waveform
phase accumulated over thousands of cycles in `float32` will not survive the comparison
you are about to make. This applies to every JAX package in this tree.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `model.py` holds the two model
classes, `nn_forward.py` the network evaluation, `fref.py` and `forward_remap.py` the
spin solvers, `assembly.py` builds modes into strain, and `pe/` is the bilby layer with
a GPU likelihood server.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map
describes version `0.1.0` at commit `94b4686`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `src/jax_nrsur7dq4_nn/__init__.py`,
whose docstring is the clearest statement of the public surface, then `model.py`, then
`fref.py` if spins are involved. Check the version with

```python
import jax_nrsur7dq4_nn
print(jax_nrsur7dq4_nn.__version__)
```

**The best probe is the one the package ships.** `tests/golden_cases.py` and
`tests/test_golden_waveform.py` hold stored reference waveforms, and
`tests/test_comparison.py` compares against `gwsurrogate` directly. Run those before
trusting a result, since they answer the only question that matters for an emulator:
how far is it from the model it emulates.
