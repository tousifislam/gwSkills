# gaiamock: module guide

**Provenance.** Read at commit `dd30fdb`, 2026-05-09, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins**, and the README warns the package is
updated regularly beyond what the demo shows.

## Layout

| File | Lines | Role |
|---|---|---|
| `gaiamock.py` | `2028` | The whole package, flat functions |
| `kepler_solve_astrometry.c` | `2364` | Kepler solver and chi-squared, called by `ctypes` |
| `demo.ipynb` | | The primary documentation |
| `orbit_fitting_tutorial.ipynb` | | Orbit fitting worked through |
| `example_bash_submission.py` | | Cluster submission template |
| `data/epochast.dat` | | Example epoch astrometry |
| `paper/generative_model_dr3.pdf` | | The paper |

**Not in the repository and required:** `healpix_scans/`, `984 MB`, `49152` FITS files,
downloaded separately. Optionally also `gaiamock_mod.py`, `individual_ccds.zip` and
`healpix_16_med_ruwe.npz` for the improved RUWE treatment.

## `gaiamock.py`, by stage

### The C bridge

`read_in_C_functions` loads the compiled shared library. `solve_kepler_eqn_on_array`
delegates the Kepler solve, `xtol = 1e-10`. `get_astrometric_chi2` is the objective the
fitters minimise, also in C.

### Predicting the data

| Function | Role |
|---|---|
| `get_gost_one_position(ra, dec, data_release)` | The scan law at a sky position |
| `rescale_times_astrometry(jd, data_release)` | Time baseline per release |
| `get_realistic_epoch_astrometry_errors(ra, dec, G)` | Per-epoch uncertainties |
| `al_uncertainty_per_ccd_interp(G)` | Along-scan uncertainty against magnitude |
| `predict_astrometry_luminous_binary(...)` | **Main predictor**, takes `m1, m2, f` |
| `predict_astrometry_binary_in_terms_of_a0(...)` | Takes the photocentre axis directly |
| `al_bias_binary(delta_eta, q, f, u=90)` | Unresolved-binary along-scan bias |
| `get_a_mas`, `get_a0_mas` | True and photocentre semi-major axes |

**`get_a0_mas(period, m1, m2, parallax, f)` is the function to understand first.** The `f`
argument is why a dark companion is detectable and a twin is not.

### Fitting: the cascade

| Function | Rung |
|---|---|
| `fit_5par_solution_only`, `get_5par_solution_and_sigma_5d_max` | Single star |
| `check_ruwe` | The gate |
| `check_7par` | Acceleration |
| `check_9par` | Higher-order acceleration |
| `fit_orbital_solution_nonlinear` | 12-parameter Keplerian |
| `fit_orbital_solution_nonlinear_with_parallax_prior` | With a parallax prior |
| `fit_orbital_solution_nonlinear_with_eccentricity_prior` | With an eccentricity prior |
| `fit_full_astrometric_cascade` | **The whole decision tree** |
| `fit_full_astrometric_cascade_with_parallax_prior` | `ruwe_min=1.25`, `P_min=100` |
| `fit_full_astrometric_cascade_with_eccentricity_prior` | `ruwe_min=1.25`, `P_min=10` |
| `run_full_astrometric_cascade` | Predict then fit, from physical parameters |
| `run_only_5par_solution` | The single-star-only path |

**`fit_full_astrometric_cascade` defaults: `ruwe_min=1.4`, `P_min=10`,
`optimizer="periodogram_multistart"`, `skip_acceleration=False`, `reject_outlier=False`.**

### Fitting: parametrisations and errors

| Function | Role |
|---|---|
| `get_astrometric_residuals_12par` | Thiele-Innes residuals |
| `get_astrometric_residuals_12par_campbell` | Campbell residuals |
| `mcmc_fit_with_thiele_innes_elements` | Sampling in Thiele-Innes |
| `mcmc_fit_with_campbell_elements` | Sampling in Campbell |
| `get_uncertainties_at_best_fit_binary_solution` | Covariance at the optimum |

### Statistics that exist because of binning

`predict_reduced_chi2_unbinned_data(chi2_red_binned, n_param, N_points, Nbin=8)` and
`predict_F2_unbinned_data(...)`. The default code bins the CCD measurements within a
transit; Gaia reports unbinned statistics. **These convert between the two, and they are the
seam the RUWE caveat lives in.**

### Galactic model and coordinates

`draw_from_exponential_disk(N, hz_pc=300, hR_pc=2500)`, `xyz_to_galactic`, `xyz_to_radec`.
Optional `mwdust` for extinction.

### Diagnostics

`plot_residuals`, `plot_residuals_7par`, `plot_residuals_9par`,
`get_residuals_12par_solution`. Worth using: the residual structure tells you which rung of
the cascade a system is fighting.

## Reading order

1. `demo.ipynb`
2. `get_a0_mas`, then `predict_astrometry_luminous_binary`
3. `fit_full_astrometric_cascade`
4. The README's RUWE section, before computing any occurrence rate
