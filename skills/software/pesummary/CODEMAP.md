# pesummary: module guide

**Provenance.** Read at commit `3bc32e9`, 2026-07-07, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.**

## Layout

| Path | Role |
|---|---|
| `pesummary/cli/` | **The command surface**, one module per `summary*` command |
| `pesummary/core/` | Sampler-agnostic machinery |
| `pesummary/gw/` | Gravitational-wave specifics |
| `pesummary/io/` | Reading and writing results files |
| `pesummary/conf/`, `utils/` | |
| `examples/`, `docs/`, `containers/` | |

## `cli/`, the commands

### Producing results

| Command | Role |
|---|---|
| `summarypages` | **The full webpage, plots and tables** |
| `summarypageslw` | Lightweight version |
| `summaryplots` | Plots only |
| `summarypublication` | Publication-quality figures |

### Manipulating results

| Command | Role |
|---|---|
| `summarycombine` | Merge results files |
| `summarycombine_posteriors` | **Mix posteriors**, a model-averaging choice |
| `summarymodify` | **Edit a results file** |
| `summarysplit` | Split one file into several |
| `summaryextract` | Pull out a subset |
| `summaryclean` | Clean samples |

### Comparing and classifying

| Command | Role |
|---|---|
| `summarycompare` | Compare results files |
| `summaryjscompare` | **Jensen-Shannon divergence between posteriors** |
| `summaryclassification` | Source classification, `HasNS` and similar |
| `summarydetchar` | Data-quality summary |

### Provenance and process

| Command | Role |
|---|---|
| `summarypipe` | **Reconstruct configuration from a run directory** |
| `summaryrecreate` | Recreate a run |
| `summarygracedb` | Pull from GraceDB |
| `summaryreview`, `summarytest` | LVK review support |

## `gw/`

| Path | Role |
|---|---|
| `conversions/` | **Mass, spin and frame conversions** |
| `cosmology.py` | Cosmology for source-frame quantities |
| `classification.py` | `HasNS` and related |
| `waveform.py` | Waveform generation for reconstruction plots |
| `reweight.py` | **Prior reweighting** |
| `file/`, `plots/`, `cli/`, `notebook/` | |
| `fetch.py` | Download public results |
| `gracedb.py`, `pycbc.py` | Interfaces to those systems |

## `core/`

`file/`, `plots/`, `webpage/`, `js/`, `css/`, `notebook/`, `fetch.py`, `reweight.py`,
`finish.py`. **The webpage machinery lives here**, which is why `pesummary` carries its own
JavaScript and CSS.

## Reading order

1. `cli/`, the command list
2. `gw/conversions/`
3. `gw/cosmology.py`
4. `cli/summaryjscompare.py`
5. `io/`, when a format question arises
