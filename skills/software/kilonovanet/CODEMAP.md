# kilonovanet: module guide

**Provenance.** Read at commit `c1632fc`, 2021-12-11, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.**

## Layout

| Path | Role |
|---|---|
| `kilonovanet/kilonovanet.py` | `Model`, the public interface |
| `kilonovanet/cvae.py` | `CVAE`, `Encoder`, `Decoder`, the PyTorch network |
| `kilonovanet/observations.py` | Observation handling |
| `models/` | Three trained `.pt` files |
| `data/` | Metadata JSON, filter curves, `GW170817.dat` |
| `notebooks/gw170817_fitting/` | Fitting scripts for the Kasen and Dietrich sets |
| `tests/` | Magnitudes, filter import, GW170817 |
| `environment.yml` | The environment as it was in 2021 |

## `Model`, in `kilonovanet.py`

| Method | Role |
|---|---|
| `__init__(metadata_file, torch_file)` | Loads metadata and network |
| `predict_spectra(physical_parameters, times)` | **The primary call** |
| `predict_magnitudes(...)` | Spectra integrated through filter curves |
| `physical_inputs_to_nn(param_matrix)` | Physical parameters to network conditioning inputs |
| `spectra_to_real_units(y)` | **Undoes the training-time scaling** |

**`physical_inputs_to_nn` and `spectra_to_real_units` bracket the network**, and both are
driven by the metadata JSON. That is why the metadata file and the torch file must match.

## `cvae.py`

| Class | Signature |
|---|---|
| `CVAE` | `image_size=1629, hidden_dim=500, z_dim=20, c=4` |
| `Encoder` | same defaults |
| `Decoder` | same defaults |

| Argument | Meaning |
|---|---|
| `image_size` | Spectral bins, `1629` |
| `hidden_dim` | Hidden layer width |
| `z_dim` | **Latent dimension**, the compression achieved |
| `c` | Conditioning dimension, `4` physical parameters |

**Only the decoder is needed at prediction time.** The encoder exists for training, which
this package does not expose.

## `models/` and `data/`

| File | Model |
|---|---|
| `bulla-bns-latent-20-hidden-1000-CV-4-2021-04-21-epoch-200.pt` | Bulla BNS |
| `bulla-bhns-latent-2-hidden-500-CV-4-2021-04-17-epoch-200.pt` | Bulla BHNS |
| `kasen-bns-latent-10-hidden-500-CV-4-2021-04-17-epoch-200.pt` | Kasen BNS |

Each pairs with `data/metadata_bulla_bns.json`, `metadata_bulla_bhns.json` or
`metadata_kasen_bns.json`. **`CV-4` and `epoch-200` are in the filenames**, so the
conditioning dimension and training length are recoverable from the name alone.

Upstream training grids: Bulla's `bns_m3_3comp` and `bhns_m1_2comp` from
`mbulla/kilonova_models`, and `dnkasen/Kasen_Kilonova_Models_2017`.

`data/filter_data/` holds transmission curves; `data/GW170817.dat` the observations.

## Reading order

1. The README's usage block
2. `kilonovanet.py`, all six methods
3. `data/metadata_bulla_bns.json`, for what the four parameters are
4. `cvae.py`, decoder only
5. `tests/test_gw170817.py`
