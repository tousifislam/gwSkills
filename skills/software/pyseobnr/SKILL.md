---
name: pyseobnr
description: >
  The SEOBNRv5 family of effective-one-body waveform models: SEOBNRv5HM (aligned spin),
  SEOBNRv5PHM (precessing) and SEOBNRv5EHM (eccentric), with higher modes, Cython
  Hamiltonians and post-adiabatic dynamics, NR-calibrated fits, and plugins for PyCBC,
  Bilby and GWSignal. Load this before generating a SEOBNRv5 waveform or asking what its
  calibration covers.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling]
package: pyseobnr
mapped_against: "pyseobnr 0.3.6"
repository: https://git.ligo.org/waveforms/software/pyseobnr
repository_access: public
pypi: https://pypi.org/project/pyseobnr/
documentation: https://waveforms.docs.ligo.org/software/pyseobnr/
related: [lalsuite, teobresums, gwModeller, pycbc, gwModels]
---

# pyseobnr

A single entry point, `GenerateWaveform`, dispatching on an `approximant` string to three
models that share a base class but differ substantially in their dynamics: aligned-spin,
quasi-precessing, and eccentric. The performance-critical parts (Hamiltonian, RHS
evaluation, post-adiabatic dynamics, mode construction) are Cython extensions, so the
Python source shows the orchestration and not the arithmetic.

## Links

| | |
|---|---|
| Repository | https://git.ligo.org/waveforms/software/pyseobnr |
| PyPI | https://pypi.org/project/pyseobnr/ |
| Install | `pip install pyseobnr` |
| Import | `from pyseobnr.generate_waveform import GenerateWaveform` |
| Documentation | https://waveforms.docs.ligo.org/software/pyseobnr/ |

## What it is for

| Task | Where to go |
|---|---|
| Generate a waveform | `generate_waveform.GenerateWaveform` |
| Aligned-spin and precessing models | `models/SEOBNRv5HM.py` |
| Eccentric model | `models/SEOBNRv5EHM.py` |
| Valid mode lists | `models/common.py` (`VALID_MODES`, `VALID_MODES_ECC`) |
| Dynamics integration | `eob/dynamics/integrate_ode{,_prec,_ecc}.py` |
| Merger-ringdown attachment | `eob/waveform/compute_MR.py`, `compute_hlms.py` |
| NR calibration fits | `eob/fits/` (QNM, input-value, merger-ringdown, Hamiltonian a6/dSO) |
| NR remnant formulas | `eob/utils/nr_utils.py` (UIB2016, HBR2016) |
| PE framework plugins | `plugins/{pycbc,bilby,gwsignal}_plugin.py` |

## Minimal use

```python
from pyseobnr.generate_waveform import GenerateWaveform

params = {
    "approximant": "SEOBNRv5HM",   # or SEOBNRv5PHM, SEOBNRv5EHM
    "mass1": 50.0, "mass2": 30.0,
    "spin1z": 0.5, "spin2z": 0.3,
    "f22_start": 20.0,
    "deltaT": 1.0 / 4096,
}
wf = GenerateWaveform(params)
hp, hc = wf.generate_td_polarizations()
hlm = wf.generate_td_modes()
```

## Conventions and traps

- **The available modes differ between models.** `VALID_MODES` and `VALID_MODES_ECC` are
  different lists; requesting a mode the eccentric model does not carry is an error at
  best and a silently dropped mode at worst.
- `f22_start` is the starting frequency of the `(2,2)` mode, not the orbital frequency
  and not a general `f_lower`. Getting this wrong shifts the whole waveform in a way that
  looks like a calibration disagreement.
- Masses are in solar masses here, unlike the raw LALSimulation interface, which takes
  kilograms. Mixing the two conventions is a common and silent error when moving code
  between the two.
- The precessing model integrates quasi-precessing dynamics and rotates from a
  coprecessing frame. Comparing modes against another precessing model requires the frame
  and the spin reference frequency to match.
- `lal` and `lalsimulation` are hard dependencies, as are `pygsl_lite`, `numba`, `qnm`,
  `quaternion` and `scri`. This is a heavy environment, and `scri` in particular pulls
  `spinsfast` and `spherical_functions`.
- The eccentric model is newer and its calibration region is smaller than the aligned-spin
  model's. Its validity range is a physics question, not a code question.

## Structure

`CODEMAP.md` in this directory maps the model classes, the EOB internals (Hamiltonian,
dynamics, waveform, fits), and the plugins, noting which pieces are Cython.

## Falling back to exploration

Mapped against **pyseobnr 0.3.6**.

```python
import pyseobnr
print(getattr(pyseobnr, "__version__", "?"), pyseobnr.__file__)
from pyseobnr.models.common import VALID_MODES, VALID_MODES_ECC
print(VALID_MODES, VALID_MODES_ECC)
```

The Cython boundary matters when exploring: `grep` over `.py` files will not find what
lives in a `.so`. Use `dir()` on the imported extension modules and read the `.pyx`
sources in a checkout. Then go to [`../EXPLORATION.md`](../EXPLORATION.md).
