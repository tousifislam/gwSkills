---
name: gwpopulation
description: >
  Hierarchical Bayesian population inference for compact binaries, with mass, spin and
  redshift models and a selection-function correction, running on numpy, cupy or jax
  through a switchable backend. Load this before fitting a population or interpreting a
  population result. Covers the backend switch that must happen before models are used,
  the selection function that is not optional, and the effective-sample-size diagnostics
  that decide whether a likelihood is converged.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [populations]
package: gwpopulation
mapped_against: "gwpopulation at commit b3a34f9, 2026-07-17, read 2026-09-02"
repository: https://github.com/ColmTalbot/gwpopulation
repository_access: public
pypi: https://pypi.org/project/gwpopulation/
documentation: https://colmtalbot.github.io/gwpopulation/
related: [bilby, CHIMERA, gravpop, cogwheel, gwGenealogy]
knowledge:
  - knowledge/07_detection_and_inference/hierarchical_population_inference.md
  - knowledge/08_black_hole_astrophysics/merger_rate_densities.md
  - knowledge/08_black_hole_astrophysics/formation_channels.md
  - knowledge/12_machine_learning/end_to_end_population_inference.md
---

# gwpopulation

Talbot and collaborators' `gwpopulation` is the standard implementation of **hierarchical
Bayesian population inference** for compact binaries: given per-event posterior samples and
an injection set, infer the hyperparameters of the mass, spin and redshift distributions.

`skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md`
establishes the formalism. **This package is where its two traps become code**: the
selection function is a constructor argument rather than a requirement, and the Monte
Carlo variance of the likelihood is something you must check rather than something the
sampler tells you about.

## Links

| | |
|---|---|
| Repository | https://github.com/ColmTalbot/gwpopulation |
| PyPI | https://pypi.org/project/gwpopulation/ |
| Documentation | https://colmtalbot.github.io/gwpopulation/ |

## Entry point

```python
import gwpopulation

gwpopulation.set_backend("jax")          # do this FIRST

from gwpopulation.hyperpe import HyperparameterLikelihood
from gwpopulation.models.mass import SinglePeakSmoothedMassDistribution

likelihood = HyperparameterLikelihood(
    posteriors=..., hyper_prior=..., selection_function=...)
```

## Conventions and traps

**`set_backend` must run before the models are used, not after.** `SUPPORTED_BACKENDS` is
`["numpy", "cupy", "jax"]`, and the backend swaps the array and scipy modules the models
call: `numpy`/`scipy`, `cupy`/`cupyx.scipy`, or `jax.numpy`/`jax.scipy`. **Switching after
objects have been built leaves them holding the old module**, and the symptom is a type
error deep inside a model rather than a clear message about backends.

**The selection function is optional in the signature and not in the statistics.** Without
it the inferred population is the population of **detected** sources, not the astrophysical
one. `skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md`
gives the argument; `vt.py` is where the correction lives here.

**The likelihood is a Monte Carlo estimate and its variance matters.**
`HyperparameterLikelihood` exposes `ln_likelihood_and_variance`, `maximum_uncertainty` and
`_selection_function_with_uncertainty` precisely because a hyperparameter point where the
per-event or injection sums are dominated by a few samples gives a likelihood that is
noise. **A run that silently wanders into that region produces a posterior shaped by the
sampling error rather than by the data**, and the diagnostics exist to catch it.

**Mass models come in conditioned and paired flavours, and they are different physics.**
`models/mass.py` carries both the `p(m1) p(m2|m1)` construction and pairing-function
constructions. They encode different statements about how a binary forms; see
`skills/knowledge/08_black_hole_astrophysics/formation_channels.md`.

**Spin models are in the effective or the component parameterisation**, and a result quoted
in one is not directly comparable to the other. `conversions.py` is the mapping.

**Redshift evolution and the rate are separable and often conflated.** `models/redshift.py`
carries the shape; the absolute rate needs the inhomogeneous Poisson treatment that layer
07's sources note is not included in the population-shape likelihood.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `hyperpe.py` is the likelihood,
`models/` holds mass, spin, redshift and interpolated models, `vt.py` the selection
function, `backend.py` the array-module switch, `conversions.py` the parameterisation
maps, and `experimental/` the newer interfaces.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `b3a34f9`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`gwpopulation/hyperpe.py` first, since every other module feeds it, then `vt.py`, then the
model you intend to use.

A good probe: run the likelihood on a population you generated yourself with a known
hyperparameter, with and without the selection function, and confirm that only the
corrected version recovers the truth. **That difference is the whole subject.**
