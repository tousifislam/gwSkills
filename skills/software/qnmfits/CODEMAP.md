# qnmfits — Code Map

> **Provenance.** Mapped against qnmfits 2025.3.1, repository state of 2026-01-20.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
qnmfits/
├── pyproject.toml
├── qnmfits/
│   ├── __init__.py                      # exports qnmfits.*, utils.*, download_cook_data
│   ├── qnmfits.py                     # core QNM fitting routines
│   ├── utils.py                        # utility functions
│   ├── read_qnms.py                   # QNM frequency/damping data readers + download
│   └── cce.py                          # Cauchy-characteristic extraction interface
├── examples/                            # example scripts
├── docs/                                # Sphinx documentation
└── .github/                             # CI configuration
```

## Module guide

### `qnmfits.py` — QNM fitting
Least-squares fitting of quasi-normal modes to ringdown waveforms. Handles multimode fitting with spherical-spheroidal mixing coefficients. Supports fitting single or multiple QNM overtones and angular modes simultaneously.

### `read_qnms.py` — QNM data
Reads QNM frequencies and damping times from tabulated data (Cook, Berti). `download_cook_data()` fetches reference data.

### `utils.py` — utilities
Helper functions for waveform processing, time windowing, and fit diagnostics.

### `cce.py` — CCE interface
Interface to Cauchy-characteristic extraction data from SpEC/SXS simulations for extracting gravitational waveforms at future null infinity.

## Dependencies

**Hard:** qnm (>=0.4.4), scri, tqdm

## Entry points

```python
import qnmfits

result = qnmfits.multimode_ringdown_fit(time, h_dict, t0, chi_f, modes, ...)
qnmfits.download_cook_data()
```
