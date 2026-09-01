# pySurrogate — Code Map

> **Provenance.** Mapped against unversioned, repository state of 2025-10-17.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
pySurrogate/
├── pySurrogate/
│   ├── __init__.py                      # exports SaveH5Object, fit, evaluate_fit, DataModeler, DataGroup
│   ├── dataModeler.py                  # DataModeler — main surrogate building class
│   ├── dataGroup.py                   # DataGroup — manages collections of training data
│   ├── dataHolder.py                  # DataHolder — single data instance container
│   ├── vectorDataModeler.py           # VectorDataModeler — vector-valued surrogate builder
│   ├── nodeModeler.py                 # FittedFunction — parametric fit at EI nodes
│   ├── fit.py                         # fitting routines (polynomial, spline)
│   ├── fit_greedy.py                  # greedy basis construction
│   ├── fit_gpr.py                     # Gaussian process regression fits
│   ├── fit_vector.py                  # vector-valued fitting
│   ├── ei.py                          # empirical interpolation
│   ├── saveH5Object.py                # HDF5 serialization for surrogate data
│   └── eval_pysur/
│       └── evaluate_fit.py            # surrogate evaluation from saved fits
├── tests/                              # unit and regression tests
└── notebooks/                          # example notebooks
```

## Module guide

### `dataModeler.py` — surrogate construction
`DataModeler` is the main class for building surrogates from structured data. Performs SVD/reduced-basis decomposition, empirical interpolation, and parametric fitting.

### `dataGroup.py` — data management
`DataGroup` manages collections of training waveforms/data organized by parameters.

### `fit*.py` — fitting backends
Multiple fitting backends: polynomial (`fit.py`), greedy basis (`fit_greedy.py`), GPR (`fit_gpr.py`), and vector-valued (`fit_vector.py`).

### `ei.py` — empirical interpolation
Constructs empirical interpolants from reduced basis for efficient surrogate evaluation.

### `eval_pysur/` — evaluation
Evaluates built surrogates from saved HDF5 fit data.

## Dependencies

**Hard:** numpy, scipy, h5py

**Optional:** scikit-learn (GPR)

## Entry points

```python
from pySurrogate import DataModeler, DataGroup

group = DataGroup(...)
modeler = DataModeler(group)
modeler.build_surrogate(...)
```
