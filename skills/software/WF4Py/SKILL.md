---
name: WF4Py
description: >
  Vectorised pure-numpy frequency-domain waveform models, TaylorF2 through IMRPhenomXAS
  and IMRPhenomNSBH, written to evaluate a whole catalogue of events at once. Load this
  when you need many waveforms rather than one, or a readable Python reference for a
  Phenom phase. Covers the array-of-events calling convention, the luminosity distance
  in gigaparsecs rather than megaparsecs, and the adimensional cut frequency.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling]
package: WF4Py
mapped_against: "WF4Py at commit 38c5436, 2023-01-17, read 2026-09-02"
repository: https://github.com/CosmoStatGW/WF4Py
repository_access: public
pypi: none
documentation: repository README and https://wf4py.readthedocs.io
related: [gwfast, phenomxpy, lalsuite, pycbc, CHIMERA]
knowledge:
  - knowledge/03_waveform_modelling/phenomenological_construction.md
  - knowledge/03_waveform_modelling/stationary_phase_and_the_time_domain_families.md
  - knowledge/02_binary_dynamics/taylor_approximants.md
  - knowledge/03_waveform_modelling/tidal_phase_and_the_love_number.md
---

# WF4Py

Iacovelli's `WF4Py` is a set of **frequency-domain waveform models written in pure
`numpy`, vectorised over events**. Every model takes a dictionary of arrays, one entry
per parameter, and returns the amplitude and phase for the whole set at once.

It is the waveform layer that `gwfast` grew out of, and the two overlap heavily.
**Use `WF4Py` when you want readable numpy and no automatic differentiation, and
`gwfast` when you want JAX and Fisher matrices**; the model implementations are close
relatives, so a convention established in one usually transfers, and that is worth
checking rather than assuming.

## Links

| | |
|---|---|
| Repository | https://github.com/CosmoStatGW/WF4Py |
| PyPI | not on PyPI, install from the repository |
| Documentation | https://wf4py.readthedocs.io |

```
pip install git+https://github.com/CosmoStatGW/WF4Py
```

**[verified]** 2026-09-02: there is no `WF4Py` project on PyPI, so the git install is
the only route.

## Entry point

```python
import numpy as np
import WF4Py

events = {"Mc": np.array([30.0]), "eta": np.array([0.25]),
          "dL": np.array([0.4]), "iota": np.array([0.0]),
          "chi1z": np.array([0.0]), "chi2z": np.array([0.0])}

model = WF4Py.IMRPhenomXAS()
amp = model.Ampl(np.geomspace(20.0, 1024.0, 1000), **events)
phi = model.Phi(np.geomspace(20.0, 1024.0, 1000), **events)
```

Models available: `NewtInspiral`, `TaylorF2_RestrictedPN`, `IMRPhenomD`,
`IMRPhenomD_NRTidalv2`, `IMRPhenomHM`, `IMRPhenomNSBH`, `IMRPhenomXAS`.

## Conventions and traps

**Every parameter is an array, and the models are vectorised over it.** A scalar will
often work by broadcasting and then fail somewhere non-obvious. Pass arrays.

**Luminosity distance is in gigaparsecs.** Not megaparsecs, which is the LALSuite and
`pycbc` convention, and not metres. `dL = 0.4` means `400` Mpc. **This is the single
most likely way to be wrong by a factor of `1000` with this package**, and it is
silent because the waveform is still a valid waveform.

**Chirp mass is in solar masses and the mass ratio enters as `eta`.** The parameter set
is `(Mc, eta)` rather than `(m1, m2)`. `WFutils` carries the conversions.

**`Phi` is the gravitational-wave phase only.** The docstring is explicit: it excludes
the reference phase and the time of coalescence. **Adding a template to data without
restoring those two terms gives a template that is misaligned in both time and
phase**, which looks like a low match rather than an error.

**`fcutPar` is not always a frequency.** The base class stores it either in hertz, as
for `TaylorF2_RestrictedPN`, or as an adimensional `Mf`, as for the IMR models, and
subclasses may redefine `fcut`. Read the model before comparing cut-off frequencies
across two of them.

**The model declares what it contains.** `is_tidal`, `is_HigherModes`,
`is_Precessing` and `is_eccentric` are attributes on every model, and reading them is
more reliable than inferring capability from the class name.

**`objType` is one of `BBH`, `BNS`, `NSBH`** and selects which parameters are
meaningful. `IMRPhenomD_NRTidalv2` expects `Lambda1` and `Lambda2`;
`skills/knowledge/03_waveform_modelling/tidal_phase_and_the_love_number.md` covers what
those mean and where the 5PN entry point sits.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `waveform_models/` holds one file
per model, all subclassing `WaveFormModel` in `WFclass_definition.py`, and `WFutils.py`
holds the constants and conversions they share.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map
describes commit `38c5436`, which is from January 2023, so it is the oldest map in this
tree and the most likely to have moved. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `WF4Py/__init__.py` for the model list,
then `waveform_models/WFclass_definition.py` for the interface every model implements,
then the model file itself. There is no `__version__`; check the commit with

```
git -C <clone> rev-parse --short HEAD
```

A good probe: evaluate `IMRPhenomD` and `IMRPhenomXAS` on the same event and confirm
the amplitudes agree to within a few percent through the inspiral. If they do not, the
calling convention has changed rather than the physics.
