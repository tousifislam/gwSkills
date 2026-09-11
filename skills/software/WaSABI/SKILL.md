---
name: WaSABI
description: >
  A Mathematica package from the Black Hole Perturbation Toolkit for self-force waveforms
  of asymmetric-mass binaries: inspiral trajectories and waveform amplitudes at 0PA
  (geodesic, Schwarzschild or Kerr) and 1PA (first-order self-force) orders, including
  eccentric and resummed variants, with WaSABI-C as the production model. Load this for
  self-force or EMRI waveform generation in Mathematica.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling, perturbation_theory]
package: not a Python package (Mathematica paclet)
mapped_against: "WaSABI paclet 1.1.3, repository state of 2026-01-29"
repository: https://github.com/BlackHolePerturbationToolkit/WaSABI
repository_access: public
pypi: none
documentation: https://bhptoolkit.org/WaSABI/
related: [BHPTNRSurrogate, BHPTNR_Remnant, gwModeller]
---

# WaSABI

The only non-Python entry in this tree. WaSABI is a Mathematica paclet, part of the Black
Hole Perturbation Toolkit, generating self-force waveforms for asymmetric mass-ratio
binaries. The structure mirrors itself three ways: for each model there is an inspiral
model, an amplitude model, and a metadata file describing its validity range.

`gwModeller.waveform_models.wasabi` drives it from Python through `wolframclient`, which
requires a Wolfram Engine.

## Links

| | |
|---|---|
| Repository | https://github.com/BlackHolePerturbationToolkit/WaSABI |
| PyPI | not on PyPI |
| Install | Mathematica paclet; requires Mathematica 10.2 or later |
| Load | `<< WaSABI` |
| Documentation | https://bhptoolkit.org/WaSABI/, plus `Documentation/` notebooks in the repository |
| Archive | [10.5281/zenodo.16358046](https://doi.org/10.5281/zenodo.16358046) |

## What it is for

| Task | Where to go |
|---|---|
| Load the package, select a model | `Kernel/WaSABI.m` |
| Inspiral trajectory | `Kernel/{BinaryInspiral,Inspiral}.m`, `InspiralModels/` |
| Waveform from a trajectory | `Kernel/Waveform.m`, `AmplitudeModels/` |
| Model validity ranges | `MetadataModels/` |
| Production model | `WaSABI-C` (inspiral, amplitude and metadata files of that name) |

## Minimal use

```mathematica
<< WaSABI`

waveform = WaSABIWaveform[q -> 100, a -> 0.5, Model -> "WaSABI-C"]
```

## Conventions and traps

- **The PA order is the accuracy statement.** 0PA is adiabatic (geodesic-driven), 1PA
  adds the first-order self-force correction. The two are not close for the phase over an
  EMRI inspiral, which is the whole point of the 1PA programme.
- Amplitude model and inspiral model must be the same model. The parallel directory
  structure makes it easy to mix a 1PA inspiral with a 0PA amplitude, which is neither.
- `MetadataModels/` carries the validity range for each model, and it is not decorative.
  Model files named `_v0.9` are earlier versions kept alongside the current ones.
- Driving it from Python needs `wolframclient` plus a licensed Wolfram Engine. That
  dependency is the usual reason `gwModeller.waveform_models.wasabi` is unavailable.
- The eccentric (`ea`) and resummed (`R`) variants are separate models with separate
  validity ranges, not options on one model.

## Structure

`CODEMAP.md` in this directory maps the kernel, the three parallel model directories, and
the documentation.

## Falling back to exploration

Mapped against **WaSABI paclet 1.1.3** (repository state of 2026-01-29).

```mathematica
PacletFind["WaSABI"]
```

For a Mathematica paclet the exploration protocol in
[`../EXPLORATION.md`](../EXPLORATION.md) has to be adapted: use `Names["WaSABI`*"]` for
the public symbol list and `?SymbolName` for usage messages, and read `PacletInfo.wl` for
the version. The `Documentation/` notebooks are the reference. This map lists what was
found; it never proves what is absent.
