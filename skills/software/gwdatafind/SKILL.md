---
name: gwdatafind
description: >
  The data discovery client: given an observatory, a frame type and a time range, it returns
  the URLs of the frame files holding that strain. Load this before any analysis on
  proprietary data, and read the frame-type section, because choosing the wrong type is how
  an analysis silently runs on the wrong calibration.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [data_access]
package: gwdatafind
mapped_against: "gwdatafind at commit bfee335, 2026-05-08, read 2026-09-02"
repository: https://git.ligo.org/gwdatafind/gwdatafind
repository_access: public
pypi: https://pypi.org/project/gwdatafind/
documentation: https://gwdatafind.readthedocs.io
related: [gwpy, gwosc, pycbc, gstlal, bilby_pipe, ligo-gracedb]
knowledge:
  - knowledge/07_detection_and_inference/search_pipeline_architecture.md
  - knowledge/12_machine_learning/conditioning_on_the_noise_and_the_analysis_settings.md
---

# gwdatafind

The GWDataFind data discovery client answers one question: where are the frame files for a
given observatory, frame type and time interval. It does not read them;
[`../gwpy/SKILL.md`](../gwpy/SKILL.md) does that.

## Links

| | |
|---|---|
| Repository | https://git.ligo.org/gwdatafind/gwdatafind |
| PyPI | https://pypi.org/project/gwdatafind/ |
| Documentation | https://gwdatafind.readthedocs.io |

## Entry point

```python
from gwdatafind import find_urls, find_types, find_times, find_latest

find_observatories()                        # H, L, V ...
find_types(site="H")                        # H1_HOFT_C00, H1_R, ...
find_times(site="H", frametype="H1_HOFT_C00")
find_urls("H", "H1_HOFT_C00", start, end)   # the answer
find_latest("H", "H1_HOFT_C00")             # for low latency
```

`ping` checks the server. `python -m gwdatafind` is the command-line form.

## Frame types and calibration

`H1_HOFT_C00` is the online calibration, produced in real time. `C01`, `C02` and later are
offline recalibrations. They differ at the level that
`skills/knowledge/12_machine_learning/conditioning_on_the_noise_and_the_analysis_settings.md`
records as changing an analysis.

Naming a frame type is a calibration choice, usually made without saying so. Reproducing a
published result requires the frame type, not just the GPS times, and papers frequently
omit it.

Raw types such as `H1_R` carry the full channel set including auxiliary channels; strain
types carry `h(t)`. Asking for the wrong one wastes large amounts of IO or returns data with
no strain channel in it.

## Conventions and traps

**Credentials.** Most data behind this is proprietary. The server requires LVK
credentials, X.509 or SciTokens. For public data use [`../gwosc/SKILL.md`](../gwosc/SKILL.md),
the same idea against the open archive.

**Gaps and `on_missing`.** `find_urls` takes `on_missing="ignore"` by default in the
internal helper, so a short URL list, returned with no warning raised, is a gap in the
data, not an error. An analysis that assumes contiguity will be wrong about its own
duration; check the returned coverage against the requested interval.

**URLs are not paths.** They may be `file://`, `gsiftp://` or others depending on the server
and site, and `scheme` selects. Code that assumes local files breaks off-site.

**Protocol versions.** `_api_mod` and `_api_func` in `api/` dispatch between protocol
versions, and `_document_default_api` writes the default into the docstrings. The default
API version can change between releases.

**`find_latest`** is the low-latency entry point, used where an analysis follows the data
rather than requesting a past interval.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

This map describes commit `bfee335`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `ui.py`, which is the whole public API, then
`api/` if the protocol version matters.

Probe: call `find_types` for one site and read the list. The number of frame types shows
that "the strain data" is a family of products rather than one.
