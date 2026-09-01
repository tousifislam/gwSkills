# mayawaves -- Code Map

> **Provenance.** Mapped against mayawaves 2025.12.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Overview

Python library for reading, analyzing, and postprocessing numerical relativity simulation data from the Maya catalog (Georgia Tech). Provides a high-level `Coalescence` object that wraps HDF5 simulation output with methods for extracting compact object trajectories, Psi4 radiation modes, strain, and derived quantities (energy, angular momentum, linear momentum radiated).

## Directory structure

```
mayawaves/
  __init__.py
  coalescence.py           # Main user-facing class
  compactobject.py         # Compact object data (horizons, trajectories)
  radiation.py             # Psi4 modes, strain, extrapolation, radiated quantities
  utils/
    catalogutils.py        # Catalog class for browsing/downloading Maya simulations
    postnewtonianutils.py  # PN orbital frequency from separation (Bohe+ 2017)
    postprocessingutils.py # Raw simulation output -> HDF5 conversion pipeline
```

## Module guide

- **`coalescence.py`** — `Coalescence` class: loads a Maya HDF5 file, exposes `primary_compact_object`, `secondary_compact_object`, `final_compact_object`, and `radiation_bundle`. Properties for initial parameters (masses, spins, separation, eccentricity), merger time, and remnant quantities.
- **`compactobject.py`** — `CompactObject` class: time-series data for individual BHs (position, velocity, spin, momentum, horizon shape). Uses `Column` enum for column access.
- **`radiation.py`** — `RadiationBundle` / `RadiationSphere` / `RadiationMode` hierarchy. Handles Psi4 modes at multiple extraction radii, extrapolation to infinity, COM frame correction, and computation of strain (via FFI), energy flux, angular momentum flux, and linear momentum flux.
- **`utils/catalogutils.py`** — `Catalog` class: loads `MAYAmetadata.pkl`, supports filtering by parameters (`Parameter` enum), and downloading simulation HDF5 files.
- **`utils/postnewtonianutils.py`** — `orbital_frequency_from_separation()`: PN orbital frequency at given separation for spinning quasi-circular binaries.
- **`utils/postprocessingutils.py`** — Pipeline for converting raw Einstein Toolkit output (BH_diagnostics, Ylm_decomp, ShiftTracker, par/rpar files) into the standardized Maya HDF5 format. Abstract handlers per file type.

## Dependencies

numpy, scipy, h5py, pandas, matplotlib, wget, romspline

## Entry points

```python
from mayawaves.coalescence import Coalescence
c = Coalescence("path/to/simulation.h5")

from mayawaves.utils.catalogutils import Catalog, Parameter
cat = Catalog()
cat.get_simulations(Parameter.MASS_RATIO, 4.0)
```
