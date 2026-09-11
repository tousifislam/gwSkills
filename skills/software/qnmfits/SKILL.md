---
name: qnmfits
description: >
  Least-squares fitting of quasinormal modes to ringdown waveforms, including multimode
  fits with spherical-spheroidal mixing, overtones, and tabulated QNM frequency data
  (Cook, Berti), plus an interface to Cauchy-characteristic extraction waveforms. Load
  this before fitting a ringdown, choosing a start time, or interpreting an overtone
  detection claim.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [ringdown_and_remnants, numerical_relativity]
package: qnmfits
mapped_against: "qnmfits 2025.3.1, repository state of 2026-01-20"
repository: https://github.com/sxs-collaboration/qnmfits
repository_access: public
pypi: https://pypi.org/project/qnmfits/
documentation: repository docs/ and examples/
related: [scri, sxs, gwtails, gw_remnant]
---

# qnmfits

Ringdown fitting with the mixing handled properly: a spheroidal QNM does not equal a
spherical harmonic mode, and `qnmfits` carries the mixing coefficients rather than
assuming the identification. Fits can include several angular modes and several overtones
simultaneously.

## Links

| | |
|---|---|
| Repository | https://github.com/sxs-collaboration/qnmfits |
| PyPI | https://pypi.org/project/qnmfits/ |
| Install | `pip install qnmfits` |
| Import | `import qnmfits` |
| Documentation | `docs/` and `examples/` in the repository (the declared Read the Docs site was not serving at time of mapping) |
| Key papers | [2107.11829](https://arxiv.org/abs/2107.11829), [1607.07406](https://arxiv.org/abs/1607.07406) |
| Archive | [10.5281/zenodo.14806974](https://doi.org/10.5281/zenodo.14806974) |

## What it is for

| Task | Where to go |
|---|---|
| Multimode ringdown fit | `qnmfits.multimode_ringdown_fit` |
| QNM frequencies and damping times | `read_qnms.py`; `qnmfits.download_cook_data()` |
| CCE waveform input | `cce.py` |
| Windowing and fit diagnostics | `utils.py` |

## Minimal use

```python
import qnmfits

qnmfits.download_cook_data()
result = qnmfits.multimode_ringdown_fit(time, h_dict, t0, chi_f, modes)
```

## Conventions and traps

- **Adding overtones improves a fit generically.** That is a property of least squares
  with more free parameters, not evidence that an overtone is present. A better fit is
  not a detection.
- **QNMs are not a complete set.** A mode decaying in time blows up in space, so QNMs are
  not normalisable and an N-overtone fit is not a projection onto a basis. There is no
  "the" coefficient of an overtone independent of the fitting window.
- The result depends strongly on the start time `t0`, and the fitted amplitudes are far
  more sensitive to it than the fitted frequencies. Report `t0` and show the stability
  over a range of it.
- The fit requires a remnant spin `chi_f` as input. An error in `chi_f` moves the
  frequencies and is absorbed into the amplitudes.
- `scri` and the `qnm` package are hard dependencies, so the environment constraints of
  `scri` (numba, quaternion, spinsfast, spherical_functions) apply here too.

## Structure

`CODEMAP.md` in this directory maps the fitting routines, QNM data readers, and the CCE
interface.

## Falling back to exploration

Mapped against **qnmfits 2025.3.1** (repository state of 2026-01-20).

```python
import qnmfits
print(getattr(qnmfits, "__version__", "?"), qnmfits.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something. This map lists what was found; it never proves what is absent.
