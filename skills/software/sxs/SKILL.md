---
name: sxs
description: >
  The Python interface to the SXS catalog of numerical relativity simulations: browsing
  and loading simulations by SXS ID, waveform mode data with flux, memory and BMS
  transformations, horizon quantities, and metadata with a parameter-space metric for
  nearest-neighbour search. Load this before loading an SXS waveform, choosing an
  extrapolation order, or working with NR metadata.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [numerical_relativity]
package: sxs
mapped_against: "sxs 2026.0.2"
repository: https://github.com/sxs-collaboration/sxs
repository_access: public
pypi: https://pypi.org/project/sxs/
documentation: https://sxs.readthedocs.io/
related: [scri, qnmfits, gwModeller, mayawaves, gwsurrogate]
---

# sxs

Catalog access and waveform handling for SXS numerical relativity data. `Simulation` and
`load` resolve an SXS ID (with version and resolution level) to downloaded, cached data;
`WaveformModes` is the mode-array class with flux, memory and BMS transformation methods
attached.

## Links

| | |
|---|---|
| Repository | https://github.com/sxs-collaboration/sxs |
| PyPI | https://pypi.org/project/sxs/ |
| Install | `pip install sxs` |
| Import | `import sxs` |
| Documentation | https://sxs.readthedocs.io/ |

## What it is for

| Task | Where to go |
|---|---|
| Browse the catalog | `sxs.Catalog.load()` |
| Load a simulation | `sxs.Simulation("SXS:BBH:0305v2.0")` |
| Load waveform modes | `sxs.load("SXS:BBH:0305v2.0/Lev5/rhOverM", extrapolation_order=2)` |
| Horizon data | `sxs.horizons` |
| Simulation parameters | `sxs.metadata`, with `metadata/metric.py` for nearest neighbours |
| Fluxes | `h.energy_flux()`, `momentum_flux`, `angular_momentum_flux` |
| Memory | `sxs.waveforms.memory.add_memory` |
| BMS transformations, frame fixing | `sxs.waveforms.transformations` |
| Other catalogs and formats | `format_handlers/` (NRAR, rpxmb, SpECTRE CCE, LVC, Maya, GrAthena), `rit_simulation.py` |

## Minimal use

```python
import sxs

h = sxs.load("SXS:BBH:0305v2.0/Lev5/rhOverM", extrapolation_order=2)
h22 = h[:, h.index(2, 2)]
```

## Conventions and traps

- **Pin the version in the ID.** `"SXS:BBH:0305"` resolves to whatever is current;
  `"SXS:BBH:0305v2.0"` is reproducible. A paper that names a simulation without a version
  has not named a simulation.
- **The extrapolation order is a physics choice.** `N=2`, `N=3` and `N=4` differ, most in
  the early inspiral and the ringdown, and outermost-extraction is different again. State
  which you used.
- Resolution level (`Lev`) is not a detail either. The difference between `Lev` values is
  the standard NR error estimate, and using only the highest available discards it.
- Loading downloads and caches, so first use is slow and offline use fails. Cache
  location is managed by `utilities/sxs_directories.py`.
- The strain from the catalog does not include memory. `add_memory` supplies it, and the
  result is a different waveform, not a corrected one.
- **SXS HDF5 files can store float80.** On Apple Silicon this needs a low-level `h5py`
  read into a float64 buffer rather than a plain slice.
- `sxs` and `scri` overlap heavily and are frequently used together; `sxs` is the catalog
  and container layer, `scri` the asymptotic and BMS machinery.

## Structure

`CODEMAP.md` in this directory maps the catalog, metadata, horizons, simulations,
waveforms and utilities subpackages, including the format handler list.

## Falling back to exploration

Mapped against **sxs 2026.0.2**.

```python
import sxs
print(sxs.__version__, sxs.__file__)
```

This package versions by date and moves quickly; a map more than a few releases old
should be assumed stale on names, though the concepts hold. Go to
[`../EXPLORATION.md`](../EXPLORATION.md). Its Read the Docs site is current and is a good
second stop.
