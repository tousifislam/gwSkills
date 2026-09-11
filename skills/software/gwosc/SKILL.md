---
name: gwosc
description: >
  The client for the Gravitational Wave Open Science Center: find public datasets, look up an
  event's GPS time and detectors, and get strain file URLs without credentials. Load this
  when the analysis must be reproducible by anyone, and note that catalogue and version are
  arguments, not details, because an event appears in several with different parameters.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [data_access]
package: gwosc
mapped_against: "gwosc client at commit 9b72b79, 2026-07-13, read 2026-09-02"
repository: https://git.ligo.org/gwosc/client
repository_access: public
pypi: https://pypi.org/project/gwosc/
documentation: https://gwosc.readthedocs.io
related: [gwpy, gwdatafind, pycbc, bilby, ligo-gracedb, gwpopulation]
knowledge:
  - knowledge/07_detection_and_inference/search_pipeline_architecture.md
  - knowledge/07_detection_and_inference/hierarchical_population_inference.md
  - knowledge/12_machine_learning/conditioning_on_the_noise_and_the_analysis_settings.md
---

# gwosc

**A Python interface to the GW Open Science data archive.** It is the public counterpart of
[`../gwdatafind/SKILL.md`](../gwdatafind/SKILL.md): the same discovery problem, against the
open archive, **with no credentials required**.

**This is the package that makes an analysis reproducible by someone outside the
collaboration**, which is why it belongs in a skill set for agents.

## Links

| | |
|---|---|
| Repository | https://git.ligo.org/gwosc/client |
| PyPI | https://pypi.org/project/gwosc/ |
| Documentation | https://gwosc.readthedocs.io |

## Entry point

```python
from gwosc import datasets, locate

datasets.find_datasets(type="events")          # what exists
datasets.event_gps("GW150914")                 # when
datasets.event_detectors("GW150914")           # which detectors
datasets.event_at_gps(gps, tol=1)              # reverse lookup
locate.get_event_urls("GW150914")              # strain files
```

`timeline.py` gives detector observing segments; `urls.py` and `api/` are the layers beneath.

## Catalogue and version are arguments for a reason

**The single most important convention here.** `event_gps`, `event_segment`,
`event_detectors` and `find_datasets` all take `catalog=` and `version=`.

**An event appears in more than one catalogue**, GWTC-1, GWTC-2, GWTC-2.1, GWTC-3 and
onward, **with different parameters and sometimes different significance**, because each is a
reanalysis. **Omitting the catalogue means taking whatever the archive defaults to**, which
is not a stable choice across releases.

`skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md` derives
why this bites hardest in population work: **a population analysis must fix its catalogue**,
because the selection function belongs to the catalogue and not to the events.

**Versions exist within a catalogue too.** A version bump can change a GPS time slightly or
a detector list.

## Conventions and traps

**`find_datasets(type=...)` covers more than events.** Runs, catalogues and events are all
datasets, and `_run_datasets`, `_catalog_datasets` and `_event_datasets` are the three
internal paths. **A "dataset" is not necessarily an event.**

**`event_at_gps(gps, tol=1)` has a tolerance and it is one second.** Reverse lookup near a
boundary can miss or can match the wrong event; widen deliberately rather than by accident.

**Strain files come in sample rates and durations.** 4 kHz and 16 kHz, 32-second and
4096-second files. **Choosing 4 kHz for a high-frequency study, or a short file for a long
BNS signal, are both quiet errors**, and the URL list is where the choice is made.

**Open data is a specific calibration.** The archive publishes a particular strain product;
`conditioning_on_the_noise_and_the_analysis_settings.md` records that calibration and
conditioning choices move an analysis. **A public reanalysis and a collaboration analysis of
the same event are not guaranteed to be running on identical strain.**

**`timeline.py` answers "was the detector observing".**
`skills/knowledge/11_multimessenger/sky_localization_and_the_informative_non_detection.md`
records that a non-detection carries information; establishing that a detector was **on** is
the precondition for that argument.

**The host is configurable**, `host=DEFAULT_URL` throughout, and `pagesize` controls
pagination. Large queries paginate, and a truncated result looks like a small archive.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `9b72b79`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`datasets.py`, which is the whole conceptual surface, then `locate.py`.

A good probe: call `event_gps` for one event with two different `catalog` arguments and
compare. **Where they differ is the reanalysis**, and seeing that once is enough to make
`catalog=` a parameter you always set.
