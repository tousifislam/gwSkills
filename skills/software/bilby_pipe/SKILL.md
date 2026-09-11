---
name: bilby_pipe
description: >
  Turns a single ini file into a complete, submittable bilby parameter-estimation workflow:
  data generation, analysis jobs, HTCondor DAG, post-processing and sky maps. Load this
  before running production inference or reading someone else's analysis configuration.
  Covers the ini file as the scientific record, the generation and analysis split, and the
  defaults that are choices rather than conventions.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [parameter_estimation]
package: bilby_pipe
mapped_against: "bilby_pipe at commit be6c770, 2026-09-01, from git.ligo.org, read 2026-09-02"
repository: https://git.ligo.org/lscsoft/bilby_pipe
repository_access: public
pypi: https://pypi.org/project/bilby-pipe/
documentation: https://lscsoft.docs.ligo.org/bilby_pipe/master/index.html
related: [bilby, gwpy, pycbc, cogwheel, gwpopulation]
knowledge:
  - knowledge/07_detection_and_inference/search_pipeline_architecture.md
  - knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md
  - knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md
  - knowledge/11_multimessenger/sky_localization_and_the_informative_non_detection.md
---

# bilby_pipe

`bilby_pipe` is the **production wrapper around `bilby`**. It takes one `ini` file and
generates the whole workflow: fetch and condition the data, split the analysis across
jobs, build an HTCondor DAG, then merge results, run post-processing and produce sky maps.

**The reason it belongs in this tree is the ini file.** For a published `bilby` result,
the ini is the analysis: the waveform, the priors, the sampler settings, the PSD, the
segment and the calibration are all in it. **Reading someone's ini is faster and more
reliable than reading their methods section.**

## Links

| | |
|---|---|
| Repository | https://git.ligo.org/lscsoft/bilby_pipe |
| PyPI | https://pypi.org/project/bilby-pipe/ |
| Documentation | https://lscsoft.docs.ligo.org/bilby_pipe/master/index.html |

**The GitHub mirror `lscsoft/bilby_pipe` is stale.** **[verified]** 2026-09-02: its head
commit is from August 2021 while the LIGO GitLab repository is current and PyPI is at
`1.9.2`. This map was built from the GitLab source.

## Entry point

```
bilby_pipe config.ini
bilby_pipe config.ini --submit
```

Under the hood the workflow splits into two executables that are worth knowing by name:

| stage | module | does |
|---|---|---|
| generation | `data_generation.py` | fetch strain, estimate the PSD, write a pickle |
| analysis | `data_analysis.py` | run the sampler on that pickle |

## Conventions and traps

**Generation and analysis are separate jobs and separate failure modes.** The generation
step fixes the data, the PSD and the segment; the analysis step only samples. **A rerun of
the analysis does not re-fetch the data**, so a suspected data problem needs the generation
step rerun, and a cached pickle will happily be reused.

**The PSD is estimated in the generation step and then frozen.** Whatever the PSD length,
method and segment were, they are baked in before the sampler runs. Two analyses of the
same event with different PSD settings are different analyses, which is the point
`skills/knowledge/07_detection_and_inference/search_pipeline_architecture.md` makes about
pipelines generally.

**Defaults in the ini are choices.** The prior file, the waveform approximant, the
reference frequency, the sampler and its settings, the duration and the minimum frequency
all have defaults, and every one of them is a scientific decision. **An ini that omits a
key is not silent about it; it is asserting the default.**

**Distance and time markers matter for the sky map.** `ligo_skymap.py` produces the
localization, and the caution in
`skills/knowledge/11_multimessenger/sky_localization_and_the_informative_non_detection.md`
applies: a map is conditional on which detectors were included, and a non-detecting
detector carries information only if it is in the analysis.

**`pp_test.py` is the calibration check and it is not optional for a new configuration.**
A probability-probability test over injections is what establishes that the posteriors have
correct coverage; see
`skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md`.
**A pipeline that has never been PP-tested has not been validated**, however many events it
has analysed.

**`gracedb.py` pulls event configuration from GraceDB**, which means an ini can be
partially generated from an alert. Convenient, and it means the effective configuration is
not entirely in the file you are reading.

**Injections are created separately.** `create_injections.py` writes the injection file;
the ini then points at it. A reproduction needs both.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `main.py` builds the DAG,
`data_generation.py` and `data_analysis.py` are the two job types, `input.py` and
`parser.py` define what an ini may contain, `pp_test.py` validates, `ligo_skymap.py` and
`plot.py` post-process, and `gracedb.py` connects to alerts.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `be6c770`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`bilby_pipe/parser.py` first, because it is the authoritative list of every option an ini
may set and therefore of every choice a published analysis made, then `input.py` for how
those become the run.

A good probe: generate a DAG without submitting and read the resulting job arguments. **The
expanded command lines are the analysis, stated more completely than the ini.**
