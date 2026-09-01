---
name: gwsurrogate
description: >
  The standard interface for evaluating gravitational wave surrogate models: NRHybSur3dq8,
  NRHybSur2dq15, NRSur7dq4 (precessing), BHPTNRSur1dq1e4 and others, with a catalog that
  handles model download and caching. Load this before generating a surrogate waveform,
  choosing a surrogate model, or checking a model's parameter range and mode content.
version: 0.1.0
maturity: provisional
kind: software-map
package: gwsurrogate
mapped_against: "gwsurrogate 1.1.8, repository state of 2026-06-19"
repository: https://github.com/sxs-collaboration/gwsurrogate
repository_access: public
pypi: https://pypi.org/project/gwsurrogate/
documentation: https://gwsurrogate.readthedocs.io/
related: [BHPTNRSurrogate, pySurrogate, surrogate_modeling, sxs, gwtools]
---

# gwsurrogate

One loader, many models. `LoadSurrogate(name)` returns an evaluator whose call signature
depends on the model's parameter space, and the catalog knows each model's ranges, modes
and reference. Two evaluator generations coexist: the modern HDF5 path under `new/`, and
a legacy text-based path for older models.

## Links

| | |
|---|---|
| Repository | https://github.com/sxs-collaboration/gwsurrogate |
| PyPI | https://pypi.org/project/gwsurrogate/ |
| Install | `pip install gwsurrogate` |
| Import | `import gwsurrogate` |
| Documentation | https://gwsurrogate.readthedocs.io/ |
| Key papers | [1812.07865](https://arxiv.org/abs/1812.07865), [1905.09300](https://arxiv.org/abs/1905.09300), [2203.10109](https://arxiv.org/abs/2203.10109), [2504.08839](https://arxiv.org/abs/2504.08839) |

## What it is for

| Task | Where to go |
|---|---|
| Load and evaluate any model | `gwsurrogate.LoadSurrogate(name)` |
| What models exist, and their ranges | `gwsurrogate.catalog` |
| Modern HDF5 evaluator | `gwsurrogate/new/surrogate.py` |
| Precessing evaluation (NRSur7dq4) | `gwsurrogate/new/precessing_surrogate.py` |
| Legacy text-based models | `gwsurrogate/surrogate.py` |
| LAL and PyCBC interfaces | `LALsurrogate.py`, `pycbc.py` |

## Minimal use

```python
import gwsurrogate as gw

sur = gw.LoadSurrogate("NRHybSur3dq8")
t, h, dyn = sur(q=3.0, chiA=[0, 0, 0.5], chiB=[0, 0, 0], dt=0.1, f_low=0.003)
```

## Conventions and traps

- **`f_low=0` is not the same as omitting `f_low`.** For hybridized models it means
  "start at the beginning of the training interval"; for others it is an error. Read the
  model's own docstring, since the semantics are per model.
- Evaluating outside the training range does not raise in every model. The catalog's
  stated parameter ranges are the contract, not the evaluator's willingness to return an
  array.
- Model data are large HDF5 files downloaded on first use (203 MB for NRHybSur3dq8,
  873 MB for BHPTNRSur1dq1e4). They land in `gwsurrogate/surrogate_downloads/`. On a
  machine with several packages needing the same models, symlinking one shared directory
  avoids keeping multiple copies.
- Precessing models return waveforms in a frame that has to be stated. `NRSur7dq4`
  evaluates in the coprecessing frame internally and rotates to inertial; if you are
  comparing against another code's precessing output, frame and spin reference time are
  the first two things to check.
- Two C extensions (`precessing_utils`, `spline_interp_Cwrapper`) are compiled at
  install. A pure-Python fallback is slower by a large factor, so if evaluation is
  unexpectedly slow, check that the extensions built.
- `gwtools` is a hard dependency and supplies the conventions used throughout.

## Structure

`CODEMAP.md` in this directory maps the catalog, both evaluator generations, and the C
extensions.

## Falling back to exploration

Mapped against **gwsurrogate 1.1.8** (repository state of 2026-06-19).

```python
import gwsurrogate
print(gwsurrogate.__version__, gwsurrogate.__file__)
print(gwsurrogate.catalog.list())   # confirm the model names actually available
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something. Model availability in particular changes between releases: ask the
catalog, do not trust this list.
