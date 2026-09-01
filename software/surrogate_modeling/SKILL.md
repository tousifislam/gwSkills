---
name: surrogate_modeling
description: >
  The end-to-end pipeline that produced the NRHybSur and NRSur model families: waveform
  decomposition, SVD, PN-NR hybridization, fitting, error validation, remnant fits, and
  export to gwsurrogate format, for aligned-spin and precessing systems. Load this when
  building an NR surrogate, reproducing how an existing one was built, or exporting a
  model to gwsurrogate.
version: 0.1.0
maturity: provisional
kind: software-map
package: not a Python package
mapped_against: "unversioned, repository state of 2026-05-19"
repository: https://github.com/sxs-collaboration/surrogate_modeling
repository_access: restricted
pypi: none
documentation: repository Quick_Intro/, and https://vijayvarma392.github.io/SurrogateMovie
related: [pySurrogate, gwsurrogate, sxs, BHPTNRSurrogate]
---

# surrogate_modeling

A script-based research repository, not a library: the actual build pipeline behind
NRHybSur3dq8, NRHybSur2dq15, NRSur3dq8 and the precessing models. `pySurrogate` provides
the fitting machinery; this repository provides the waveform-specific pipeline around it
and the decisions that were made in each model.

## Links

| | |
|---|---|
| Repository | https://github.com/sxs-collaboration/surrogate_modeling (access-controlled at time of mapping) |
| PyPI | not on PyPI |
| Install | not a package; run scripts from a checkout |
| Documentation | `Quick_Intro/` in the repository; overview at https://vijayvarma392.github.io/SurrogateMovie |

## What it is for

| Task | Where to go |
|---|---|
| Build an NR surrogate | `AlignedSpin/Scripts/buildNRSurrogate.py` |
| Build a PN surrogate | `AlignedSpin/Scripts/buildPNSurrogate.py` |
| Export to gwsurrogate format | `AlignedSpin/Scripts/convert_to_gwsurrogate.py` |
| Per-model build recipes | `AlignedSpin/NRSurrogate/{NRHybSur3dq8,NRHybSur2dq15,NRSur3dq8,NRSur2dEcc}.py` |
| PN-NR hybridization | `AlignedSpin/Hybridization/` |
| Remnant property fits | `AlignedSpin/RemnantFits/` |
| Error and extrapolation checks | `AlignedSpin/ErrorChecking/`, `GPRTests/` |
| Precessing pipeline | `Precessing/` |
| Mismatch tools | `mismatches/` |
| Sparse grids for high dimensions | `sparse_grids/` |

## Minimal use

```bash
python AlignedSpin/Scripts/buildNRSurrogate.py
python AlignedSpin/Scripts/convert_to_gwsurrogate.py
```

## Conventions and traps

- **The per-model files under `NRSurrogate/` are the authoritative record of how each
  published model was built.** When a paper and the code disagree about a choice, this is
  where the answer is.
- `Playground/` and `Archive/` are explicitly experimental and legacy. Nothing in either
  should be treated as the pipeline.
- Building a surrogate needs the NR training waveforms, which are large and are not in
  this repository. Expect the data step to dominate.
- Hybridization is where most of the systematic error in a hybrid surrogate enters. The
  matching window choice is a physics decision recorded in the build script.

## Structure

`CODEMAP.md` in this directory maps the aligned-spin pipeline in detail plus the
precessing, sparse-grid and mismatch areas.

## Falling back to exploration

Mapped against an **unversioned** checkout (repository state of 2026-05-19). This is a
research repository with no release cadence; directory contents move.

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a script or path named here
does not exist. `ls` the tree before assuming a directory is gone: this repository
reorganises more often than it deletes.
