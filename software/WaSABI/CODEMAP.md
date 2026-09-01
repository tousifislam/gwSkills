# WaSABI — Code Map

> **Provenance.** Mapped against WaSABI paclet 1.1.3, repository state of 2026-01-29.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
WaSABI/
├── PacletInfo.wl                        # Mathematica paclet metadata (v1.1.3)
├── Kernel/
│   ├── WaSABI.m                        # main package loader
│   ├── BinaryInspiral.m               # binary inspiral evolution
│   ├── Inspiral.m                     # inspiral trajectory computation
│   ├── Waveform.m                     # waveform generation from trajectories
│   └── Utilities.m                    # utility functions
├── AmplitudeModels/
│   ├── 0PASchwarz.m                   # 0PA Schwarzschild amplitude
│   ├── 0PAKerr.m                      # 0PA Kerr amplitude
│   ├── 1PAT1.m                        # 1PA first-order amplitude
│   ├── 1PAT1ea.m                      # 1PA eccentric amplitude
│   ├── 1PAT1R.m                       # 1PA resummed amplitude
│   ├── WaSABI-C.m                     # WaSABI-C combined amplitude model
│   └── WaSABI-C_v0.9.m               # WaSABI-C v0.9
├── InspiralModels/
│   ├── 0PASchwarz.m                   # 0PA Schwarzschild inspiral
│   ├── 0PAKerr.m                      # 0PA Kerr inspiral
│   ├── 1PAT1.m                        # 1PA first-order inspiral
│   ├── 1PAT1ea.m                      # 1PA eccentric inspiral
│   ├── 1PAT1R.m                       # 1PA resummed inspiral
│   ├── WaSABI-C.m                     # WaSABI-C combined inspiral model
│   ├── WaSABI-C_v0.9.m               # WaSABI-C v0.9
│   └── sf_data/stop_conditions/       # inspiral stopping conditions
├── MetadataModels/                      # model metadata (same naming as above)
├── Documentation/                       # Mathematica documentation notebooks
└── docs/                                # web documentation
```

## Module guide

### `Kernel/` — core framework
`WaSABI.m` loads the package and coordinates model selection. `BinaryInspiral.m` and `Inspiral.m` compute orbital evolution using self-force theory. `Waveform.m` generates gravitational waveforms from computed trajectories.

### `AmplitudeModels/` — waveform amplitudes
Gravitational wave amplitude models at different post-adiabatic (PA) orders: 0PA (geodesic, Schwarzschild or Kerr), 1PA (first-order self-force corrections). Includes eccentric (ea) and resummed (R) variants. WaSABI-C is the combined production model.

### `InspiralModels/` — orbital evolution
Inspiral trajectory models at 0PA and 1PA orders, matching the amplitude model hierarchy. Each model defines the orbital evolution equations and stopping conditions.

### `MetadataModels/` — model metadata
Metadata files describing the configuration and validity ranges of each model.

## Dependencies

**Required:** Mathematica 10.2+

## Entry points

```mathematica
<< WaSABI`

(* Generate waveform with WaSABI-C model *)
waveform = WaSABIWaveform[q -> 100, a -> 0.5, Model -> "WaSABI-C"]
```
