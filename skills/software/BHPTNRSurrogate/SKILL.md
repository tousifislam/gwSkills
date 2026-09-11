---
name: BHPTNRSurrogate
description: >
  The BHPT-NR surrogate waveform models: BHPTNRSur1dq1e4 (non-spinning, q = 2.5 to 10000,
  50 modes to l = 10) and BHPTNRSur2dq1e3 (aligned spin, q = 3 to 1000, chi <= 0.8), built
  from point-particle black hole perturbation theory and calibrated to NR by an alpha-beta
  rescaling. Load this when generating waveforms at intermediate or large mass ratio,
  where NR surrogates run out of training data.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling, perturbation_theory]
package: BHPTNRSurrogate
mapped_against: "BHPTNRSurrogate 0.1.0, repository state of 2026-08-19"
repository: https://github.com/tousifislam/BHPTNRSurrogate
repository_access: public
pypi: none
documentation: repository tutorials/
related: [gwsurrogate, BHPTNR_Remnant, BHPTutils, gwModels]
---

# BHPTNRSurrogate

Waveforms for the mass-ratio range between what NR can simulate and what perturbation
theory alone gets right. The underlying waveforms are ppBHPT; the NR calibration is a
two-parameter rescaling of time and amplitude (`alpha`, `beta`) fitted against NR in the
comparable-mass regime and extrapolated outward.

The same models are also reachable through `gwsurrogate`, which is usually the more
convenient route. This repository is the model source and the place to look when the
calibration itself is the question.

## Links

| | |
|---|---|
| Repository | https://github.com/tousifislam/BHPTNRSurrogate |
| PyPI | not on PyPI |
| Install | clone and `pip install -e .`, or reach the same models through `gwsurrogate` |
| Import | `import BHPTNRSurrogate` |
| Documentation | `tutorials/` in the repository |
| Key paper | [2407.18319](https://arxiv.org/abs/2407.18319) |

## What it is for

| Task | Where to go |
|---|---|
| Non-spinning waveform, q up to 1e4 | `surrogates.BHPTNRSur1dq1e4.generate_surrogate` |
| Aligned-spin waveform, q up to 1e3 | `surrogates.BHPTNRSur2dq1e3.generate_surrogate` |
| The NR calibration itself | `surrogates.common_utils.nr_calibration`, `fits` |
| Model loading and h5 data | `surrogates.model_utils.load_surrogates` |

## Minimal use

```python
from BHPTNRSurrogate.surrogates import BHPTNRSur1dq1e4
t, h = BHPTNRSur1dq1e4.generate_surrogate(q=100, calibrated=True)

from BHPTNRSurrogate.surrogates import BHPTNRSur2dq1e3
t, h = BHPTNRSur2dq1e3.generate_surrogate(q=50, spin1=0.5, calibrated=True)
```

## Conventions and traps

- **`calibrated` is the single most consequential flag.** `calibrated=False` gives raw
  ppBHPT, which is a different waveform, not a slightly worse one. Always state which you
  used.
- The NR calibration is fitted in the comparable-mass regime and applied everywhere. Its
  accuracy at `q = 10000` is an extrapolation argument, not a measurement.
- The two models overlap in `3 <= q <= 1000` and do not agree exactly there. Which one is
  appropriate depends on spin, not just on `q`.
- Model data are large HDF5 files (order 1 GB for the 1D model, similar for the 2D) that
  are downloaded, not shipped. `common_utils/filehash.py` exists because truncated
  downloads are a real failure mode; let it run.
- Mode content goes to `l = 10`, far beyond what NR surrogates offer. Requesting all 50
  modes when you need 5 is a large and avoidable cost.

## Structure

`CODEMAP.md` in this directory maps both model modules, the shared `common_utils`
calibration and loading infrastructure, and the `model_utils` evaluation engine.

## Falling back to exploration

Mapped against **BHPTNRSurrogate 0.1.0** (repository state of 2026-08-19).

```python
import BHPTNRSurrogate
print(BHPTNRSurrogate.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something. This map lists what was found; it never proves what is absent.
