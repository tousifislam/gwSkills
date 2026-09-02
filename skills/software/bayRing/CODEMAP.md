# bayRing: module guide

**Provenance.** Read at commit `af93908`, 2026-05-18, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.** The PyPI release `1.0.0` (2023-08-25) is a
much older tree and this map does not describe it.

## Layout, by size

| Module | Lines | Role |
|---|---|---|
| `postprocess.py` | `3782` | Posteriors, point estimates, plots, strain reconstruction |
| `NR_waveforms.py` | `2088` | Catalog readers, and `sxs`/numba compatibility shims |
| `inference.py` | `1379` | Samplers, likelihoods, minimization, error estimation |
| `initialise.py` | `1047` | Config parsing and validation |
| `waveform_utils.py` | `727` | Alignment, mismatch, PSD and ACF handling |
| `bayRing.py` | `441` | Entry point, start-time scan orchestration |
| `template_waveforms.py` | `380` | `WaveformModel`, the templates themselves |
| `QNM_utils.py` | `343` | Linear, quadratic and tail mode bookkeeping |
| `injection.py` | `221` | Synthetic-signal construction |
| `utils.py` | `217` | Path handling, RIT format reader, finite differences |

**`postprocess.py` being the largest module is characteristic of the problem.** Ringdown
inference produces answers that cannot be read off a single number, and most of the
package's mass is in presenting the result carefully.

## `template_waveforms.py`

One class, `WaveformModel`, extending `cpnest.model.Model`. Its constructor is the honest
summary of the package's scope:

```
wf_model, N_ds_modes, Kerr_modes, tail, tail_modes, quadratic_modes,
KerrBinary_version='London2018', KerrBinary_amp_nc_version='bmrg-Jmrg',
TEOB_template='RatExp', TEOB_merger_data=1, TEOB_global_fit=0
```

**Every one of those is a modelling choice that moves the answer.** `KerrBinary_version`
selects between `London2018` and `Carullo2024` amplitude fits; the latter carries
noncircular parameters `Emrg`, `Jmrg`, `bmrg` taken from the NR metadata.

Note `if not(self.wf_model=='KerrBinary'): wf_r = -wf_r`: **a sign convention that differs
between templates**, applied inside the model. Conventions like this are why
`skills/knowledge/03_waveform_modelling/` insists on stating them.

## `inference.py`

| Object | Role |
|---|---|
| `linear_inversion_methods`, `point_estimate_methods` | `'Linear-inversion'`, `'Minimization'` |
| `_regularized_symmetric_inverse(matrix, eigenvalue_tol)` | **Regularised covariance inverse** |
| `estimate_least_squares_parameter_errors` | Errors from the least-squares covariance |
| `read_parameter_bounds`, `read_parameter_start_minimization` | Priors and seeds, `nseeds` restarts |
| `minimization_railing_check(..., tolerance=2.0)` | Flags parameters pinned at a prior edge |
| `minimization_constraint_residuals` | Constrained least squares |
| `_register_dynamic_inference_model` | Builds the sampler model class at run time |

**The dynamic model class construction matters for debugging**: the class you are running
does not exist as source text, which is why `_base_class_descriptor` and
`_dynamic_inference_model_class_name` exist. `cpnest` workers using `spawn` must pickle it.

## `QNM_utils.py`

| Function | Role |
|---|---|
| `read_linear_modes`, `read_Kerr_modes` | Fundamental and overtone frequencies via `qnm` |
| `read_quad_modes`, `construct_full_modes` | Quadratic modes at sums of linear frequencies |
| `read_tail_modes` | Late-time power-law tail |
| `construct_single_QNM_cached_dict` | Caching, including a `charge` argument |
| `qnm_data_available` | Guard for missing `qnm` data files |

## `NR_waveforms.py`

Catalog readers for SXS, RIT, Teukolsky and RWZ-envelope simulations,
`read_RWZ_env_simulation_parameters` and `read_Teukolsky_simulation_parameters` among them,
plus `read_injection_modes`.

**The first two hundred lines are compatibility shims**, not physics:
`_patch_sxs_numba_bitwise_decoder`, `_sxs_numpy_xor`, `_sxs_numpy_diff`,
`_quaternionic_numpy_exp`. They patch `sxs` and `quaternionic` numba paths. Treat them as a
version-fragility warning.

## `waveform_utils.py`

| Function | Role |
|---|---|
| `amp_phase_from_re_im` | |
| `mismatch_waveforms(deltaT_deltaPhi, ...)` | Mismatch optimised over time and phase shift |
| `align_waveforms_with_mismatch`, `align_waveforms_at_peak` | The two alignment conventions |
| `find_peak_time(t, A, ecc)` | Peak location, eccentricity-aware |
| `compute_condition_number(acf)` | **Conditioning of the noise covariance** |
| `acf_from_asd_no_window_at_edges` | ACF from an ASD file |
| `extract_and_compute_psd_parameters` | |

**`align_waveforms_with_mismatch` against `align_waveforms_at_peak` is a real fork.**
`skills/pitfalls/waveform_modeling/alignment_window_dependence.md` records what the choice
costs.

## `bayRing.py`

`main` plus the start-time machinery: `_prepare_start_time_parameters`,
`_run_single_start`, `_run_start_time_job`, `_run_start_times_parallel`,
`_run_scan_jobs_parallel`. Two levels of parallelism, `scan_workers` and
`start_time_workers`.

## Configuration

`config_files/` ships paired full and `_quick` configs across catalogs and templates:
`Kerr`, `Damped_sinusoids`, `KerrBinary_London`, `TEOBPM_HypTan`, plus a noncircular
RIT case. Sections: `[I/O]`, `[NR-data]`, `[Injection-data]`, `[Model]`, `[Inference]`,
`[Priors]`.

`[NR-data] error` is the field to read first. `[Inference] t-start` and `t-end` bound the
scan.

## Tests

`tests/` is substantial and unusually informative for reading the package:
`test_start_time_ranges.py`, `test_higher_mode_mismatch.py`, `test_symmetry.py`,
`test_catalog_filters.py`, `test_scoring.py`, `test_template_waveforms.py`.

## Reading order

1. A `_quick` config
2. `initialise.py`, for what the config means
3. `template_waveforms.py:WaveformModel`
4. `QNM_utils.py`
5. `inference.py`, `_regularized_symmetric_inverse` and `minimization_railing_check`
