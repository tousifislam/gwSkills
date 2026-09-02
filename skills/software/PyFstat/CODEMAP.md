# PyFstat: module guide

**Provenance.** Read at commit `aa604ab`, 2026-08-19, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.**

## Layout

| Module | Lines | Role |
|---|---|---|
| `mcmc_based_searches.py` | `3571` | `MCMCSearch` and its five variants |
| `core.py` | `2607` | `ComputeFstat`, `SemiCoherentSearch`, base classes |
| `grid_based_searches.py` | `1665` | `GridSearch` and variants, many defunct |
| `optimal_setup_functions.py` | `292` | **Chooses the semi-coherent setup** |
| `make_sfts.py` | | SFT generation, `Writer` |
| `snr.py` | | Signal-to-noise utilities |
| `tcw_fstat_map_funcs.py` | | Transient F-statistic maps |
| `injection_parameters.py` | | Injection parameter drawing |
| `gridcorner.py` | | Corner plots for grid output |
| `pyCUDAkernels/` | | GPU kernels for the transient map |
| `utils/`, `logging.py` | | |

## `core.py`

| Class | Role |
|---|---|
| `BaseSearchClass` | Shared machinery |
| `ComputeFstat` | **The F-statistic**, coherent |
| `SemiCoherentSearch` | Segmented, incoherently combined |
| `SearchForSignalWithJumps` | Base for glitch handling |
| `SemiCoherentGlitchSearch` | Semi-coherent with glitches |
| `DeprecatedClass`, `DefunctClass` | **Markers for dead API** |

## `mcmc_based_searches.py`

| Class | Role |
|---|---|
| `MCMCSearch` | Coherent, sampled |
| `MCMCSemiCoherentSearch` | Semi-coherent |
| `MCMCFollowUpSearch` | **Progressive coherence ladder** |
| `MCMCGlitchSearch` | With glitches |
| `MCMCTransientSearch` | Transient signals |

## `grid_based_searches.py`

Live: `GridSearch`, `TransientGridSearch`, `SearchOverGridFile`, `GridGlitchSearch`.

Defunct, and still importable: `SliceGridSearch`, `GridUniformPriorSearch`, `SlidingWindow`,
`FrequencySlidingWindow`, `EarthTest`, `DMoff_NO_SPIN`. **Six of ten classes in this module
are dead.**

## Elsewhere in the repository

| Path | Contents |
|---|---|
| `examples/tutorials/` | **The on-ramp** |
| `examples/` | Grid, MCMC, transient, glitch and other cases |
| `docs/` | Sphinx sources for readthedocs |
| `Dockerfile`, `etc/` | Container and configuration |
| `joss-paper/` | The JOSS submission |
| `CITATION.cff`, `codemeta.json` | Citation metadata |

## Reading order

1. `examples/tutorials/`
2. `core.py:ComputeFstat`, then `SemiCoherentSearch`
3. `optimal_setup_functions.py`
4. `mcmc_based_searches.py:MCMCFollowUpSearch`
