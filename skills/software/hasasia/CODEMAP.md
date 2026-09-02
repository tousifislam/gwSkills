# hasasia: module guide

**Provenance.** Read at commit `ffc835a`, 2026-03-19, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.**

## Layout

| Module | Role |
|---|---|
| `sensitivity.py` | **The core**: projections, transmission functions, Fisher matrices |
| `sim.py` | Simulated pulsars and arrays |
| `forecast.py` | Forecasting driver |
| `skymap.py` | Sky-dependent sensitivity |
| `utils.py` | |
| `sensitivity_curves/` | Precomputed curves |
| `docs/`, `paper/` | Notebooks and the publication |

## `sensitivity.py`, by group

### Timing model projection

| Function | Role |
|---|---|
| `R_matrix(designmatrix, N)` | Residual-forming operator |
| `G_matrix(designmatrix)` | **Projection orthogonal to the timing model** |
| `get_Tf(designmatrix, toas, N=None, nf=200, fmin=None, fmax=2e-7, ...)` | **Transmission function** |
| `get_NcalInv(psr, nf=200, fmin=None, fmax=2e-7, freqs=None, ...)` | Projected inverse noise covariance |

**Note the `fmax = 2e-7` Hz default**, roughly one cycle per two months.

### Array combination

| Function | Role |
|---|---|
| `get_KIJ_Inv(spectra, rn_psrs)` | Cross-pulsar blocks |
| `get_KII_Inv(spectra, rn_psrs)` | Auto-pulsar blocks |
| `get_NcalInv_IJ(spectra, rn_psrs)` | Cross terms |
| `get_NcalInv_RRF(K_inv: jax.Array, G, phi, J, ...)` | **JAX path**, rank-reduced |

### Fisher matrices

| Function | Approximation |
|---|---|
| `get_FIM_TMM(spectra, gamma_gwb, A_gwb, rn_psrs)` | Full, timing-model marginalised |
| `get_FIM_fastPTA_Approx(...)` | fastPTA-style approximation |
| `get_FIM_TMM_diag_approx(...)` | **Diagonal only** |
| `get_FIM_fastPTA_diag_approx(...)` | **Diagonal only** |
| `get_var_hc(sens_obj, fim, gamma_gwb_mean, log10A_gwb_mean)` | Variance on the characteristic strain |
| `get_partial_SInv(psr, param, gamma_gwb, A_gwb, freqs)` | Derivatives for the Fisher matrix |

**Four Fisher routes, two of them diagonal approximations.** They do not agree where
parameters are degenerate, which for a PTA is the amplitude against the spectral index.

## Reading order

1. `sensitivity.py:G_matrix`
2. `sensitivity.py:get_Tf`
3. `sensitivity.py:get_NcalInv`
4. `get_KIJ_Inv`, for how the array combines
5. `forecast.py` and `sim.py`
