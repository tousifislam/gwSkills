---
name: pySurrogate
description: >
  The machinery for building surrogate models rather than evaluating them: reduced-basis
  and SVD decomposition, greedy basis construction, empirical interpolation, and
  parametric fitting (polynomial, spline, GPR) at the interpolation nodes, with HDF5
  serialization. Load this when constructing a new surrogate, not when using one.
version: 0.1.0
maturity: provisional
kind: software-map
package: pySurrogate
mapped_against: "unversioned, repository state of 2025-10-17"
repository: https://github.com/sxs-collaboration/pySurrogate
repository_access: restricted
pypi: none
documentation: repository notebooks/
related: [surrogate_modeling, gwsurrogate, BHPTNRSurrogate]
---

# pySurrogate

The build side of the surrogate pipeline. `gwsurrogate` evaluates finished models;
`pySurrogate` produces them. The workflow is the standard one: decompose training data
into a reduced basis, choose empirical interpolation nodes, fit the parametric dependence
at each node, serialize.

## Links

| | |
|---|---|
| Repository | https://github.com/sxs-collaboration/pySurrogate (access-controlled at time of mapping) |
| PyPI | not on PyPI |
| Install | add the checkout to `PYTHONPATH` |
| Import | `import pySurrogate` |
| Documentation | `notebooks/` in the repository |

The repository uses git submodules; `git submodule init && git submodule update` after
cloning.

## What it is for

| Task | Where to go |
|---|---|
| Build a surrogate from structured data | `dataModeler.DataModeler` |
| Vector-valued surrogates | `vectorDataModeler.VectorDataModeler` |
| Organise training data | `dataGroup.DataGroup`, `dataHolder.DataHolder` |
| Empirical interpolation | `ei.py` |
| Fitting backends | `fit.py` (polynomial, spline), `fit_greedy.py`, `fit_gpr.py`, `fit_vector.py` |
| Serialize and evaluate a built fit | `saveH5Object.py`, `eval_pysur/evaluate_fit.py` |

## Minimal use

```python
from pySurrogate import DataModeler, DataGroup

group = DataGroup(...)
modeler = DataModeler(group)
modeler.build_surrogate(...)
```

## Conventions and traps

- Surrogate accuracy is dominated by the training set, not by the fitting backend.
  Swapping polynomial for GPR on a sparse or badly distributed training set changes the
  error estimate more than it changes the error.
- Greedy basis selection is deterministic given the training set and the tolerance, so
  record both; a basis is not reproducible from the tolerance alone.
- GPR fits require scikit-learn and serialize scikit-learn objects, which are sensitive
  to library version. A surrogate built under one scikit-learn and loaded under another
  can fail loudly or, worse, quietly.
- `BHPTNRSurrogate` vendors `eval_pysur/evaluate_fit.py` from here. If you change the
  evaluator, both copies matter.

## Structure

`CODEMAP.md` in this directory maps the modeler classes, the fitting backends, and the
serialization layer.

## Falling back to exploration

Mapped against an **unversioned** checkout (repository state of 2025-10-17).

```python
import pySurrogate
print(pySurrogate.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, or you are about to say this package cannot do something. Run the
repository's own tests (`pytest`, or the `run_tests` script) first; they are the fastest
statement of what currently works.
