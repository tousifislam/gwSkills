# gwModels — Code Map

> **Provenance.** Mapped against gwModels 0.2.0, repository state of 2026-08-03.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
gwModels/
├── pyproject.toml
├── gwmodels_setup_data.py               # data download/setup script
├── gwModels/
│   ├── __init__.py                      # exports all submodules
│   ├── frameworks/
│   │   ├── base.py                      # base waveform framework class
│   │   ├── gwnrhme.py                  # NR higher-mode eccentric framework
│   │   └── gwnrxhme.py                 # NR cross-mode higher-mode eccentric framework
│   ├── waveforms/
│   │   ├── eccentric_hm.py             # eccentric higher-mode waveform model
│   │   └── externals/
│   │       ├── bhpt_models.py           # BHPT surrogate wrappers
│   │       ├── lal_models.py            # LALSuite waveform wrappers
│   │       ├── nrsur_models.py          # NR surrogate wrappers
│   │       └── seob_models.py           # SEOBNR wrappers
│   ├── dynamics/
│   │   ├── gwEccEvNS.py                 # non-spinning eccentric evolution
│   │   ├── gwEccEvNSv2.py              # v2 non-spinning eccentric evolution
│   │   └── gwEccEvolve.py              # general eccentric orbit evolution
│   ├── remnants/
│   │   ├── HBR_mass_spin.py            # Hofmann-Barausse-Rezzolla mass/spin fits
│   │   ├── HLZ_kick.py                 # Hofmann-Lousto-Zlochower kick fits
│   │   ├── UIB2016_mass_spin.py        # UIB2016 mass/spin fits
│   │   ├── IW2025_kick_gpr.py          # Islam-Wadekar 2025 GPR kick model
│   │   ├── IW2025_kick_nonprecessing.py # non-precessing kick model
│   │   ├── IW2025_kick_precessing.py   # precessing kick model
│   │   └── remnant_utils.py            # shared remnant utilities
│   ├── ecc_measures/
│   │   ├── ecc_from_modulations.py     # eccentricity from amplitude modulations
│   │   ├── ecc_from_omega.py           # eccentricity from orbital frequency
│   │   ├── initial_eccentricity.py     # initial eccentricity estimators
│   │   ├── pn_eccentricity.py          # PN-based eccentricity
│   │   └── plotting.py                 # eccentricity diagnostic plots
│   └── utils/
│       ├── alignment.py                 # waveform alignment
│       ├── compute_local_peaks.py      # local peak detection
│       ├── constants.py                # physical constants
│       ├── features.py                 # waveform feature extraction
│       ├── metrics.py                  # mismatch and error metrics
│       └── rcparams.py                # matplotlib styling
├── tests/                               # pytest suite (dynamics, ecc, frameworks, remnants, utils)
├── tutorials/                           # Jupyter notebooks
└── docs/                                # Sphinx documentation
```

## Module guide

### `frameworks/` — waveform model frameworks
Base class and concrete implementations for constructing complete waveform models. `gwnrhme` implements NR higher-mode eccentric waveforms; `gwnrxhme` extends with cross-mode content.

### `waveforms/` — waveform generation
`eccentric_hm.py` provides the eccentric higher-mode waveform model. `externals/` wraps external packages (BHPT surrogates, LALSuite, NR surrogates, SEOBNR) behind a uniform interface.

### `dynamics/` — orbital dynamics
Eccentric binary orbital evolution using PN equations. `gwEccEvNS` and `gwEccEvNSv2` handle non-spinning systems; `gwEccEvolve` covers the general case.

### `remnants/` — remnant property models
Published fitting formulas for remnant mass, spin, and kick velocity. Includes HBR (Hofmann-Barausse-Rezzolla), HLZ (Hofmann-Lousto-Zlochower), UIB2016, and IW2025 (Islam-Wadekar, GPR-based and precessing kicks).

### `ecc_measures/` — eccentricity measurement
Tools for measuring eccentricity from waveforms: frequency-based, modulation-based, and PN-based estimators.

### `utils/` — shared utilities
Waveform alignment, peak finding, physical constants, feature extraction, mismatch metrics, and plot styling.

## Dependencies

**Hard:** numpy, scipy, matplotlib, gwtools

**Optional:**
- `lal`: lalsuite
- `surrogates`: gwsurrogate
- `seob`: pyseobnr
- `kicks`: scikit-learn, torch, nflows (for IW2025 GPR/normalizing-flow kick models)

## Entry points

```python
import gwModels

# Remnant properties
from gwModels.remnants.HBR_mass_spin import *
from gwModels.remnants.IW2025_kick_precessing import *

# Waveform generation via external models
from gwModels.waveforms.externals.nrsur_models import *

# Eccentricity measurement
from gwModels.ecc_measures.ecc_from_omega import *

# Orbital dynamics
from gwModels.dynamics.gwEccEvolve import *
```
