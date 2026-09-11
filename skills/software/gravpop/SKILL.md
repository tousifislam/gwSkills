---
name: gravpop
description: >
  Population inference designed for features at the edges of a bounded domain, splitting
  the likelihood into an analytic sector evaluated exactly with truncated Gaussian mixtures
  and a sampled sector done by Monte Carlo. Load this before inferring a population feature
  near a boundary, such as a spin pile-up at zero or a mass cutoff. Covers why Monte Carlo
  population likelihoods fail near edges and what the split buys.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [populations]
package: gravpop
mapped_against: "gravpop at commit 3b2cadf, 2025-11-14, read 2026-09-02"
repository: https://github.com/potatoasad/gravpop
repository_access: public
pypi: https://pypi.org/project/gravpop/
documentation: https://potatoasad.github.io/gravpop/
related: [gwpopulation, gwpopulation_pipe, CHIMERA, bilby]
knowledge:
  - knowledge/07_detection_and_inference/hierarchical_population_inference.md
  - knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md
  - knowledge/08_black_hole_astrophysics/formation_channels.md
  - knowledge/08_black_hole_astrophysics/merger_rate_densities.md
---

# gravpop

`gravpop` performs population inference with a specific target: **features in narrow
regions near the edges of a bounded domain**. A spin magnitude pile-up at zero, a mass
cutoff, an aligned-spin excess at `chi_eff = 0`, all live where the ordinary Monte Carlo
population likelihood is worst.

**The problem it solves is a sample-efficiency problem.** The population likelihood is a
Monte Carlo sum over each event's posterior samples reweighted to the population. Near a
boundary, a narrow population feature overlaps only a handful of samples, so the sum is
dominated by a few points and the likelihood becomes noise. That is the same effective
sample size failure that
`skills/knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md`
quantifies, appearing in a different analysis.

## Links

| | |
|---|---|
| Repository | https://github.com/potatoasad/gravpop |
| PyPI | https://pypi.org/project/gravpop/ |
| Documentation | https://potatoasad.github.io/gravpop/ |

## Entry point

```python
import gravpop
```

The workflow is: represent each event's posterior as a **truncated Gaussian mixture**, then
split the population model into an analytic sector, evaluated in closed form against those
mixtures, and a sampled sector done by Monte Carlo as usual.

## Conventions and traps

**The split is the method and it is a modelling decision.** Components of the population
model written as truncated normals go in the analytic sector and are evaluated exactly;
everything else falls back to Monte Carlo. **Which components you place where changes the
accuracy, not just the speed**, so the split is part of the analysis and belongs in a
methods description.

**Each event's posterior is refitted as a truncated Gaussian mixture.** That fit is an
approximation with its own error, upstream of everything. **A poor mixture fit is
indistinguishable from a population feature**, so the fit quality needs checking per event
rather than in aggregate.

**This is the boundary case, not a general replacement.** For a population feature well
inside the domain, [`../gwpopulation/SKILL.md`](../gwpopulation/SKILL.md) is the standard
tool and the analytic machinery buys nothing. Reach for `gravpop` when the science question
is about an edge.

**Bounded domains are bounded for physical reasons, and the boundary is a prior.** A spin
magnitude cannot exceed one and a mass ratio cannot exceed unity by definition, but a
lower mass cutoff is a model. **A feature detected at a boundary that was imposed rather
than physical is a feature of the prior**, which is the trap
`skills/pitfalls/parameter_estimation/prior_dominated_posterior.md` derives at the
single-event level and which compounds hierarchically.

**Selection effects still apply.** Nothing about the analytic sector removes the need for a
selection function; see
`skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md`.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `models/` holds the population models,
`sampler/` the inference machinery and priors, `post_processing/posterior.py` the results,
and `utils/` the truncated-normal machinery, the data reading and the vmap helpers.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `3b2cadf`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`gravpop/models/` to see which components are analytic, since that is the method, then
`gravpop/utils/` for the truncated-normal machinery.

A good probe: analyse a simulated population with a known narrow feature at a boundary
using both `gravpop` and `gwpopulation`. **The difference is the point of the package**,
and if there is none, the feature was not near enough to an edge to need it.
