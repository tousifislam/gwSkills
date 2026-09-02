# TIER_GW: module guide

**Provenance.** Read at commit `3d26efd`, 2025-07-16, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.** The repository is one notebook, so this map
is a guide to its cells.

## Layout

| File | Role |
|---|---|
| `Glitches_ML.ipynb` | Everything. `51` cells, roughly `227` kB with outputs |
| `README.md` | A pointer to a tokenized Zenodo record |
| `LICENSE` | |

**There is no package.** No `setup.py`, no `pyproject.toml`, no module, no tests.

## Required data, not in the repository

Downloaded from Zenodo through the tokenized link in the README, into a local directory the
notebook calls `Data/O3b`:

| File | Contents |
|---|---|
| `Cands_bank_{ib}.pkl` | Summary statistics for candidates, per template bank `ib` |
| `inds_sorted_{ib}.pkl` | Sorted index sets, including the extra-injection group |

`ib = 9` in the shipped cell.

## Notebook structure

| Cells | Stage |
|---|---|
| `0`-`4` | Imports, thread pinning, bank selection, data directory |
| `5`-`9` | Load candidates and injections, identify coincident injections, find `triglist_dim` |
| `10`-`15` | `triglist_pad_fn`, feature extraction across all candidate sets |
| `16`-`23` | **Random forest**: feature assembly, train/test split, training, score histograms |
| `24`-`38` | **`NeuralRatioEstimator`**: a PyTorch MLP classifier, trained and scored |
| `39`-`50` | **Deep sets** over the trigger list |

## The feature block, cell 12

```
First index    0 : H1,  1 : L1
Second index   0 : Band eraser mask        (arXiv:2405.17400)
               1 : Time to the area removed (hole) by the LIGO pipeline
               2 : Norm fac
               3 : PSD drift
               4 : Trigger list
```

Cell `13` gives the two definitions in LaTeX:

```
PSD_drift  =  < PSD_global(f) / PSD_local(f) >
Norm_fac   =  int df  |h_norm(f)|^2 / ...
```

## Key functions defined inline

| Function | Cell | Role |
|---|---|---|
| `triglist_pad_fn(triglist, length=3, triglist_dim=4)` | `10` | Pads trigger lists, sorted by descending SNR |
| `input_data_ML(ind_det=0)` | `21` | Assembles training inputs, labels and weights |
| `log_prob_det(ind_det)` | `22` | Trains the forest and returns log-probabilities |
| `build_mlp(input_dim, hidden_dim, output_dim, layers, activation)` | `27`, `42` | Shared MLP builder, `ReLU` then `GELU` |
| `NeuralRatioEstimator(in_dim=20, layers=8)` | `30` | Classifier whose output is a likelihood ratio |
| `to_tensor_on_device(x, device)` | `29` | |

## Settings worth noting

| Setting | Value | Where |
|---|---|---|
| `train_iters` | `4` | Cross-validation folds, cell `19` |
| `pad_length` | `3` | Trigger list padding, cell `14` |
| `batch_size` | `10000` | MLP training, cell `31` |
| `layers_classifier` | `6` | MLP depth, cell `31` |
| `hidden_dim` | `16` | Inside `NeuralRatioEstimator`, cell `30` |
| epochs | `1000` | Cell `34` |
| `MKL_NUM_THREADS`, `OMP_NUM_THREADS` | `1` | Cell `1` |

**Checkpoints are written as `NN_classifier_{i_test}_{det}.pt`** and reloaded before
evaluation, so the reported scores come from the best validation epoch rather than the last.

## Reading order

1. Cell `12`, the feature index block
2. Cell `13`, the two definitions
3. Cell `19`, the split that avoids nearby times
4. Cells `21`-`23`, the random forest
5. Cell `30`, `NeuralRatioEstimator`
6. Cells `39`-`43`, the deep sets model
