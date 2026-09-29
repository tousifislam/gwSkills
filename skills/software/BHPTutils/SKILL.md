---
name: BHPTutils
description: >
  Working utilities for handling black hole perturbation theory waveform data: loaders and
  format conversion for ppBHPT output, wiggle detection and denoising, alpha-beta NR
  calibration, mode decomposition and alignment, and three approaches to gravitational
  wave memory. Load this when processing raw BHPT simulation data, denoising point-particle
  waveforms, or performing an NR calibration by hand.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [perturbation_theory, waveform_modelling]
package: bhpt_utils
mapped_against: "unversioned, repository state of 2024-11-17"
repository: https://github.com/tousifislam/BHPTutils
repository_access: restricted
pypi: none
documentation: repository examples/
related: [BHPTNRSurrogate, gwModeller, gwtools, gwModels]
---

# BHPTutils

The code beneath `BHPTNRSurrogate` that turns raw ppBHPT simulation output into surrogate
training data: loading, cleaning, denoising, calibrating. Much of it was later reorganised
into `gwModeller`; the two overlap and `gwModeller` is the more maintained of the pair.

## Links

| | |
|---|---|
| Repository | https://github.com/tousifislam/BHPTutils (access-controlled at time of mapping) |
| PyPI | not on PyPI |
| Install | add the checkout to `PYTHONPATH`, or install via a `.pth` file |
| Import | `import bhpt_utils` |
| Documentation | `examples/` notebooks in the repository |

The repository name (`BHPTutils`) and import name (`bhpt_utils`) differ.

## What it is for

| Task | Where to go |
|---|---|
| Load ppBHPT data (.dat, .npy, .txt, .h5) | `bhpt_utils.data_handling.data_load` |
| Convert between formats | `bhpt_utils.data_handling.datafile_conversion` |
| Detect and remove wiggles | `bhpt_utils.denoise.denoise_wrappers` |
| Alpha-beta NR calibration | `bhpt_utils.nrcalib.alpha_beta_calibration` |
| GW memory (kludge, MWM, PN) | `bhpt_utils.memory.{kludge,mwm,pn_calculations}` |
| Align, decompose, plot | `bhpt_utils.core` |

## Minimal use

```python
from bhpt_utils.data_handling.data_load import *
from bhpt_utils.denoise.denoise_wrappers import *
from bhpt_utils.nrcalib.alpha_beta_calibration import *
```

## Conventions and traps

- **`.dat` and `.npy` BHPT files carry opposite phase conventions.** The loaders detect
  this from the phase direction. Bypassing the loaders gives a time-reversed phase with no
  warning.
- Wiggles in ppBHPT data are a numerical artifact of the source term, and they dominate
  `dh/dt`, so any flux or memory calculation downstream depends on the smoothing
  parameters. Those parameters are mode-dependent by design.
- The three memory routines are three different physical approximations, and they
  disagree.
- `bhpt_utils/ancients/` is explicitly legacy. Do not build on it.
- The repository has been observed to need a `cumtrapz` fix under SciPy 1.14 and later
  (`scipy.integrate.cumtrapz` was removed in favour of `cumulative_trapezoid`).

## Structure

`CODEMAP.md` in this directory maps the five subpackages and the legacy area.

## Falling back to exploration

Mapped against an unversioned checkout (repository state of 2024-11-17); expect drift.

```python
import bhpt_utils
print(bhpt_utils.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, or you are about to say this package cannot do something. Prefer
`gwModeller` where the two overlap.
