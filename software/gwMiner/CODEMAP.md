# gwMiner — Code Map

> **Provenance.** Mapped against unversioned, repository state of 2025-07-28.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
gwMiner/
├── gwMiner/
│   ├── __init__.py                      # loads .env, adds TEOB/gwModeller/gwModels to path, re-exports
│   ├── core/
│   │   ├── file_manager.py             # file I/O and path management
│   │   ├── filter_harmonics.py         # harmonic filtering for waveform decomposition
│   │   ├── fourier_harmonics.py        # Fourier-based harmonic analysis
│   │   └── svd_harmonics.py            # SVD-based harmonic decomposition
│   ├── seob/
│   │   ├── seob_svd_harmonics.py       # SVD harmonics for SEOB waveforms
│   │   └── waveform_generation.py      # SEOB waveform generator
│   └── teob/
│       ├── teob_svd_harmonics.py       # SVD harmonics for TEOB waveforms
│       ├── teob_svd_vs_filter.py       # comparison: SVD vs filter decomposition
│       └── waveform_generation.py      # TEOB waveform generator
└── tutorials/                           # Jupyter notebooks
```

## Module guide

### `core/` — harmonic analysis
Decomposes gravitational waveforms into harmonic components using three methods: Fourier harmonics, SVD-based decomposition, and band-pass filtering. `file_manager.py` handles data I/O.

### `seob/` — SEOBNR waveform analysis
Generates SEOBNR waveforms and applies SVD harmonic decomposition to extract modulation structure.

### `teob/` — TEOBResumS waveform analysis
Generates TEOBResumS waveforms and applies SVD harmonic decomposition. Includes SVD vs filter comparison tools.

## Dependencies

**Hard:** numpy, scipy, matplotlib, python-dotenv

**Runtime:** requires .env file with paths to TEOBRESUMS_PYTHON, GWMODELLER, GWMODEL; imports gwModeller, gwModels, EOBRun_module at init time.

## Entry points

```python
import gwMiner

from gwMiner.core.svd_harmonics import *
from gwMiner.teob.waveform_generation import *
```
