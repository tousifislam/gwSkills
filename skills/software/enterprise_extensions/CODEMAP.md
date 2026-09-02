# enterprise_extensions: module guide

**Provenance.** Read at commit `0448a5f`, 2026-07-15, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.**

## Layout

| Module | Role |
|---|---|
| `models.py` | **The numbered standard models** |
| `blocks.py` | Composable signal blocks, the layer under `models.py` |
| `model_orfs.py` | **Overlap reduction functions**: Hellings-Downs, monopole, dipole and more |
| `model_utils.py` | Model helpers |
| `hypermodel.py` | **Model selection by sampling a model index** |
| `sampler.py` | Sampler setup, jump proposals |
| `empirical_distr.py` | Empirical proposal distributions |
| `dropout.py` | **Leave-one-pulsar-out tests** |
| `sky_scrambles.py` | **Position-scrambled null distribution** |
| `chromatic/` | Dispersion measure and scattering noise |
| `deterministic.py` | Deterministic sources, including individual binaries |
| `gp_kernels.py` | Non-Fourier Gaussian process kernels |
| `frequentist/` | Optimal-statistic and related estimators |
| `gibbs_sampling/` | Gibbs alternatives |
| `timing.py` | Timing-model parameter variation |
| `load_feathers.py` | Fast pulsar loading |
| `checks.py` | Sanity checks |

## `models.py`, by name

| Function | Line | Configuration |
|---|---|---|
| `model_singlepsr_noise` | `35` | Single pulsar noise |
| `model_1` | `513` | Per-pulsar red noise only |
| `model_2a` | `647` | **Common uncorrelated red noise** |
| `model_general` | `835` | The configurable superset |
| `model_2b` | `1230` | Common with dipole |
| `model_2c` | `1385` | Common with monopole |
| `model_2d` | `1554` | Further common variant |
| `model_3a` | `1717` | **Common with Hellings-Downs correlation** |
| `model_3b` | `1901` | |
| `model_3c` | `2068` | |
| `model_3d` | `2249` | |
| `model_2a_drop_be` | `2416` | Dropout by backend |

**`model_2a` at line `647` and `model_3a` at line `1717` are the pair to read.**

## Reading order

1. `models.py:model_2a` and `model_3a`
2. `model_orfs.py`
3. `blocks.py`, for what those models are assembled from
4. `sky_scrambles.py` and `dropout.py`
5. `hypermodel.py`
