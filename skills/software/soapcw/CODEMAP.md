# soapcw: module guide

**Provenance.** Read at commit `c08dff8`, 2025-12-19, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.** Note the unmaintained LIGO-hosted copy this
map does not describe.

## Layout

| Path | Role |
|---|---|
| `src/soapcw/` | The library |
| `src/soapcw_pipeline/` | HTCondor DAG generation and HTML output |
| `containers/` | Container definitions |
| `docs/` | Documentation sources |
| `logo/` | Includes `vitmap_ex.png`, an example Viterbi map |

## `src/soapcw/`

| Path | Role |
|---|---|
| `soap.pyx` | **The Viterbi recursion**, in Cython |
| `line_aware_stat/` | **The two-detector line-aware statistic** |
| `cw/` | SFT handling and data generation |
| `cnn/` | Convolutional follow-up on Viterbi maps |
| `tools/` | Utilities |
| `neville/` | Interpolation |
| `soap_config_parser.py`, `default.ini` | Configuration |
| `cli.py` | Command-line entry, `main(args=None)` |
| `glibc_fix.h` | A portability shim |

### `cw/`

| File | Role |
|---|---|
| `load_sfts.py`, `sft.py` | Read short Fourier transforms |
| `make_sfts.py` | Produce them |
| `generate_data.py`, `timeseries.py` | Simulated data |
| `tools.py` | |

### `cnn/`

| File | Role |
|---|---|
| `train_model.py` | Training |
| `generate_train_data.py` | From real data |
| `generate_gaussian_train_data.py` | **From Gaussian noise, so no instrumental lines** |
| `generate_test_data.py` | |
| `narrowband_sfts.py` | Narrowbanding for input |
| `cnn_data_gen.py`, `cnn_data_dag_gen.py` | Dataset construction, serial and DAG |
| `benchmark_model.py` | |
| `keras/`, `pytorch/` | **Two backends** |
| `init_files/` | Initial configurations |

## `src/soapcw_pipeline/`

| File | Role |
|---|---|
| `make_dag_files_astro.py` | Astrophysical search DAGs |
| `make_dag_files_lines.py` | **Line study DAGs** |
| `html/`, `css/`, `images/` | Results pages |

## Reading order

1. `src/soapcw/soap.pyx`
2. `src/soapcw/line_aware_stat/`
3. `src/soapcw/cw/load_sfts.py`
4. `src/soapcw/cnn/train_model.py` and whichever backend it imports
