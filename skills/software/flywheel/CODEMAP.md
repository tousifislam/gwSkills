# flywheel: module guide

**Provenance.** Read at commit `6afb7da`, 2026-05-25, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.**

## Layout

| Path | Role |
|---|---|
| `src/flywheel/` | The installable package, four modules |
| `SNR_timeseries/` | **Generation stage**: scripts producing the package's inputs |
| `examples/` | `low_latency_pe.ipynb` and its jupytext twin, plus SNR generation |
| `scripts/run_snr_timeseries_smoke_test.py` | Compact generation test |
| `data/example/` | One GW190814-like event: SNR time series, mode ratios, PSDs |

## `src/flywheel/`

| Module | Lines | Role |
|---|---|---|
| `workflow.py` | `280` | The pipeline: build terms, run an event, postprocess |
| `coherent_score.py` | `218` | `SearchCoherentScoreHMAS`, extending `cogwheel` |
| `io.py` | `70` | File discovery and HDF5 loading |
| `mode_ratios.py` | `56` | Mode-amplitude-ratio samples and mass-ratio conversion |

### `workflow.py`

| Object | Role |
|---|---|
| `SamplerSettings` | Sampling configuration |
| `make_search_instance` | Builds the coherent-score object for an event |
| `build_dh_mtd` | The `(d\|h)` term, **mode by mode, per time and detector** |
| `build_hh_md` | The `(h\|h)` term, mode by mode |
| `compute_incoherent_lnprob` | Incoherent comparison statistic |
| `generate_samples_from_marg_info` | Draws samples from the marginalization output |
| `run_event` | End to end for one event |
| `postprocess_samples` | |
| `_detector_key` | Detector naming |

**The `dh` and `hh` split is the standard likelihood decomposition**, and building them mode
by mode is what makes the higher-mode marginalization tractable: the extrinsic parameters
enter as coefficients multiplying precomputed per-mode overlaps.

### `coherent_score.py`

`_require_cogwheel` raises a clear error if the optional dependency is absent.
`SearchCoherentScoreHMAS` subclasses `cogwheel`'s `BaseCoherentScoreHM`. **`HMAS` is
higher-mode plus amplitude samples**, which is the distinguishing feature: the mode
amplitude ratios are sampled rather than fixed.

### `io.py`

`find_single_file(directory, pattern)` enforces the one-file-per-pattern convention,
`load_snr_timeseries`, `load_snr_opt_info` and `load_population` read the HDF5 products.

### `mode_ratios.py`

`eta_to_q`, `load_intrinsic_samples(path, samples_per_event=1000)`,
`load_mode_ratio_samples`.

## `SNR_timeseries/`, the generation stage

| Script | Role |
|---|---|
| `compute_snrts_from_catalog.py` | SNR time series for a catalogue of events |
| `compute_mode_snr_ratios_from_catalog.py` | Per-mode amplitude ratios |
| `SNRtsCompute.py` | The computation |
| `SNRtsUtils.py`, `SNRtsGlobals.py` | Helpers and configuration |
| `waveforms.py` | Waveform generation, `IMRPhenomXHM` in the example filenames |

**This stage is where the physics choices are made** and it is not part of the installed
package.

## `data/example/`

| Path | Contents |
|---|---|
| `snr_timeseries/` | `snrs_timeseries_0_to_1.hdf5`, `snrs_opt_info_0_to_1.hdf5`, `detected_events_0_to_1.hdf5` |
| `mode_ratios/` | `sampled_GW190814_median_params_L1-H1-Virgo_O5_LAL-IMRPhenomXHM.h5`, `snrs_{22,33,44}_L1_0_to_5000.txt` |
| `psds/` | `LIGO-P1200087-v18-aLIGO_DESIGN.txt`, `LIGO-P1200087-v18-AdV_DESIGN.txt` |

**The mode-ratio filename records the whole configuration**: GW190814 median parameters,
an L1-H1-Virgo network at O5 sensitivity, `IMRPhenomXHM`. Read it before interpreting any
output.

## Reading order

1. `examples/low_latency_pe.py`
2. `workflow.py:run_event`
3. `workflow.py:build_dh_mtd` and `build_hh_md`
4. `coherent_score.py`
5. `SNR_timeseries/compute_snrts_from_catalog.py`, to see what the inputs assumed
