# surfinBH: code map

**Provenance.** Mapped against surfinBH at commit `68d6fe6`, dated 2025-07-21, read 2026-09-02. Paths are relative to the repository root. Where the code disagrees with this map, the code wins.
Read the `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
surfinBH/
├── __init__.py              # exports LoadFits, DownloadData, fits_collection
├── surfinBH.py              # SurFinBH: the base class every fit evaluator subclasses
├── _loadFits.py             # FitAttributes, the model registry, and the Zenodo download
├── _dataPath.py             # DataPath(): where downloaded fit data lives
├── _lal_spin_evolution.py   # evolve_pn_spins, and the LAL spin-evolution wrapper
├── _utils.py                # quaternions and frame transformations
└── _fit_evaluators/
    ├── fit_3dq8.py          # NRSur3dq8Remnant, aligned spin
    ├── fit_7dq2.py          # surfinBH7dq2, DEPRECATED
    ├── fit_7dq4.py          # NRSur7dq4Remnant, generic precessing
    ├── fit_7dq4Emri.py      # NRSur7dq4EmriRemnant
    ├── fit_3dq8_RD.py       # NRSur3dq8_RD
    └── fit_3dq8BMS.py       # NRSur3dq8BMS
```

## Module guide

### `_loadFits.py`: the model registry
`fits_collection` is a dictionary from model name to a `FitAttributes` record carrying the
evaluator class, a description, the Zenodo data URL and the reference. It is the
authoritative list of what models exist, which are deprecated, and where their data
come from.

`LoadFits(name)` resolves the name, downloads the `.h5` if it is not already under
`DataPath()`, and constructs the evaluator. `DownloadData(name='all')` fetches without
constructing; call it in a build step so that a later run does not touch the network.

A `surfinBH` prefix is stripped, so both naming schemes reach the same model.

### `surfinBH.py`: `SurFinBH`
The base class. Provides the uniform interface every model exposes: separate accessors for
mass, spin and kick, plus `all()` returning everything with error estimates. The error
estimates are always part of the return.

### `_lal_spin_evolution.py`: reference-frequency spin evolution
`evolve_pn_spins` and `lal_spin_evloution_wrapper` (spelled as in the source). Present
because a precessing fit is defined at a reference point and user spins usually are not
given there. `qnm_from_tuple` is here too.

### `_utils.py`: frames
`multiplyQuats`, `quatInv`, `alignVec_quat`, `lHat_from_quat`,
`transformTimeDependentVector`, `rotate_in_plane`,
`transform_vector_coorb_to_inertial`, and `transform_error_coorb_to_inertial`.

Errors transform between frames too, separately from the values (the last function);
rotating a vector without its error quotes the wrong uncertainty with no warning.

### `_fit_evaluators/`
One file per model. Each subclasses `SurFinBH` and implements the parameter handling and
the fit evaluation for its own dimensionality. Most analyses use `fit_7dq4.py`.

## Dependencies

`numpy`, `scipy`, `h5py`, and `lalsuite` for the spin evolution path only. The fit
evaluation itself needs no waveform library, so it is fast enough to call inside a
population synthesis loop.

## Data

Fit coefficients are not in the repository. They are downloaded from Zenodo into
`DataPath()` on first use, at records `1435751` for the older fits and `3455886` for
`NRSur7dq4Remnant`. Those record numbers pin the data version, which the repository commit
does not.
