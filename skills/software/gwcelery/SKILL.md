---
name: gwcelery
description: >
  The low-latency pipeline that turns detector triggers into public alerts: superevent
  clustering, BAYESTAR, source classification, external-trigger coincidence, and the GCN
  circulars themselves. Load this to understand what happens to a candidate after detection,
  which is the part of the observing chain the rest of this tree is quietest about.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [multimessenger, searches]
package: gwcelery
mapped_against: "gwcelery at commit ef971a8, 2026-09-01, read 2026-09-02"
repository: https://git.ligo.org/emfollow/gwcelery
repository_access: public
pypi: https://pypi.org/project/gwcelery/
documentation: https://gwcelery.readthedocs.io/
related: [ligo.skymap, ligo-gracedb, gstlal, pycbc, bayeswave, iDQ, bilby, RIFT]
knowledge:
  - knowledge/11_multimessenger/sky_localization_and_the_informative_non_detection.md
  - knowledge/11_multimessenger/the_distance_inclination_degeneracy_and_alert_vetting.md
  - knowledge/11_multimessenger/counterpart_searches_and_the_galaxy_count.md
  - knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md
  - knowledge/07_detection_and_inference/search_pipeline_architecture.md
---

# gwcelery

**The low-latency pipeline for annotating IGWN events.** `gwcelery` is the orchestration
layer between a search pipeline's trigger and a public alert: it clusters triggers into
superevents, calls localization and classification, checks data quality, looks for external
coincidences, drafts circulars and sends the alert.

**This is the operational half of gravitational-wave astronomy**, and it is the part the
physics literature describes least. `skills/knowledge/07_detection_and_inference/search_pipeline_architecture.md`
ends where this begins.

## Links

| | |
|---|---|
| Repository | https://git.ligo.org/emfollow/gwcelery |
| PyPI | https://pypi.org/project/gwcelery/ |
| Documentation | https://gwcelery.readthedocs.io/ |

## The chain, in `tasks/`

```
  search pipelines (gstlal, pycbc, MBTA, SPIIR, cWB)
                    |
              gracedb.py            upload the trigger
                    |
            superevents.py          cluster triggers across pipelines into ONE event
                    |
      +-------------+-------------+-------------+
      |             |             |             |
  bayestar.py   em_bright.py   p_astro.py   detchar.py
  localize      HasNS, HasRemnant  is it astrophysical?  is the data clean?
      |             |             |             |
      +-------------+------+------+-------------+
                           |
                  external_triggers.py  +  raven.py
                  GRB, neutrino coincidence
                           |
                     orchestrator.py
                           |
              +------------+------------+
              |                         |
         circulars.py               alerts.py
         draft the GCN            send it, via kafka/
                           |
                     inference.py
                     full parameter estimation, later
```

**`superevents.py` is the concept people miss.** Several pipelines find the same signal.
A **superevent** is the cluster, and the alert refers to it, not to any one pipeline's
trigger. `skills/knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md`
covers why coincidence is the statistic; here it is also the data model.

## Conventions and traps

**An alert is provisional and gets superseded.** BAYESTAR's map arrives in seconds,
`inference.py`'s full parameter estimation hours later. **The first sky map and the final one
are different objects**, per [`../ligo.skymap/SKILL.md`](../ligo.skymap/SKILL.md). Any
analysis quoting "the" sky map must say which.

**`em_bright.py` produces `HasNS` and `HasRemnant`**, probabilities that a component was a
neutron star and that matter was ejected. **These are classifier outputs conditioned on a
mass prior and an equation of state**, not measurements. `skills/knowledge/11_multimessenger/what_emits_light_and_what_does_not.md`
derives the underlying physics and how sensitive it is to the tidal-radius coefficient.

**`p_astro.py` is the probability the candidate is astrophysical at all**, and it depends on
the pipeline's background estimate. **`p_astro` and `HasNS` answer different questions** and
multiplying them casually is a mistake.

**`raven.py` is the external-coincidence engine**, and `external_triggers.py` ingests GRB and
neutrino alerts. **A joint significance is not the product of two significances**; the time
and sky overlap have to be folded in, which is what RAVEN does.

**`detchar.py` can veto.** Data-quality state gates an alert, and
[`../iDQ/SKILL.md`](../iDQ/SKILL.md) is the statistic behind part of it. **An event's absence
from the public alert stream is not evidence of absence in the data.**

**`gwskynet.py` is a machine-learned sky-map-based classifier**, distinguishing real events
from glitches using the localization itself.

**`circulars.py` writes human-readable GCN text.** The circular is generated, then reviewed
by the rapid response team; `rrt_utils.py` supports that. **The circular is not the data
product**, and quoting numbers from it rather than from the sky map loses precision.

**Kafka is the modern transport**, `kafka/` and `igwn_alert/`. SCiMMA and GCN Notices are the
public routes.

**`first2years.py` and `first2years_external.py` replay historical events** to test the
pipeline. **A trigger in a `first2years` run is not a detection.**

**This is a Celery application**, so it is a distributed task queue with workers, a broker
and beat schedules, not a script. `conf/` carries per-environment configuration, and running
it meaningfully needs the IGWN infrastructure. **For most users this map is for reading, not
running.**

**`mchirp_estimates.py` and `external_skymaps.py`** supply the quick chirp-mass estimate and
external-instrument sky maps that early classification depends on.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `ef971a8`, and this package changes fast across observing runs. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `tasks/superevents.py` first, because the
superevent is the data model, then `tasks/orchestrator.py`, which is the sequence.

A good probe: trace one task from `orchestrator.py` outward and list every external service
it calls. **The count is the honest measure of what "low latency" costs operationally**, and
it explains why the alert system is a distributed application rather than a program.
