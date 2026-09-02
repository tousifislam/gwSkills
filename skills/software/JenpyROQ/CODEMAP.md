# JenpyROQ: module guide

**Provenance.** Read at commit `77ecb8d`, 2026-05-09, on 2026-09-02. **If the code in
front of you disagrees with this map, the code wins.**

## Layout

| Module | Lines | Role |
|---|---|---|
| `jenpyroq.py` | `615` | The `JenpyROQ` class: basis construction and EIM |
| `waveform_wrappers.py` | `475` | Approximant adapters, one wrapper per model family |
| `initialise.py` | `383` | Config parsing, parameter checking, git provenance |
| `post_processing.py` | `304` | Validation, mismatch tests, diagnostic plots |
| `parallel.py` | `215` | Serial, multiprocessing and MPI pools behind one interface |
| `__main__.py` | `215` | CLI, logging |
| `linear_algebra.py` | `32` | Inner product, normalisation, projection, Gram-Schmidt |

## `linear_algebra.py`, all of it

| Function | Note |
|---|---|
| `scalar_product(vec1, vec2, df, weights=1.)` | The inner product; `weights` is where a PSD enters |
| `normalise_vector(vec, df)` | |
| `projection(u, v)` | |
| `gram_schmidt(basis, vec, df)` | **Single-pass**, not iterated |

**Thirty-two lines carry the entire numerical foundation of the package.** Every basis
element, every error and every mismatch flows through `scalar_product`, so the `df` and
`weights` arguments are the definition of the norm the tolerances are measured in.

## `jenpyroq.py`

One class, `JenpyROQ`, holding the staged construction: pre-basis search, training-set
generation, enrichment cycles, basis growth to tolerance, and empirical interpolation node
selection. The stages correspond one to one with the config sections.

## `post_processing.py`

| Function | Produces |
|---|---|
| `compute_mismatch_of_all_terms` | Mismatch at a parameter point for linear and quadratic |
| `test_roq_error` | The main validation sweep, parallelised |
| `plot_representation_error` | Error across the box |
| `plot_maximum_empirical_interpolation_error` | The maximum, per iteration |
| `plot_number_of_outliers` | **The plot to read** |
| `plot_preselection_residual_modula` | Pre-basis diagnostics |
| `histogram_basis_params` | Where in the box the basis elements came from |
| `histogram_frequencies` | Where the empirical nodes landed |

**`histogram_basis_params` is the most informative diagnostic in the package.** The greedy
returns training *parameter points*, so this histogram shows which corner of the box the
model found hard. A basis drawn overwhelmingly from one edge is a warning about the box,
not about the algorithm.

## `parallel.py`

`SerialPool` and `MPIPool` present the same interface as a multiprocessing pool, selected
by the `parallel` config value. `eval_func_tuple` is the standard trick for passing several
arguments through a `map`.

## `initialise.py`

`read_config` is the authority on every option name. `store_git_info` records the commit
into the output directory, so a produced basis carries its provenance. `check_skip_parameter`
handles parameters a given approximant does not support, including NRPMw recalibration
names.

## Configuration

`config_files/config_MLGW-BNS_LVK_GW170817_release.ini` is the reference. Sections:
`[I/O]`, `[Parallel]`, `[Waveform_and_parametrisation]`, `[ROQ]`, `[Training_range]`,
`[Test_values]`.

`config_files/Test_configs/` holds smaller cases. `scripts/seglen_computation.py` sizes the
segment length, and `scripts/edit_configs.py` batch-edits configs.

## Reading order

1. The release config, all of it
2. `linear_algebra.py`, all thirty-two lines
3. `initialise.py:read_config`
4. `jenpyroq.py`
5. `post_processing.py:test_roq_error`
