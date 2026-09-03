# kuibit: module guide

**Provenance.** Read at commit `8bf134a`, 2026-08-27, on 2026-09-02. Pure Python, GPLv3.
**If the code in front of you disagrees with this map, the code wins.**

## Layout

| Path | Role |
|---|---|
| `kuibit/` | The package, flat |
| `examples/` | **Runnable analysis scripts** |
| `docs/`, `NEWS.md`, `CITATION.cff` | |

## The readers

| Module | Reads |
|---|---|
| `cactus_grid_functions.py` | Grid data across dimensions and formats |
| `cactus_scalars.py` | Scalar reductions over time |
| `cactus_waves.py` | **Waveforms, `psi_4` and strain** |
| `cactus_multipoles.py` | Multipole decompositions per radius |
| `cactus_horizons.py` | Horizon output |
| `cactus_twopunctures.py` | **Initial data parameters** |
| `cactus_timers.py` | Performance data |
| `cactus_ascii_utils.py` | ASCII plumbing |

## The analysis layer

| Module | Role |
|---|---|
| `series.py` | Base time-series object |
| `frequencyseries.py` | Frequency domain |
| `grid_data.py`, `grid_data_utils.py` | **The refinement hierarchy** |
| `gw_utils.py` | Waveform utilities |
| `gw_mismatch.py` | Mismatch computation |
| `hor_utils.py` | Horizon utilities |
| `sensitivity_curves.py` | Detector noise curves |
| `masks.py` | Masked data |
| `numerical.py` | Shared numerical base |
| `attr_dict.py`, `argparse_helper.py` | Convenience and script support |
| `data/` | Packaged data |

## The entry point in practice

`kuibit.simdir.SimDir` style access: point at a simulation directory and the readers
discover what is there. **Start from a `SimDir` rather than from a file.**

## Reading order

1. `cactus_waves.py`
2. `grid_data.py`
3. `cactus_multipoles.py`, for extraction radii
4. `gw_mismatch.py` with `sensitivity_curves.py`
5. `examples/`
