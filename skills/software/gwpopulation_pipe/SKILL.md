---
name: gwpopulation_pipe
description: >
  Turns a population analysis into a submittable workflow: collect per-event posteriors,
  build the selection function from injections, run the hierarchical inference, and
  post-process. Load this before running or reading a production population analysis.
  Covers the ini file as the analysis record, the injection set that defines the selection
  function, and the posterior collection step where most of the assumptions enter.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [populations]
package: gwpopulation_pipe
mapped_against: "gwpopulation_pipe at commit 88c2e29, 2026-07-23, from git.ligo.org, read 2026-09-02"
repository: https://git.ligo.org/RatesAndPopulations/gwpopulation_pipe
repository_access: public
pypi: https://pypi.org/project/gwpopulation-pipe/
documentation: https://docs.ligo.org/RatesAndPopulations/gwpopulation_pipe
related: [gwpopulation, gravpop, bilby, bilby_pipe, CHIMERA]
knowledge:
  - knowledge/07_detection_and_inference/hierarchical_population_inference.md
  - knowledge/08_black_hole_astrophysics/merger_rate_densities.md
  - knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md
  - knowledge/08_black_hole_astrophysics/formation_channels.md
---

# gwpopulation_pipe

The workflow layer over [`gwpopulation`](../gwpopulation/SKILL.md), in the same relation
that [`bilby_pipe`](../bilby_pipe/SKILL.md) stands to `bilby`: one configuration file
produces a complete, submittable population analysis.

**Where it earns its own map is the two steps that are not the inference**: collecting the
per-event posteriors, and building the selection function from an injection set. Those are
where a population result's assumptions actually enter.

## Links

| | |
|---|---|
| Repository | https://git.ligo.org/RatesAndPopulations/gwpopulation_pipe |
| PyPI | https://pypi.org/project/gwpopulation-pipe/ |
| Documentation | https://docs.ligo.org/RatesAndPopulations/gwpopulation_pipe |

## Entry point

```
gwpopulation_pipe config.ini
```

with the stages exposed as separate executables: collection, then analysis, then
post-processing and plotting.

## Conventions and traps

**The posterior collection step reweights, and the reweighting is a choice.** Per-event
posteriors were produced under a **sampling prior**, and the population likelihood needs
them under a common reference. **Dividing by the wrong prior is a silent error** that
biases every hyperparameter, and it is the trap layer 07's sources record as the
sampling-prior division. Read the collection configuration before trusting a result.

**The injection set defines the selection function and therefore the answer.**
`vt_helper.py` builds the sensitivity estimate from a set of injections, and that set
carries its own waveform, its own detector network and its own observing run. **A population
analysis inherits every assumption of its injection campaign**, and the campaign is usually
described somewhere other than the population paper.

**The effective sample size of the injection sum is a hard limit.** With too few surviving
injections at a given hyperparameter point, the selection integral is noise, and the
posterior drifts toward wherever the noise is smallest. `gwpopulation`'s
`maximum_uncertainty` machinery is what guards this; **the pipeline needs it switched on,
not merely available.**

**Which events are included is a scientific choice made in the ini.** A signal-to-noise or
false-alarm-rate threshold defines the population being inferred, and it must match the
threshold used to generate the injection set. **A mismatch between the two is a selection
function for a different experiment.**

**`data_simulation.py` and `create_injections.py` make the validation possible.** A
population pipeline that has never recovered a simulated population with known
hyperparameters has not been validated, which is the population-level analogue of the
probability-probability test in
[`../bilby_pipe/SKILL.md`](../bilby_pipe/SKILL.md).

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `parser.py` is the option surface,
`vt_helper.py` the selection function, `data_simulation.py` and `create_injections.py` the
validation tools, `pesumary_plot.py` and `review.py` the post-processing.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `88c2e29`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`gwpopulation_pipe/parser.py` for every option a population analysis can set, then
`vt_helper.py`, because the selection function is where most of the difference between two
population papers lives.

A good probe: run the pipeline on a simulated population from `data_simulation.py` and
confirm the known hyperparameters are recovered **with** the selection function and biased
**without** it. That contrast is the whole subject.
