# BHPTNRSurrogate — Code Map

> **Provenance.** Mapped against BHPTNRSurrogate 0.1.0, repository state of 2026-08-19.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
BHPTNRSurrogate/
├── pyproject.toml
├── __init__.py                          # exports BHPTNRSur1dq1e4, BHPTNRSur2dq1e3
├── surrogates/
│   ├── __init__.py
│   ├── BHPTNRSur1dq1e4.py              # 1D non-spinning surrogate (q=2.5–10000, 50 modes up to l=10)
│   ├── BHPTNRSur2dq1e3.py              # 2D spinning surrogate (q=3–1000, chi≤0.8)
│   ├── common_utils/
│   │   ├── check_inputs.py             # input validation for q, spin, modes
│   │   ├── doc_string.py              # shared docstrings
│   │   ├── filehash.py                # h5 file integrity checks
│   │   ├── fits.py                    # NR-calibration fit functions
│   │   ├── load_GPRs.py              # GPR model loader from h5
│   │   ├── load_splines.py           # spline coefficient loader from h5
│   │   ├── nr_calibration.py          # alpha-beta NR calibration pipeline
│   │   ├── utils.py                   # waveform reconstruction utilities
│   │   └── eval_pysur/
│   │       └── evaluate_fit.py        # pySurrogate fit evaluator
│   └── model_utils/
│       ├── eval_surrogates.py         # surrogate evaluation engine
│       └── load_surrogates.py         # h5 model loader + data download
├── tests/                              # pytest suite (1d/2d waveform, validation, gwsurrogate comparison)
├── tutorials/                          # Jupyter notebooks
└── data -> surrogate_data/             # symlink to shared h5 files
```

## Module guide

### `BHPTNRSur1dq1e4.py` — non-spinning surrogate
Loads and evaluates the 1D BHPT-NR surrogate for non-spinning BBH with mass ratios q=2.5–10000. Supports 50 modes up to l=10. Key function: `generate_surrogate(q, modes, calibrated)`.

### `BHPTNRSur2dq1e3.py` — spinning surrogate
Loads and evaluates the 2D BHPT-NR surrogate for aligned-spin BBH with q=3–1000 and primary spin up to 0.8. Key function: `generate_surrogate(q, spin1, modes, calibrated)`.

### `common_utils/` — shared infrastructure
Input validation, h5 file integrity, NR calibration (alpha-beta scaling fits), GPR and spline loading, and pySurrogate fit evaluation.

### `model_utils/` — model loading and evaluation
`load_surrogates.py` handles h5 data download and model loading. `eval_surrogates.py` reconstructs waveforms from basis coefficients.

## Dependencies

**Hard:** numpy, scipy, h5py, gwtools

**Optional:** scikit-learn (GPR), pytest (testing)

## Entry points

```python
import BHPTNRSurrogate as bhpt

# Non-spinning
from BHPTNRSurrogate.surrogates import BHPTNRSur1dq1e4
t, h = BHPTNRSur1dq1e4.generate_surrogate(q=100, calibrated=True)

# Spinning
from BHPTNRSurrogate.surrogates import BHPTNRSur2dq1e3
t, h = BHPTNRSur2dq1e3.generate_surrogate(q=50, spin1=0.5, calibrated=True)
```
