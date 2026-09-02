# sxs — Code Map

> **Provenance.** Mapped against sxs 2026.0.2.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Overview

Python interface to the SXS (Simulating eXtreme Spacetimes) collaboration's catalog of numerical relativity simulations. Provides tools for loading, browsing, and manipulating NR waveforms, horizon data, and simulation metadata from Zenodo/CaltechDATA repositories.

## Directory structure

```
sxs/
  __init__.py              # Top-level exports, physical constants (speed_of_light, m_sun_in_meters, etc.)
  handlers.py              # File format dispatch (load/save routing by format string)
  time_series.py           # TimeSeries base class
  citation.py              # BibTeX citation generator
  catalog/
    catalog.py             # Catalog class: index of all SXS simulations
    create.py              # Catalog creation/update from Zenodo
    description.py         # Catalog file format description
  metadata/
    metadata.py            # Metadata class: simulation parameters (masses, spins, eccentricity, etc.)
    metric.py              # Distance metric on parameter space for nearest-neighbor queries
  horizons/
    __init__.py            # Horizons, HorizonQuantities classes
    spec_horizons_h5.py    # Loader for SpEC Horizons.h5 format
    xor_multishuffle_bzip2.py  # Compressed horizon data format
  simulations/
    simulation.py          # Simulation class: load all data for a single SXS run
    simulations.py         # Simulations class: collection interface
    local.py               # Local simulation directory scanning
    rit_simulation.py      # RIT catalog simulation loader
    analyze.py             # Analysis utilities
  waveforms/
    waveform_mixin.py      # WaveformMixin: shared waveform methods
    waveform_modes.py      # WaveformModes: core class for spin-weighted spherical harmonic mode data
    waveform_mts.py        # ModesTimeSeries (alternative representation)
    waveform_grid.py       # WaveformGrid (disabled)
    waveform_signal.py     # WaveformSignal (disabled)
    alignment.py           # Time/phase alignment of waveforms
    flux.py                # Energy, momentum, angular momentum flux computation
    memory.py              # Gravitational wave memory calculation (add_memory)
    norms.py               # Waveform norms and inner products
    transformations.py     # BMS transformations, Bondi frame rotations
    mode_utilities.py      # Mode indexing and selection
    format_handlers/       # Loaders for NRAR, rpxmb, rpdmb, SpECTRE CCE v1, LVC, Maya, GrAthena formats
  utilities/
    downloads.py           # File download with caching
    sxs_identifiers.py     # SXS ID parsing and validation
    sxs_directories.py     # Config/cache directory management
    select.py              # Simulation selection by parameters
    formats.py             # File format detection
    files.py               # File handling utilities
    url.py                 # URL construction for Zenodo/CaltechDATA
    inspire.py             # InspireHEP integration
    monotonicity.py        # Monotonicity checks
    smooth_functions.py    # Smooth step functions
    bitwise.py             # Bitwise compression utilities
    dicts.py               # Nested dictionary utilities
    pretty_print.py        # Display formatting
    string_converters.py   # String parsing
  zenodo/
    catalog.py             # Zenodo API for catalog management
    creators.py            # Creator metadata
    simannex.py            # Simulation annex interface
    surrogatemodeling.py   # Surrogate modeling data on Zenodo
  julia/
    GWFrames.py            # Julia GWFrames interface (optional)
```

## Module guide

### catalog
`Catalog` class loads and caches the full SXS simulation index. Supports filtering by parameters, nearest-neighbor search via the metadata metric, and browsing available simulations.

### metadata
`Metadata` class wraps simulation parameters (masses, spins, eccentricity, remnant properties). `metric.py` defines a distance function on parameter space for finding similar simulations.

### horizons
`Horizons` and `HorizonQuantities` classes load apparent horizon data (masses, spins, positions) from SpEC HDF5 files, including compressed formats.

### simulations
`Simulation(location)` is the main entry point for loading a single NR run by SXS ID (e.g., `"SXS:BBH:1234v2.0/Lev5"`). Handles version resolution, Lev selection, and data download. `Simulations` provides a collection interface. `RITSimulation` loads from the RIT catalog.

### waveforms
`WaveformModes` is the core class: stores spin-weighted spherical harmonic mode data as a 2D array (time x mode index). Supports:
- Amplitude/phase extraction, mode indexing
- `energy_flux`, `momentum_flux`, `angular_momentum_flux` (attached from `flux.py`)
- Memory computation via `memory.add_memory`
- BMS transformations and frame rotations
- Multiple format handlers: NRAR (default), rpxmb/rpdmb (compressed), SpECTRE CCE, LVC, Maya, GrAthena

### handlers
`load(file)` dispatches to the correct format handler based on file metadata. `load_via_sxs_id` downloads and loads by SXS identifier.

### utilities
Download caching, SXS ID parsing, config directory management, file format detection, parameter-based simulation selection, InspireHEP lookups.

### zenodo
API wrappers for managing SXS data on Zenodo: catalog creation, creator metadata, simulation annex.

## Dependencies

- **Hard**: numpy, scipy, h5py, sxscatalog
- **Optional**: numba (JIT acceleration), spherical_functions, quaternionic, scri

## Entry points

```python
import sxs

# Browse catalog
catalog = sxs.Catalog.load()

# Load a simulation
sim = sxs.Simulation("SXS:BBH:0305v2.0")

# Load waveform modes
h = sxs.load("SXS:BBH:0305v2.0/Lev5/rhOverM", extrapolation_order=2)

# Access modes
h22 = h[:, h.index(2, 2)]

# Compute memory
h_with_mem = sxs.waveforms.memory.add_memory(h)

# Energy flux
E_dot = h.energy_flux()
```
