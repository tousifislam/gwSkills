# scri -- Code Map

> **Provenance.** Mapped against scri 2024.0.13.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Overview

Python package for manipulating gravitational waveforms in spin-weighted spherical harmonic (SWSH) mode decomposition. Provides waveform classes with full BMS transformation support, Bondi-gauge asymptotic data handling, extrapolation to future null infinity, and frame-fixing (superrest, corotating, coprecessing). Built on quaternion algebra and spherical_functions for exact angular momentum and mode transformations.

## Directory structure

```
scri/
  __init__.py                 # Constants, frame/data type enums, version
  waveform_base.py            # WaveformBase: t, frame, data, metadata, history tracking
  waveform_modes.py           # WaveformModes(WaveformBase): SWSH mode time-series
  waveform_grid.py            # WaveformGrid: waveform on angular grid points
  modes_time_series.py        # ModesTimeSeries(Modes): time-indexed SWSH modes with diff/int
  mode_calculations.py        # Angular momentum operators (L), inner products, expectations
  flux.py                     # Energy/momentum flux from mode data (Clebsch-Gordan based)
  extrapolation.py            # Cauchy-characteristic extraction / polynomial extrapolation
  rotations.py                # Frame rotation, alignment utilities
  bms_transformations.py      # Full BMS group: supertranslations, boosts, rotations on mode data
  sample_waveforms.py         # Toy waveforms for testing
  utilities.py                # Misc helpers (monotonic indices, Christodoulou mass)
  plotting.py                 # Waveform visualization
  asymptotic_bondi_data/
    __init__.py               # AsymptoticBondiData: psi0-psi4 + sigma in one object
    bms_charges.py            # Bondi mass aspect, four-momentum, angular momentum charges
    constraints.py            # Bianchi identity constraint checks
    from_initial_values.py    # Reconstruct full Bondi data from initial psi4 + sigma
    map_to_abd_frame.py       # Map WaveformModes -> AsymptoticBondiData
    map_to_superrest_frame.py # Fix to superrest frame (center-of-mass, BMS)
    transformations.py        # BMS transformation of AsymptoticBondiData
  SpEC/
    __init__.py               # SpEC catalog I/O
    com_motion.py             # Center-of-mass drift correction
    find_com_in_catalog.py    # Batch COM computation
    remove_avg_com_from_catalog.py
  LVC/
    __init__.py               # LIGO-Virgo HDF5 format I/O
    file_io.py                # Read/write LVC NR injection files
  pn/
    __init__.py
    boosted_comcharge.py      # PN expressions for boosted COM charges
```

## Module guide

- **`waveform_base.py`** — `WaveformBase`: core container holding `t`, `frame` (quaternion array), `data` (complex mode array), and metadata (dataType, frameType, ell_min/max, scaling flags). Tracks transformation history.
- **`waveform_modes.py`** — `WaveformModes(WaveformBase)`: main user class for SWSH mode time-series. Provides `LM` index array, inner product, norm, angular velocity, corotating/coprecessing frame finding.
- **`modes_time_series.py`** — `ModesTimeSeries(Modes)`: subclass of `spherical_functions.Modes` with time tracking, CubicSpline interpolation, `dot`/`ddot` (time derivatives), `int`/`iint` (time integrals), `eth`/`ethbar` (angular derivatives).
- **`asymptotic_bondi_data/`** — `AsymptoticBondiData`: stores psi0 through psi4 plus sigma as `ModesTimeSeries`. Methods for Bondi mass, four-momentum, angular momentum, supermomentum, BMS charge computation, Bianchi identity constraint checking, and superrest frame mapping.
- **`flux.py`** — Energy, angular momentum, and linear momentum flux from Psi4 or strain modes using Clebsch-Gordan coefficients. Sparse matrix approach via `swsh_indices_to_matrix_indices`.
- **`bms_transformations.py`** — Full BMS group transformations on mode data: supertranslations, Lorentz boosts, rotations. Uses spinsfast for angular grid transforms and conformal factor computation.
- **`extrapolation.py`** — Polynomial extrapolation of finite-radius waveform data to null infinity. `pick_Ch_mass` for Christodoulou mass, `monotonic_indices` for time cleaning.
- **`SpEC/`** — SpEC-specific utilities: center-of-mass drift detection and correction across catalog simulations.
- **`LVC/`** — I/O for LIGO-Virgo Collaboration NR injection HDF5 format.

## Dependencies

numpy, scipy, numba, quaternion, spherical_functions, spinsfast, h5py

## Entry points

```python
import scri

# Load SXS waveform (via sxs package, then convert)
from scri.SpEC import com_motion
W = scri.WaveformModes(...)

# Asymptotic Bondi data
abd = scri.asymptotic_bondi_data.AsymptoticBondiData(time, ell_max)

# Map to superrest frame
from scri.asymptotic_bondi_data.map_to_superrest_frame import map_to_superrest_frame
```
