# Rapid alerts

**What happens to a candidate after it is found.** A search pipeline produces a trigger; a
telescope somewhere decides whether to point. Everything between those two moments is
infrastructure, and it is the part of the observing chain the physics literature describes
least.

`skills/knowledge/07_detection_and_inference/search_pipeline_architecture.md` ends where this
begins.

## The chain

```
   strain data
        |
   gwdatafind (proprietary)  /  gwosc (public)
        |
   search pipelines: gstlal, pycbc, pycWB, gwIAS-HM
        |
   ligo-gracedb  <-- every trigger is uploaded here
        |
   gwcelery: superevent clustering
        |         one astrophysical candidate, many pipeline opinions
        |
   +----+--------+---------+----------+
   |             |         |          |
 bayestar     em_bright  p_astro   detchar
 ligo.skymap  HasNS      is it     is the data
 seconds      HasRemnant  real?     clean?
   |             |         |          |
   +-------------+----+----+----------+
                      |
              raven: external coincidence
                     GRB, neutrino
                      |
              circulars + alerts  -->  telescopes
                      |
              full parameter estimation, hours later
              bilby / RIFT / pycbc.inference / games-rapid-pe
                      |
              a second, better sky map
```

| Package | Role |
|---|---|
| [`../gwdatafind/SKILL.md`](../gwdatafind/SKILL.md) | Where are the frame files, for proprietary data |
| [`../gwosc/SKILL.md`](../gwosc/SKILL.md) | The same, for public data, no credentials |
| [`../ligo-gracedb/SKILL.md`](../ligo-gracedb/SKILL.md) | The database every candidate passes through |
| [`../gwcelery/SKILL.md`](../gwcelery/SKILL.md) | The orchestration: clustering, annotation, alerting |
| [`../ligo.skymap/SKILL.md`](../ligo.skymap/SKILL.md) | BAYESTAR, and the sky map format itself |
| [`../games-rapid-pe/SKILL.md`](../games-rapid-pe/SKILL.md) | Full parameter estimation in seconds, by importance sampling |
| [`../iDQ/SKILL.md`](../iDQ/SKILL.md) | The data-quality statistic that can gate an alert |

## Three things that are easy to get wrong

**A sky map is three-dimensional.** The quoted "90% area" is a marginal. Comparing areas
between events without their distances is not a comparison, per
`skills/knowledge/11_multimessenger/counterpart_searches_and_the_galaxy_count.md`, because
the searchable volume is what sets how many galaxies an observer must visit.

**There is more than one sky map per event.** BAYESTAR's arrives in seconds from the
pipeline's matched-filter output alone; a parameter-estimation map arrives hours later from
posterior samples. **They are different objects.** An analysis quoting "the" sky map must say
which.

**A superevent is not an event.** Several pipelines find the same signal; the superevent is
the cluster, and the alert refers to it. FAR is per pipeline, so the publicly quoted FAR is
that of the superevent's preferred event.

## Where this connects to the rest of the tree

| Direction | Goes to |
|---|---|
| What the searches upstream are doing | `skills/knowledge/07_detection_and_inference/search_pipeline_architecture.md` |
| Whether a non-detection is informative | `skills/knowledge/11_multimessenger/sky_localization_and_the_informative_non_detection.md` |
| Why distance and inclination are entangled | `skills/knowledge/11_multimessenger/the_distance_inclination_degeneracy_and_alert_vetting.md` |
| Whether the source could emit light at all | `skills/knowledge/11_multimessenger/what_emits_light_and_what_does_not.md` |
| The kilonova the alert is chasing | `skills/knowledge/11_multimessenger/kilonova_timescales_and_the_opacity_split.md` |
| Sampling efficiency, for the rapid-PE claim | `skills/knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md` |

## What is not mapped here

**GraceDB itself is a service**, and only its client is mapped. The MBTA and SPIIR search
pipelines that also feed it have no maps. GCN, SCiMMA and the Kafka brokers that carry public
alerts are external services. `ligo-followup-advocate`, which drafts circular text, and the
`igwn-alert` client are not mapped separately, the latter appearing inside `gwcelery`.
