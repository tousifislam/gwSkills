# pygwb: module guide

**Provenance.** Read at commit `23e4bb3`, 2026-04-23, from `git.ligo.org/pygwb/pygwb`, on
2026-09-02. **If the code in front of you disagrees with this map, the code wins**, and note
that the PyPI release is roughly two years older than this tree.

## Layout

| Path | Role |
|---|---|
| `pygwb/` | The library |
| `pygwb_pipe/` | **Production scripts and configuration** |
| `tutorials/`, `docs/` | |
| `test/` | |

## `pygwb/`, by role

### The measurement

| Module | Role |
|---|---|
| `detector.py` | One interferometer |
| `baseline.py` | **`Baseline`**, one detector pair, the analysis unit |
| `network.py` | Several baselines |
| `orfs.py` | **Overlap reduction functions**, `521` lines |
| `coherence.py` | Coherence between channels |
| `spectral.py` | Spectral estimation |
| `omega_spectra.py` | `OmegaSpectrogram`, `OmegaSpectrum`, `reweight_spectral_object` |

`orfs.py` functions: `Tplus`, `Tminus`, `Vplus`, `Vminus`, `Splus`, `Sminus`,
`T_right_left`. **Tensor, vector, scalar, and a parity basis.**

`Baseline` methods: `overlap_reduction_function`, `orf_polarization` (property and setter),
`tensor_overlap_reduction_function`, `vector_overlap_reduction_function`,
`scalar_overlap_reduction_function`, `set_frequency_mask(notch_list_path, apply_notches)`.

### Data conditioning

| Module | Role |
|---|---|
| `preprocessing.py` | Conditioning before the statistic |
| `notch.py` | **Line notching** |
| `delta_sigma_cut.py` | `dsc_cut`, `run_dsc`: variance-inconsistency segment rejection |

### Combination and validation

| Module | Lines | Role |
|---|---|---|
| `postprocessing.py` | `471` | `postprocess_Y_sigma`, `odd_even_segment_postprocessing`, `calc_Y_sigma_from_Yf_sigmaf`, `calculate_point_estimate_sigma_spectra`, `combine_spectra_with_sigma_weights` |
| `statistical_checks.py` | `1834` | **`StatisticalChecks`**, `run_statistical_checks_from_file` |
| `simulator.py` | | Injected backgrounds |
| `pe.py` | | Parameter estimation, via `bilby` |
| `background.py` | | Background models |

### Support

`parameters.py`, `constants.py`, `util.py`, `html.py`.

## `pygwb_pipe/`

| Script | Role |
|---|---|
| `pygwb_pipe` | The per-job analysis |
| `pygwb_combine` | Combine jobs |
| `pygwb_stats` | Statistical checks |
| `pygwb_pe` | Parameter estimation |
| `pygwb_simulate` | Injections |
| `pygwb_dag` | HTCondor DAG |
| `pygwb_html` | Results pages |
| `pygwb_create_isotropic_workflow` | **Isotropic** workflow construction |
| `parameters.ini`, `workflow_config.ini` | Configuration |
| `Official_O3_HL_notchlist.txt` | **The O3 Hanford-Livingston notch list** |

## Reading order

1. `baseline.py:Baseline`
2. `orfs.py`
3. `delta_sigma_cut.py` and `notch.py`
4. `postprocessing.py`
5. `statistical_checks.py`, at least its entry point
