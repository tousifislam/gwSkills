---
name: nessai
description: >
  Williams' nested sampling with normalizing flows: a learned proposal replaces rejection
  sampling inside the likelihood contour, which is where ordinary nested sampling becomes
  expensive in high dimension. Load this as the bilby sampler to reach for when dynesty
  stalls, and note that the flow is trained during the run, so it is a learned proposal and
  not amortized inference.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [parameter_estimation, machine_learning]
package: nessai
mapped_against: "nessai at commit fe11c84, 2026-06-29, read 2026-09-02"
repository: https://github.com/mj-will/nessai
repository_access: public
pypi: https://pypi.org/project/nessai/
documentation: https://nessai.readthedocs.io/
related: [dynesty, bilby, flowMC, jim, pesummary, ripple]
knowledge:
  - knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md
  - knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md
  - knowledge/12_machine_learning/amortized_inference_and_the_training_prior.md
  - knowledge/12_machine_learning/neural_posterior_estimation_in_practice.md
---

# nessai

Nested Sampling with Artificial Intelligence. `nessai` keeps the nested sampling algorithm
and uses a normalizing flow to draw new live points.

Nested sampling must sample from the prior restricted to the region above the current
likelihood threshold. In low dimension rejection sampling works; in fifteen dimensions with
strong degeneracies the acceptance rate collapses, the same limit
[`../dynesty/SKILL.md`](../dynesty/SKILL.md) addresses with better ellipsoids. `nessai`
instead learns the shape of that region with a flow and proposes from the flow.

## Links

| | |
|---|---|
| Repository | https://github.com/mj-will/nessai |
| PyPI | https://pypi.org/project/nessai/ |
| Documentation | https://nessai.readthedocs.io/ |

## It is a learned proposal, not amortized inference

`skills/knowledge/12_machine_learning/amortized_inference_and_the_training_prior.md` covers
amortized methods, where a network is trained once across many events and then applied to a
new one in seconds, inheriting the training prior as a hard constraint.

In `nessai` the flow is trained during the run, on that run's own live points, and used only
as a proposal. The likelihood is still evaluated in full, and the nested sampling correctness
argument is unchanged. A badly trained flow makes the run slow or inefficient; it does not
bias the posterior, because proposals are corrected for.

The failure mode is therefore efficiency, not correctness, and
`skills/knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md` says
how to measure it. Compare with [`../flowMC/SKILL.md`](../flowMC/SKILL.md) and
[`../jim/SKILL.md`](../jim/SKILL.md), which use flows differently again.

## Conventions and traps

**Reparameterisations.** They decide whether the flow can learn. `reparameterisations/` maps
physical parameters into a space the flow handles well: angles become periodic
representations, bounded parameters get transformed, distances get rescaled. A flow asked to
learn a sharp boundary or a wrapped angle in raw coordinates does badly, so look here first
when efficiency is poor.

**Flow families.** `flows/` carries RealNVP, masked autoregressive flows, and neural spline
flows, `realnvp.py`, `maf.py`, `nsf.py`. They differ in expressiveness and cost, and the
default is not always right for a strongly multimodal posterior.

**Second algorithm.** `proposal/importance.py` and `samplers/` hold an
importance-nested-sampling variant alongside the standard flow-guided nested sampler. The two
have different diagnostics; check which one a result came from.

**`experimental/`.** Do not build a published analysis on it without reading it.

**PyTorch backend.** The usual determinism and device caveats apply. Set seeds explicitly if a
run must be reproducible.

**Cost.** Training happens repeatedly during the run, so wall-clock time is not dominated by
likelihood evaluations as in a classical run. On a cheap likelihood `nessai` can be slower
than `dynesty`; its advantage appears when the likelihood is expensive and the acceptance rate
would otherwise be tiny.

**Stopping.** `stopping_criteria.py` is explicit and separable, as in `dynesty`. Same caution:
a run that stopped is not a run that converged.

**bilby.** It plugs into bilby as a sampler, which is how most gravitational-wave users meet
it, so [`../bilby/SKILL.md`](../bilby/SKILL.md) governs the priors and likelihood.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

This map describes commit `fe11c84`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `proposal/flowproposal/` first, then
`reparameterisations/`.

A good probe: run the same problem with the default reparameterisations and with none, and
compare the acceptance rate. The gap measures what the reparameterisations contribute, and it
is usually larger than the gap between flow architectures.
