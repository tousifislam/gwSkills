---
name: jim
description: >
  JAX-based gravitational-wave parameter estimation driven by normalizing-flow enhanced
  MCMC, with heterodyned and marginalized likelihoods. Load this before running GPU
  inference on a compact binary or comparing a flow-based sampler against a classical one.
  Covers the heterodyne reference point that must be good enough, the marginalization
  variants that change what the posterior is over, and the JAX precision default that
  silently ruins a long waveform.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [parameter_estimation]
package: jimgw
mapped_against: "jim at commit 3d01168, 2025-07-24, read 2026-09-02"
repository: https://github.com/kazewong/jim
repository_access: public
pypi: https://pypi.org/project/jimgw/
documentation: https://jim.readthedocs.io
related: [cogwheel, bilby, pycbc, jax-nrsur7dq4-nn, ringdown]
knowledge:
  - knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md
  - knowledge/07_detection_and_inference/matched_filtering_optimality.md
  - knowledge/12_machine_learning/neural_posterior_estimation_in_practice.md
  - knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md
---

# jim

Wong and collaborators' `jim` (package name `jimgw`) performs compact-binary parameter
estimation in JAX, sampling with `flowMC`: a normalizing-flow enhanced MCMC that learns the
target's geometry as it runs. The whole likelihood is differentiable and `jit`-compilable,
which makes gradient-based proposals and GPU batching possible.

`skills/knowledge/12_machine_learning/neural_posterior_estimation_in_practice.md` describes
amortised networks that learn the posterior before the data arrive; `jim` still evaluates the
likelihood, so it has no training prior, and its speed comes from gradients and hardware
rather than from amortisation.

## Links

| | |
|---|---|
| Repository | https://github.com/kazewong/jim |
| PyPI | https://pypi.org/project/jimgw/ |
| Documentation | https://jim.readthedocs.io |

## Entry point

```python
from jimgw.core.jim import Jim
from jimgw.core.single_event.likelihood import HeterodynedTransientLikelihoodFD

jim = Jim(likelihood, prior, sample_transforms=..., likelihood_transforms=...)
jim.sample(key)
samples = jim.get_samples()
```

`Jim`'s docstring calls it the master class for interfacing with `flowMC`: the physics is in
the likelihood and the prior, and `Jim` wires them to the sampler.

## Conventions and traps

**Enable double precision in JAX before anything else.** JAX defaults to `float32`, and a
compact-binary phase accumulated over thousands of cycles in single precision is not
accurate enough. This applies to every JAX package in this tree.

**The heterodyned likelihood needs a nearby reference waveform.**
`HeterodynedTransientLikelihoodFD` builds a relative-binning grid around a reference
parameter point and evaluates the likelihood as a correction to it. If the reference is far
from the peak, the approximation degrades where the posterior lives, and the failure is a
biased posterior rather than an error. Check the reference point, and check it again after
changing the prior.

**The marginalized likelihoods change what the posterior is over.**
`TimeMarginalizedLikelihoodFD`, `PhaseMarginalizedLikelihoodFD` and the combined
`PhaseTimeMarginalizedLikelihoodFD` integrate out coalescence time, phase, or both. The
returned samples then have no time or phase dimension, and reconstructing them is a separate
step. Phase marginalization assumes a dominant-mode waveform: with higher modes the phase
does not factor out, so the marginalized likelihood is wrong rather than approximate.

**`sample_transforms` and `likelihood_transforms` differ.** The first changes the
coordinates the sampler explores, the degeneracy-removing move of
`skills/knowledge/07_detection_and_inference/degeneracy_removing_coordinates_and_folding.md`;
the second changes the parameters handed to the likelihood. Confusing them produces a
posterior in the wrong coordinates.

**`flowMC` is a learned sampler.** The flow is trained during sampling, and a poorly trained
flow gives proposals that are inefficient rather than wrong. A flow that has collapsed onto
one mode will not find the others, the multimodality failure that
`skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md`
covers. Run more than one seed.

**GPU is an optional extra**, `jax[cuda]`, installed separately.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). In short: `core/jim.py` is the sampler interface,
`core/single_event/likelihood.py` the likelihood family, `core/single_event/detector.py`
and `data.py` the data handling, `core/prior.py` and `transforms.py` the parameter space,
and `run/` a declarative runner with a library of standard configurations.

## Falling back to exploration

This map describes commit `3d01168`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `src/jimgw/core/single_event/likelihood.py`
first, since the class chosen there determines what the run means, then `core/jim.py`.

`run/library/IMRPhenomPv2_standard_cbc.py` is a complete worked configuration. Probe: run a
known injection with and without the heterodyned likelihood and confirm the posteriors agree;
if they do not, suspect the reference point first.
