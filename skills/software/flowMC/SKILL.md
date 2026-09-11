---
name: flowMC
description: >
  Normalizing-flow enhanced MCMC: a sampler that learns the target's geometry as it runs and
  uses it to propose, with gradient-based local steps. Load this when a jim run is not
  sampling well, since the sampler is this package rather than jim. Covers the trained
  proposal that can collapse onto one mode, and why convergence here is not the usual
  question.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [parameter_estimation, machine_learning]
package: flowMC
mapped_against: "flowMC at commit b6a06e5, 2025-10-28, read 2026-09-02"
repository: https://github.com/kazewong/flowMC
repository_access: public
pypi: https://pypi.org/project/flowMC/
documentation: https://flowmc.readthedocs.io
related: [jim, ripple, JaxNRSur, bilby, cogwheel]
knowledge:
  - knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md
  - knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md
  - knowledge/12_machine_learning/neural_posterior_estimation_in_practice.md
  - knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md
---

# flowMC

Wong and collaborators' `flowMC` is a **normalizing-flow enhanced sampler**: local
gradient-based moves explore, a normalizing flow is trained on the accumulated samples, and
the trained flow then proposes global jumps. It is written in JAX and is the engine under
[`../jim/SKILL.md`](../jim/SKILL.md).

**A sampling question about a `jim` run is usually a `flowMC` question**, which is why this
map exists separately.

## Links

| | |
|---|---|
| Repository | https://github.com/kazewong/flowMC |
| PyPI | https://pypi.org/project/flowMC/ |
| Documentation | https://flowmc.readthedocs.io |

## Entry point

```python
from flowMC.Sampler import Sampler
from flowMC.resource_strategy_bundle.RQSpline_MALA_PT import RQSpline_MALA_PT_Bundle
```

The **resource-strategy bundle** is the configuration unit: `RQSpline_MALA` pairs a
rational-quadratic spline flow with Metropolis-adjusted Langevin local steps, and the `_PT`
variant adds parallel tempering. `jim` uses the tempered bundle by default.

## Conventions and traps

**It is not a black-box sampler and it is not amortised.** Unlike the networks in
`skills/knowledge/12_machine_learning/`, the flow here is trained **on the target being
sampled, during the run**, so there is no training prior and no out-of-distribution
question. What there is instead is a proposal whose quality changes as the run proceeds.

**A poorly trained flow is inefficient; a collapsed flow is wrong.** If the flow has only
ever seen one mode, its global proposals will only ever suggest that mode, and the chain
can miss the others entirely. **Multimodality is the failure to watch for**, which
`skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md` covers,
and the practical defence is multiple seeds and inspecting the training samples rather than
only the final chain.

**Local moves need gradients, so the likelihood must be differentiable.** That is why the
whole stack around it, [`../ripple/SKILL.md`](../ripple/SKILL.md),
[`../JaxNRSur/SKILL.md`](../JaxNRSur/SKILL.md), `jim`, is written in JAX. **A non-JAX
likelihood cannot use the local sampler**, which changes what the package is doing.

**Enable double precision.** JAX defaults to `float32`, and a gravitational-wave likelihood
at that precision is not adequate; see
`skills/ideas/data_analysis/high_snr_parameter_estimation.md` for how tight the numerical
requirement actually gets.

**Convergence diagnostics are the usual ones and they are necessary here too.** A learned
proposal makes moves cheaper; it does not make an unconverged chain converged. The
acceptance rate of the global moves is the extra diagnostic worth reading, because it
measures how well the flow has learned the target.

**The API has been reorganised.** The `resource` and `resource_strategy_bundle` structure is
recent, and the repository carries a warning banner about stability. **Pin a version** if a
result depends on the configuration.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `Sampler.py` is the driver,
`resource/` holds the components including `logPDF.py`, `optimizer.py` and `states.py`, and
`resource_strategy_bundle/` the ready-made configurations.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `b6a06e5`, and the repository itself warns that the API is in flux. Follow the
protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`src/flowMC/resource_strategy_bundle/RQSpline_MALA_PT.py`, which is the configuration `jim`
actually uses, then `Sampler.py`.

A good probe: sample a deliberately bimodal target with well-separated modes. **If the flow
finds only one, that is the failure mode to know about before trusting it on a posterior
whose shape you do not already know.**
