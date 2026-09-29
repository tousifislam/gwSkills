# gwsurrogate: code map

**Provenance.** Mapped against gwsurrogate 1.1.8, repository state of 2026-06-19; paths are
relative to the repository root (or, for pip-only packages, to the installed package root).
Where the installed code disagrees with this map, the code wins; see the
`Falling back to exploration` section of `SKILL.md`.

## Directory structure

```
gwsurrogate/
├── pyproject.toml, setup.py
├── gwsurrogate/
│   ├── __init__.py                      # top-level API: LoadSurrogate, catalog
│   ├── surrogate.py                    # EvaluateSurrogate — legacy text-based surrogate evaluator
│   ├── surrogateIO.py                  # I/O for text-based surrogate data
│   ├── catalog.py                     # surrogate model catalog + download manager
│   ├── parametric_funcs.py            # parametric fitting functions
│   ├── LALsurrogate.py                # LALSuite surrogate interface
│   ├── pycbc.py                       # PyCBC surrogate plugin
│   ├── new/
│   │   ├── surrogate.py               # modern HDF5-based surrogate evaluator
│   │   ├── precessing_surrogate.py    # precessing surrogate (NRSur7dq4)
│   │   ├── nodeFunction.py           # node function evaluation
│   │   ├── spline_evaluation.py      # spline evaluation
│   │   ├── spline_coef_evaluation.py # spline coefficient evaluation
│   │   ├── saveH5Object.py           # HDF5 serialization
│   │   └── tidal_functions.py        # tidal deformability functions
│   ├── precessing_utils/              # C extension for precessing frame rotations
│   │   ├── src/precessing_utils.c
│   │   └── setup.py
│   ├── spline_interp_Cwrapper/        # C extension for fast spline interpolation
│   │   ├── spline_interp_Cwrapper.py
│   │   └── setup.py
│   └── surrogate_downloads/           # symlink -> surrogate_data/
├── test/                               # regression + unit tests
├── tutorial/                           # Jupyter notebooks
└── developer_notebooks/                # surrogate building notebooks
```

## Module guide

### `catalog.py`: model catalog
Maintains a catalog of available surrogate models with metadata (parameter ranges, modes, references). Handles downloading and caching of HDF5 model data.

### `new/surrogate.py`: modern evaluator
HDF5-based surrogate evaluator for newer models (NRHybSur3dq8, BHPTNRSur1dq1e4, etc.). Evaluates surrogates by reconstructing waveforms from reduced basis + fits.

### `new/precessing_surrogate.py`: precessing evaluator
Evaluator for precessing surrogates (NRSur7dq4). Handles co-precessing frame dynamics and Wigner-D rotations to inertial frame.

### `surrogate.py`: legacy evaluator
Text-based surrogate evaluator for older models (EOBNRv2, etc.).

### C extensions
`precessing_utils/` provides fast Wigner-D matrix computation. `spline_interp_Cwrapper/` provides fast spline interpolation.

## Dependencies

**Hard:** numpy, scipy, h5py, gwtools

**Optional:** lalsuite (LAL interface), pycbc (PyCBC plugin)

## Entry points

```python
import gwsurrogate as gw

sur = gw.LoadSurrogate('NRHybSur3dq8')
t, h, dyn = sur(q=3.0, chiA=[0,0,0.5], chiB=[0,0,0], dt=0.1, f_low=0.003)
```
