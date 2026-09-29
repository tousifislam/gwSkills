---
name: gwMiner
description: >
  Decomposes eccentric binary waveforms into harmonic components by three independent
  methods (Fourier, SVD, band-pass filtering), with generators and comparison tools for
  SEOBNR and TEOBResumS waveforms. Load this when extracting modulation or harmonic
  structure from eccentric waveforms, or comparing SVD against filter-based decomposition.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling]
package: gwMiner
mapped_against: "unversioned, repository state of 2025-07-28"
repository: https://github.com/tousifislam/gwMiner
repository_access: restricted
pypi: none
documentation: repository tutorials/
related: [gwModeller, gwModels, teobresums, pyseobnr, gwAgent]
---

# gwMiner

Eccentric waveforms carry modulation on the orbital timescale on top of the secular
inspiral. `gwMiner` separates the two in three different ways, so each decomposition can
be checked against the others.

## Links

| | |
|---|---|
| Repository | https://github.com/tousifislam/gwMiner (access-controlled at time of mapping) |
| PyPI | not on PyPI |
| Install | add the checkout to `PYTHONPATH` |
| Import | `import gwMiner` |
| Documentation | `tutorials/` in the repository |

## What it is for

| Task | Where to go |
|---|---|
| SVD harmonic decomposition | `core.svd_harmonics` |
| Fourier harmonic analysis | `core.fourier_harmonics` |
| Band-pass filter decomposition | `core.filter_harmonics` |
| TEOBResumS waveforms and their harmonics | `teob/` |
| SEOBNR waveforms and their harmonics | `seob/` |
| SVD versus filter comparison | `teob.teob_svd_vs_filter` |

## Minimal use

```python
import gwMiner
from gwMiner.core.svd_harmonics import *
from gwMiner.teob.waveform_generation import *
```

## Conventions and traps

- **Import side effects.** `import gwMiner` reads a `.env` file and
  puts TEOBResumS, `gwModeller` and `gwModels` on `sys.path` from paths named there. With
  no `.env`, or with stale paths in it, the import fails or binds to the wrong checkout
  with no warning raised. Check what got imported:
  `print(gwModeller.__file__, gwModels.__file__)` after importing `gwMiner`.
- The `.env` variables (`TEOBRESUMS_PYTHON`, `GWMODELLER`, `GWMODEL`) are paths on the
  machine running the package and must be set per machine.
- SVD and filter decompositions do not agree in general, and neither is ground truth; the
  comparison module quantifies the disagreement.

## Structure

`CODEMAP.md` in this directory maps the three decomposition methods and the two
model-specific subpackages.

## Falling back to exploration

Mapped against an unversioned checkout (repository state of 2025-07-28).

```python
import gwMiner
print(gwMiner.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, or you are about to say this package cannot do something. Check the
`.env`-driven imports first; most failures here are configuration, not code.
