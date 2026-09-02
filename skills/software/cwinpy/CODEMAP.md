# cwinpy: module guide

**Provenance.** Read at commit `2cbb5be`, 2026-06-13, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.**

## Layout

| Path | Role |
|---|---|
| `cwinpy/heterodyne/` | Stage one: demodulate and downsample |
| `cwinpy/pe/` | Stage two: Bayesian inference |
| `cwinpy/knope/` | Both stages as one pipeline |
| `cwinpy/hierarchical.py` | Population-level inference |
| `cwinpy/data.py` | Heterodyned data containers |
| `cwinpy/signal.py` | The signal model |
| `cwinpy/parfile.py` | **TEMPO-style pulsar parameter files** |
| `cwinpy/condor/` | HTCondor DAG generation |
| `cwinpy/iostream/` | IO |
| `cwinpy/plot.py` | |
| `cwinpy/pkg_data/` | Packaged data |
| `cwinpy/test/` | |

### `heterodyne/`

| File | Role |
|---|---|
| `heterodyne.py` | The driver |
| `base.py` | Core classes |
| `fastheterodyne.pyx` | **Cython inner loop** |

### `pe/`

| File | Role |
|---|---|
| `pe.py` | `PERunner`, `PEDAGRunner`, the `pe` and `pe_pipeline` entry points |
| `likelihood.py` | The likelihood |
| `roq.py` | Reduced-order quadrature acceleration |
| `simulation.py` | Simulated populations |
| `peutils.py` | Result handling |
| `summary.py`, `webpage.py` | Results pages |
| `testing.py` | |

### `knope/`

| File | Role |
|---|---|
| `knope.py` | End-to-end pipeline |
| `skyshift.py` | **Off-source sky positions, for a background distribution** |

## Entry points

`pe`, `pe_cli`, `pe_pipeline`, `pe_pipeline_cli` in `pe/pe.py`; the package installs
command-line scripts for each stage.

## Elsewhere

| Path | Contents |
|---|---|
| `examples/` | Worked cases |
| `docs/` | readthedocs sources |
| `paper/` | The JOSS paper |
| `CITATION.cff` | `10.21105/joss.04568`, Zenodo `10.5281/zenodo.7121400` |

## Reading order

1. `heterodyne/heterodyne.py`
2. `signal.py`, for the model being demodulated against
3. `pe/likelihood.py`
4. `knope/skyshift.py`, for how significance is calibrated
5. `hierarchical.py`
