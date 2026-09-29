---
name: ligo-gracedb
description: >
  The Python client for GraceDB, the database every gravitational-wave candidate passes
  through: pipelines upload triggers, gwcelery annotates them, and alerts are issued from
  them. Load this to fetch an event's files or superevent structure programmatically, and
  note that almost everything beyond public events needs credentials.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [multimessenger]
package: ligo-gracedb
mapped_against: "gracedb client at commit 21b78ed, 2026-08-17, read 2026-09-02"
repository: https://git.ligo.org/computing/gracedb/client
repository_access: public
pypi: https://pypi.org/project/ligo-gracedb/
documentation: https://ligo-gracedb.readthedocs.io/
related: [gwcelery, ligo.skymap, gwosc, gwdatafind, gwpy]
knowledge:
  - knowledge/07_detection_and_inference/search_pipeline_architecture.md
  - knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md
  - knowledge/11_multimessenger/sky_localization_and_the_informative_non_detection.md
---

# ligo-gracedb

A Python package for accessing the GraceDB API. GraceDB is the Gravitational-Wave Candidate
Event Database: a candidate lives there from the moment a search pipeline uploads it until
it becomes a public alert or does not.

The repository is the client; GraceDB itself is a separate service.

## Links

| | |
|---|---|
| Repository | https://git.ligo.org/computing/gracedb/client |
| PyPI | https://pypi.org/project/ligo-gracedb/ |
| Documentation | https://ligo-gracedb.readthedocs.io/ |

## The data model is events, superevents and files

| Object | Is |
|---|---|
| Event | One pipeline's trigger |
| Superevent | A cluster of events from different pipelines, taken to be one astrophysical candidate |
| File | Anything attached: sky maps, PSDs, `p_astro`, plots, logs |
| Label | A flag on a superevent, such as data-quality or advocate state |
| VOEvent | The machine-readable alert |

The superevent is the astrophysical object; an event is one pipeline's trigger for it.
[`../gwcelery/SKILL.md`](../gwcelery/SKILL.md) does the clustering, and
`skills/knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md`
explains why more than one pipeline runs.

**Files carry the sky maps.** A superevent accumulates several: BAYESTAR's map within
seconds, a full parameter-estimation map later. They coexist under different filenames, so
fetching "the sky map" requires naming which.

## Conventions and traps

**Most of this needs credentials.** Access is by X.509 certificate, SciTokens or basic
authentication against an LVK account. Only public alerts are available without them. For
public data use [`../gwosc/SKILL.md`](../gwosc/SKILL.md).

**Production, playground and test instances exist at different URLs.** A candidate on the
playground service is not a candidate, and code that defaults to production while you meant
to test is a hazard in the other direction.

**`KAFKA_USAGE.md` documents the Kafka route**, the modern low-latency transport alongside
the REST API.

**GraceDB carries FAR, not significance.** A false alarm rate is per pipeline and per search
configuration, so FARs from different pipelines are not directly comparable, and the
superevent's preferred event determines which FAR is quoted publicly.

**The client is versioned against the server API.** An old client against a new server can
fail in ways that look like permission errors.

**`debian/` and `ligo-gracedb.spec` are packaging**: the client is deployed as a system
package on LVK computing infrastructure, not only as a wheel.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

This map describes commit `21b78ed`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read the `ligo/gracedb/rest.py` client class,
which is the whole API surface, then `KAFKA_USAGE.md`.

Probe: fetch a public superevent and list its files. An "event" is an accumulating folder of
data products rather than a row in a table.
