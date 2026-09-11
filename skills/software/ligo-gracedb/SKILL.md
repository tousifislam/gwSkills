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

**A Python package for accessing the GraceDB API.** GraceDB is the Gravitational-Wave
Candidate Event Database: the single place a candidate lives from the moment a search
pipeline uploads it until it becomes a public alert or does not.

**The repository is the client, not the server.** GraceDB itself is a separate service.

## Links

| | |
|---|---|
| Repository | https://git.ligo.org/computing/gracedb/client |
| PyPI | https://pypi.org/project/ligo-gracedb/ |
| Documentation | https://ligo-gracedb.readthedocs.io/ |

## The data model is events, superevents and files

| Object | Is |
|---|---|
| **Event** | One pipeline's trigger |
| **Superevent** | A cluster of events from different pipelines, taken to be one astrophysical candidate |
| **File** | Anything attached: sky maps, PSDs, `p_astro`, plots, logs |
| **Label** | A flag on a superevent, such as data-quality or advocate state |
| **VOEvent** | The machine-readable alert |

**The superevent is the astrophysical object; the event is a pipeline's opinion of it.**
[`../gwcelery/SKILL.md`](../gwcelery/SKILL.md) is what does the clustering, and
`skills/knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md`
is why more than one pipeline runs at all.

**Files are how sky maps travel.** A superevent accumulates several: BAYESTAR's map within
seconds, a full parameter-estimation map later. **They coexist under different filenames**,
so fetching "the sky map" requires naming which.

## Conventions and traps

**Most of this needs credentials.** Access is by X.509 certificate, SciTokens or basic
authentication against an LVK account. **Public alerts are available without them**, and
everything else is not, which makes this map more useful for reading the shape of the system
than for running against it. For public data use
[`../gwosc/SKILL.md`](../gwosc/SKILL.md).

**There is a service hierarchy and it is easy to hit the wrong one.** Production, playground
and test instances exist at different URLs. **A candidate on the playground service is not a
candidate**, and code that defaults to production while you meant to test is a real hazard
in the other direction.

**`KAFKA_USAGE.md` documents the Kafka route**, which is the modern low-latency transport
alongside the REST API.

**FAR, not significance, is what GraceDB carries.** A false alarm rate is per pipeline and
per search configuration. **Comparing FARs across pipelines is not comparing like with
like**, and the superevent's preferred event determines which FAR is quoted publicly.

**The client is versioned against the server API.** An old client against a new server can
fail in ways that look like permission errors.

**`debian/` and `ligo-gracedb.spec` are packaging**, which is a signal about how this is
deployed: as a system package on LVK computing infrastructure, not only as a wheel.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `21b78ed`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read the
`ligo/gracedb/rest.py` client class, which is the whole API surface, then `KAFKA_USAGE.md`.

A good probe: fetch a public superevent and list its files. **The number and variety is the
useful surprise**, and it makes concrete that an "event" is an accumulating folder of data
products rather than a row in a table.
