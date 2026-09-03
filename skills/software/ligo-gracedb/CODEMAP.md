# ligo-gracedb: module guide

**Provenance.** Read at commit `21b78ed`, 2026-08-17, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins**, and note the client is versioned against a
server API this repository does not contain.

## Layout

| Path | Role |
|---|---|
| `ligo/gracedb/` | The client package |
| `docs/` | readthedocs sources |
| `KAFKA_USAGE.md` | **The Kafka transport, documented separately** |
| `debian/`, `ligo-gracedb.spec` | System packaging |
| `requirements-*.txt` | Split dev, doc and test requirements |

## The client

The public surface is a REST client class exposing, broadly:

| Area | Operations |
|---|---|
| Events | Create, retrieve, search, update |
| Superevents | Create, retrieve, search, add and remove events |
| Files | Upload, download, list |
| Labels | Add, remove, list |
| Logs | Write and read the event log |
| VOEvents | Create and retrieve alerts |
| EMObservations | Record follow-up observations |

**`EMObservations` is worth noticing**: the database records what telescopes did in
response, so the follow-up campaign is part of the event record rather than external to it.

## Authentication

X.509 certificates, SciTokens, or basic authentication. Service selection between production,
playground and test instances is by base URL. **The default is production.**

## Reading order

1. `ligo/gracedb/rest.py`, the client class
2. `KAFKA_USAGE.md`
3. `docs/`, for the operation list in prose
