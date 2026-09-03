# gwdatafind: module guide

**Provenance.** Read at commit `bfee335`, 2026-05-08, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.**

## Layout

| Path | Role |
|---|---|
| `gwdatafind/ui.py` | **The public API** |
| `gwdatafind/api/` | Protocol versions, dispatched at call time |
| `gwdatafind/io.py` | Response handling |
| `gwdatafind/utils.py` | Credentials and helpers |
| `gwdatafind/__main__.py` | Command-line form |
| `docs/`, `debian/`, `rpm/` | Documentation and system packaging |

## `ui.py`

| Function | Role |
|---|---|
| `ping(...)` | Is the server reachable |
| `find_observatories(...)` | Which sites the server knows |
| `find_types(...)` | **Frame types available**, per site |
| `find_times(...)` | Time coverage for a type |
| `find_url(...)` | One URL |
| `find_urls(...)` | **The main call** |
| `find_latest(...)` | Most recent frame, for low latency |
| `get(url, ...)`, `get_json(...)` | Raw request helpers |
| `_url(...)`, `_get_urls(qurl, scheme=None, on_missing="ignore", ...)` | Internals |

**`on_missing="ignore"` is the default in `_get_urls`.** Missing data yields a shorter list
rather than an exception.

## `api/`

`_api_mod(api)` and `_api_func(api, name)` select the protocol implementation;
`_document_default_api` injects the default into docstrings so the rendered documentation
matches whichever version is current.

## Reading order

1. `ui.py`, all of it
2. `api/`, if a protocol version question arises
3. `utils.py`, for credentials
