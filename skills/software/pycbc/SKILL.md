---
name: pycbc
description: >
  PyCBC: waveform generation, matched filtering, PSDs, detector geometry, template banks,
  injections, and a Bayesian inference framework, built on TimeSeries and FrequencySeries
  containers. Load this before computing a match or overlap, generating a template bank,
  building a PSD, or running a matched-filter search.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [searches, parameter_estimation, waveform_modelling]
package: pycbc
mapped_against: "PyCBC 2.11.0"
repository: https://github.com/gwastro/pycbc
repository_access: public
pypi: https://pypi.org/project/PyCBC/
documentation: https://pycbc.org/pycbc/latest/html/
related: [lalsuite, cogwheel]
---

# PyCBC

The analysis-side counterpart to LALSuite: where LAL generates a waveform, PyCBC filters
it against data. For this tree its most used corner is `pycbc.filter.match`, and the
behaviour of that one function has consequences that are documented in detail in the
[`mismatch_in_practice`](../../knowledge/07_detection_and_inference/mismatch_in_practice.md) skill.
Read that skill before quoting a mismatch number.

## Links

| | |
|---|---|
| Repository | https://github.com/gwastro/pycbc |
| PyPI | https://pypi.org/project/PyCBC/ |
| Install | `pip install pycbc` |
| Import | `import pycbc` |
| Documentation | https://pycbc.org/pycbc/latest/html/ |

## What it is for

| Task | Where to go |
|---|---|
| Generate a template | `pycbc.waveform.get_td_waveform`, `get_fd_waveform` |
| Match, overlap, SNR series | `pycbc.filter.{match,overlap,matched_filter,sigma}` |
| PSDs, analytic and estimated | `pycbc.psd` (aLIGO, Virgo, CE, ET, LISA) |
| Coloured noise | `pycbc.noise.gaussian` |
| Detector geometry and antenna patterns | `pycbc.detector` |
| Template banks | `pycbc.tmpltbank` |
| Injections into strain | `pycbc.inject`, `pycbc.strain` |
| Parameter estimation | `pycbc.inference` |
| Catalog access | `pycbc.catalog` |
| Parameter conversions | `pycbc.conversions`, `pycbc.pnutils` |

## Minimal use

```python
from pycbc.waveform import get_td_waveform
from pycbc.filter import match
from pycbc.psd import aLIGOZeroDetHighPower

hp, hc = get_td_waveform(approximant="IMRPhenomD", mass1=30, mass2=30,
                         delta_t=1.0 / 4096, f_lower=20, distance=1)
m, idx = match(hp, hp, psd=psd, low_frequency_cutoff=20.0)
```

## Conventions and traps

- **`match` aligns on the discrete sample grid by default.** That leaves a mismatch floor
  around `1.7e-3` at half-sample offset. Any accuracy claim below about `1e-3` is
  measuring the time grid unless sub-sample interpolation is enabled, which lowers the
  floor by a factor of roughly 75. This is the single most consequential trap in the
  package, and it is covered with numbers in `skills/knowledge/07_detection_and_inference/mismatch_in_practice.md`.
- Masses are in solar masses and distances in megaparsecs, unlike raw LALSimulation. Both
  interfaces are reachable from the same script.
- `low_frequency_cutoff` changes the answer. A match without a stated `f_low` and PSD is
  not a number anyone can reproduce.
- `TimeSeries` and `FrequencySeries` carry `epoch` and `delta_t`/`delta_f`. Operations
  between series with different lengths or sample rates raise, which is a feature; the
  temptation to strip to numpy arrays discards exactly the metadata that makes the result
  correct.
- The `Array` type is GPU-transparent through a scheme system. Code that works on CPU can
  behave differently under a CUDA scheme.

## Structure

`CODEMAP.md` in this directory is an abbreviated map: the submodule table plus the key
interfaces for waveforms, filtering, and data types. PyCBC has roughly forty submodules
and the map does not attempt all of them.

## Falling back to exploration

Mapped against **PyCBC 2.11.0**.

```python
import pycbc
print(pycbc.version.version if hasattr(pycbc, "version") else pycbc.__file__)
from pycbc.waveform import td_approximants
print(td_approximants())     # the authoritative approximant list
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something. PyCBC's own documentation is good and current; for this package it
is a reasonable second stop after the source.
