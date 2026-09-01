# surrogate_modeling — Code Map

> **Provenance.** Mapped against unversioned, repository state of 2026-05-19.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
surrogate_modeling/
├── AlignedSpin/
│   ├── utils_aligned.py                # shared utilities for aligned-spin surrogates
│   ├── Scripts/
│   │   ├── buildNRSurrogate.py         # build NR-calibrated surrogates
│   │   ├── buildPNSurrogate.py         # build PN-based surrogates
│   │   ├── buildRemnantFits.py         # build remnant property fits
│   │   ├── convert_to_gwsurrogate.py   # export to gwsurrogate format
│   │   ├── decompose.py                # waveform decomposition
│   │   └── generateWaveform.py         # waveform generation
│   ├── NRSurrogate/
│   │   ├── NRHybSur2dq15.py           # NRHybSur2dq15 builder
│   │   ├── NRHybSur3dq8.py            # NRHybSur3dq8 builder
│   │   ├── NRSur3dq8.py               # NRSur3dq8 builder
│   │   └── NRSur2dEcc.py              # eccentric surrogate builder
│   ├── Hybridization/                  # PN-NR hybridization tools
│   ├── RemnantFits/                    # remnant fit construction
│   ├── ErrorChecking/                  # validation and error analysis
│   ├── GPRTests/                       # GPR extrapolation tests
│   └── ExampleSurrogates/              # example builds (1d, 3d, BHNS)
├── Precessing/                          # precessing surrogate tools
├── sparse_grids/                        # sparse grid methods
├── mismatches/                          # mismatch computation tools
├── utils/                               # general utilities
├── BFIParams/                           # parameter space tools
├── PN/                                  # post-Newtonian tools
├── LALModels/                           # LAL model interfaces
├── Quick_Intro/                         # introductory examples
├── Playground/                          # experimental code
└── Archive/                             # legacy code
```

## Module guide

### `AlignedSpin/` — aligned-spin surrogate pipeline
Complete pipeline for building aligned-spin NR surrogates: waveform decomposition, SVD, fitting, hybridization with PN, error validation, remnant fits, and gwsurrogate export.

### `Precessing/` — precessing surrogate tools
Tools for building surrogates for precessing BBH systems.

### `sparse_grids/` — sparse grid methods
Sparse grid interpolation for high-dimensional parameter spaces.

### `mismatches/` — waveform comparison
Tools for computing waveform mismatches and faithfulness metrics.

## Dependencies

**Hard:** numpy, scipy, h5py, gwtools, pySurrogate

**Optional:** gwsurrogate, lalsuite, scikit-learn

## Entry points

Script-based repository. Run scripts directly:

```bash
python AlignedSpin/Scripts/buildNRSurrogate.py
python AlignedSpin/Scripts/convert_to_gwsurrogate.py
```
