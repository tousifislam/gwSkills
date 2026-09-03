# gwosc: module guide

**Provenance.** Read at commit `9b72b79`, 2026-07-13, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.**

## Layout

| Path | Role |
|---|---|
| `gwosc/datasets.py` | **The conceptual surface**: what exists, and event metadata |
| `gwosc/locate.py` | Strain file URLs |
| `gwosc/timeline.py` | Detector observing segments |
| `gwosc/urls.py` | URL construction and filtering |
| `gwosc/api/` | HTTP layer |
| `gwosc/utils.py` | |
| `docs/` | readthedocs sources |

## `datasets.py`

| Function | Role |
|---|---|
| `find_datasets(...)` | **Runs, catalogues and events** |
| `event_gps(event, catalog=None, version=None, host=DEFAULT_URL, ...)` | Merger GPS time |
| `event_segment(...)` | The available data segment around an event |
| `event_detectors(event, catalog=None, version=None, ...)` | Which detectors |
| `event_at_gps(gps, host=DEFAULT_URL, tol=1, ...)` | **Reverse lookup, one-second tolerance** |
| `_run_datasets`, `_catalog_datasets`, `_event_datasets` | The three dataset kinds |
| `_iter_datasets`, `_match_dataset`, `_match_event_dataset` | Matching and iteration |
| `_event_metadata` | The raw metadata record |

**`catalog` and `version` appear on nearly every public function.** That repetition is the
API telling you they are not optional in practice.

## Reading order

1. `datasets.py:find_datasets`, then `event_gps`
2. `locate.py`
3. `timeline.py`
4. `urls.py`, when a sample rate or duration question arises
