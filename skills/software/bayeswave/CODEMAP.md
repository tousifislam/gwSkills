# BayesWave: code map

**Provenance.** Mapped against bayeswave at commit `3970a54`, dated 2026-04-30, cloned from git.ligo.org, read 2026-09-02. Paths are relative to the repository root. Where the installed code disagrees with this map, the code wins; see `Falling back to exploration` in `SKILL.md`.


## Directory structure

```
src/                              # the sampler, in C (23 .c, 18 .h)
BayesWaveUtils/
├── setup.py
├── bayeswave_pipe/
│   ├── bayeswave_pipe_utils.py   # workflow construction
│   └── __init__.py
├── bayeswave_plot/
│   ├── BW_Flags.py               # the option surface
│   ├── wavelets.py               # the wavelet representation
│   ├── readbwb.py                # read BayesWave output
│   ├── find_trig.py              # trigger handling
│   └── __init__.py
├── wavelet_params/
│   └── get_wavelet_params.py     # extract the fitted wavelets
└── scripts/
    └── delete_corruption.py
```

## Module guide

### `src/`: the sampler
C. The trans-dimensional reversible-jump sampler over Morlet-Gabor wavelets, and the three
competing models: coherent signal, incoherent glitch, Gaussian noise. The physics of the
method is here; the Python is tooling around it.

### `BayesWaveUtils/bayeswave_plot/BW_Flags.py`
The option surface: what a run can be configured to do. Read this to understand a
published configuration.

### `BayesWaveUtils/bayeswave_plot/wavelets.py`
How a reconstruction is represented: the wavelet basis, and the reconstruction of a
waveform from a set of wavelet parameters. The output is a posterior over waveforms, not a
waveform.

### `BayesWaveUtils/bayeswave_plot/readbwb.py`
Reads the sampler's output files, whose structure is the data model. Read it before writing
an analysis.

### `BayesWaveUtils/wavelet_params/get_wavelet_params.py`
Extracts the fitted wavelet parameters, for downstream analyses that need the components
rather than the summed reconstruction.

### `BayesWaveUtils/bayeswave_pipe/`
Workflow construction for running over many segments or events, in the same spirit as
[`../bilby_pipe/SKILL.md`](../bilby_pipe/SKILL.md).

## Build

The C sampler builds against LAL. `BayesWaveUtils` installs separately with `setup.py`.
Installing the Python side does not give you the sampler, the same structure as
[`../COMPAS/SKILL.md`](../COMPAS/SKILL.md).

## Dependencies

C: LAL, GSL. Python: `numpy`, `scipy`, `matplotlib`, `gwpy`, `lalsuite`, and HTCondor for
the pipeline.

## Where it sits

The only model-independent reconstruction tool among the mapped packages. Its natural
companions are [`../pyomicron/SKILL.md`](../pyomicron/SKILL.md) and
[`../iDQ/SKILL.md`](../iDQ/SKILL.md) on the detector-characterisation side, and the
residuals test of general relativity on the physics side.
