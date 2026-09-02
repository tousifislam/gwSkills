# BHPTutils — Code Map

> **Provenance.** Mapped against unversioned, repository state of 2024-11-17.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
BHPTutils/
├── __init__.py
├── bhpt_utils/
│   ├── __init__.py                      # re-exports core, denoise, memory, nrcalib, data_handling
│   ├── core/
│   │   ├── align_peak.py               # peak alignment for waveforms
│   │   ├── align_waveforms.py          # waveform alignment utilities
│   │   ├── catalog.py                  # BHPT simulation catalog interface
│   │   ├── decompose.py               # spin-weighted spherical harmonic decomposition
│   │   ├── quick_plots.py             # quick diagnostic plotting
│   │   └── rcparams.py                # matplotlib styling
│   ├── data_handling/
│   │   ├── data_load.py               # BHPT simulation data loaders
│   │   ├── data_process.py            # data processing/cleaning
│   │   └── datafile_conversion.py     # format conversion (.dat <-> .npy <-> .h5)
│   ├── denoise/
│   │   ├── denoise_wrappers.py        # high-level denoising interface
│   │   ├── smoothing.py               # spline-based smoothing
│   │   ├── smoothing_savgol.py        # Savitzky-Golay smoothing
│   │   └── wiggles.py                 # wiggle detection and removal
│   ├── memory/
│   │   ├── kludge.py                  # kludge memory computation (time-domain integration)
│   │   ├── mwm.py                     # minimal waveform model memory
│   │   └── pn_calculations.py         # PN memory expressions
│   ├── nrcalib/
│   │   ├── alpha_beta_calibration.py  # full alpha-beta NR calibration
│   │   ├── alpha_calibration.py       # alpha-only calibration
│   │   ├── calibration_functions.py   # calibration function library
│   │   └── fit_functions.py           # fitting functions for calibration
│   └── ancients/                       # legacy/deprecated utilities
├── investigations/                      # research notebooks
├── examples/                           # usage examples
└── data/                               # reference data files
```

## Module guide

### `core/` — waveform processing
Peak alignment, waveform alignment, simulation catalog interface, spin-weighted spherical harmonic decomposition, and diagnostic plotting.

### `data_handling/` — data I/O
Loaders for BHPT simulation output files, data processing/cleaning, and format conversion between .dat, .npy, and .h5. Handles opposite phase conventions between .dat and .npy files.

### `denoise/` — noise removal
Wiggle detection and removal for point-particle BHPT waveforms using spline and Savitzky-Golay smoothing with mode-dependent parameters.

### `memory/` — gravitational wave memory
Three approaches: kludge (time-domain integration), minimal waveform model (MWM), and PN expressions.

### `nrcalib/` — NR calibration
Alpha-beta scaling fits to calibrate BHPT waveforms against NR data. Includes alpha-only and full alpha-beta optimization with fitting function libraries.

## Dependencies

**Hard:** numpy, scipy, matplotlib, h5py, gwtools

## Entry points

```python
import bhpt_utils

from bhpt_utils.data_handling.data_load import *
from bhpt_utils.denoise.denoise_wrappers import *
from bhpt_utils.nrcalib.alpha_beta_calibration import *
from bhpt_utils.memory.kludge import *
```
