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

Iacovelli's `WF4Py` is a set of frequency-domain waveform models written in pure
`numpy`, vectorised over events. Every model takes a dictionary of arrays, one entry
per parameter, and returns the amplitude and phase for the whole set at once.

`gwfast` grew out of this waveform layer, and the two overlap heavily. Use `WF4Py` for
readable numpy without automatic differentiation, and `gwfast` for JAX and Fisher
matrices. The model implementations are close relatives, so a convention established in
one usually transfers; check rather than assume.

## Links

| | |
|---|---|
| Repository | https://github.com/CosmoStatGW/WF4Py |
| PyPI | not on PyPI, install from the repository |
| Documentation | https://wf4py.readthedocs.io |

```
pip install git+https://github.com/CosmoStatGW/WF4Py
```

As of 2026-09-02 there is no `WF4Py` project on PyPI, so the git install is the only
route.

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

**Luminosity distance is in gigaparsecs.** Not megaparsecs, the LALSuite and `pycbc`
convention, and not metres. `dL = 0.4` means `400` Mpc. Passing megaparsecs gives an
error of a factor of `1000` with no warning raised, because the waveform is still a valid
waveform.

**Chirp mass is in solar masses and the mass ratio enters as `eta`.** The parameter set
is `(Mc, eta)` rather than `(m1, m2)`. `WFutils` carries the conversions.

**`Phi` is the gravitational-wave phase only.** The docstring states that it excludes
the reference phase and the time of coalescence. A template compared with data without
restoring those two terms is misaligned in both time and phase, which shows up as a low
match rather than an error.

**`fcutPar` is not always a frequency.** The base class stores it either in hertz, as
for `TaylorF2_RestrictedPN`, or as an adimensional `Mf`, as for the IMR models, and
subclasses may redefine `fcut`. Read the model before comparing cut-off frequencies
across two of them.

**The model declares what it contains.** `is_tidal`, `is_HigherModes`,
`is_Precessing` and `is_eccentric` are attributes on every model; read them rather than
inferring capability from the class name.

**`objType` is one of `BBH`, `BNS`, `NSBH`** and selects which parameters are
meaningful. `IMRPhenomD_NRTidalv2` expects `Lambda1` and `Lambda2`;
`skills/knowledge/03_waveform_modelling/tidal_phase_and_the_love_number.md` covers what
those mean and where the 5PN entry point sits.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). `waveform_models/` holds one file
per model, all subclassing `WaveFormModel` in `WFclass_definition.py`, and `WFutils.py`
holds the constants and conversions they share.

## Falling back to exploration

This map describes commit `38c5436`, from January 2023, so the code may well have
moved. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `WF4Py/__init__.py` for the model list,
then `waveform_models/WFclass_definition.py` for the interface every model implements,
then the model file itself. There is no `__version__`; check the commit with

```
git -C <clone> rev-parse --short HEAD
```

Probe: evaluate `IMRPhenomD` and `IMRPhenomXAS` on the same event and confirm
the amplitudes agree to within a few percent through the inspiral. If they do not, the
calling convention has changed rather than the physics.
