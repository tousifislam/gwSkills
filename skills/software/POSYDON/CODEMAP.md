# POSYDON: module guide

**Provenance.** Read at commit `0ec3897`, 2026-08-24, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins**, and the documentation at
posydon.org supersedes both. Version comes from git tags via `setuptools-scm`, so a shallow
clone reports `unknown`.

## Top level

| Path | Role |
|---|---|
| `posydon/` | The package |
| `bin/` | Command-line entry points |
| `grid_params/` | Grid configuration |
| `conda/`, `Dockerfile`, `install.sh` | Environment |
| `docs/`, `dev-tools/` | |

### `bin/`

| Command | Role |
|---|---|
| `get-posydon-data` | **Download the Zenodo grids.** Nothing runs without this |
| `posydon-popsyn` | Run a population |
| `posydon-setup-grid`, `posydon-run-grid` | Build and run MESA grids |
| `posydon-setup-pipeline`, `posydon-run-pipeline` | Post-processing pipeline |
| `compress-mesa` | Shrink MESA output |

## `posydon/binary_evol/`

The evolution engine, organised as steps dispatched by a flow chart.

| Path | Role |
|---|---|
| `flow_chart.py` | **Dispatches a binary to its next step** |
| `binarystar.py`, `singlestar.py` | The objects being evolved |
| `simulationproperties.py` | Assembles the step set for a run |
| `track_match.py` | Matches a binary onto a grid track |
| `MESA/step_mesa.py` | Grid interpolation |
| `DT/step_detached.py` | Detached evolution |
| `DT/step_isolated.py`, `step_disrupted.py`, `step_initially_single.py`, `step_merged.py` | Other states |
| `DT/double_CO.py` | Two compact objects, gravitational radiation |
| `DT/tides/`, `winds/`, `magnetic_braking/`, `gravitational_radiation/` | Detached-phase physics |
| `CE/step_CEE.py` | **Common envelope, outside the grids** |
| `SN/step_SN.py` | Supernova |
| `SN/profile_collapse.py` | **Remnant from the stellar profile** |
| `step_end.py` | Termination |

## `posydon/grids/`

| Module | Role |
|---|---|
| `psygrid.py` | The grid object |
| `io.py`, `lazy_hdf.py` | HDF5 access, lazily |
| `downsampling.py`, `scrubbing.py` | Reducing and cleaning MESA output |
| `post_processing.py` | Turning raw MESA into a usable grid |
| `termination_flags.py` | **How each track ended** |
| `SN_MODELS.py` | Supernova prescriptions available |

## `posydon/interpolation/`

| Module | Role |
|---|---|
| `IF_interpolation.py` | Initial-to-final interpolation |
| `profile_interpolation.py` | Whole-profile interpolation |
| `eep.py` | Equivalent evolutionary points |
| `data_scaling.py` | Feature scaling |
| `constraints.py` | Physical constraints on interpolated output |
| `interpolation.py` | The common interface |

`posydon/active_learning/` refines the grids where interpolation is least certain, which is
why the grids are irregular.

## `posydon/popsyn/`

| Module | Role |
|---|---|
| `binarypopulation.py` | Evolve many binaries |
| `synthetic_population.py` | The resulting population object |
| `population_params_default.ini` | **The default run configuration** |
| `IMFs.py`, `distributions.py` | Initial mass function and companion distributions |
| `independent_sample.py` | Independent sampling of initial parameters |
| `Moes_distributions.py` | **Correlated** Moe and Di Stefano distributions |
| `sample_from_file.py` | Sample a supplied initial population |
| `star_formation_history.py` | Cosmic star formation history |
| `rate_calculation.py`, `norm_pop.py` | Rates and normalisation |
| `selection_effects.py` | **Detector selection** |
| `transient_select_funcs.py`, `GRB.py` | Transient selection, gamma-ray bursts |
| `analysis.py`, `io.py` | |

## Supporting

| Path | Role |
|---|---|
| `utils/data_download.py`, `utils/datasets.py` | Zenodo grid acquisition and the dataset registry |
| `user_modules/` | Injection point for custom steps |
| `visualization/` | Plotting |
| `CLI/` | Command-line plumbing |
| `unit_tests/` | |

## Environment constraints

`scikit-learn == 1.2.2` exactly, `numpy < 2.0.0`, `scipy <= 1.14.1`,
`pandas <= 2.2.3`, `h5py <= 3.12.1`, `astropy <= 6.1.6`. **Pinned tightly enough that
POSYDON wants its own environment.**

## Reading order

1. `binary_evol/flow_chart.py`
2. `popsyn/population_params_default.ini`
3. `binary_evol/MESA/step_mesa.py` and `track_match.py`
4. `grids/termination_flags.py`
5. `popsyn/rate_calculation.py` and `selection_effects.py`
