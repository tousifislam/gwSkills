# pyEFPE: module guide

**Provenance.** Read at commit `5399e06`, 2026-08-05, on 2026-09-02, with `pyEFPE-LISA` at
`64d41cf`, 2025-11-19, read for comparison. **If the code in front of you disagrees with
this map, the code wins.**

## Layout

| File | Lines | Role |
|---|---|---|
| `pyEFPE/waveform/EFPE.py` | `646` | The `pyEFPE` class, the whole public interface |
| `pyEFPE/waveform/functions.py` | `903` | PN derivatives, precession averaging, integration |
| `pyEFPE/waveform/plugins.py` | `98` | PyCBC frequency- and time-domain plugin registration |
| `pyEFPE/utils/utils.py` | `357` | Interpolation, Wigner matrices, series reversion, elliptic Pi |
| `pyEFPE/utils/constants.py` | `25` | |
| `pyEFPE/utils/compute_mismatches.py` | | Validation helper |
| `Tests/` | | Theory checks, subroutine tests, model validation scripts |

## `EFPE.py`, the class

| Method | Role |
|---|---|
| `__init__(parameters)` | Everything: parses params, sets initial conditions, integrates, builds interpolants |
| `stationary_times(freqs, rtol=1e-12)` | Solves for the SPA stationary point per frequency |
| `compute_D2_mp_exact` | Wigner `D^2` matrices along the precessing frame |
| `interpolate_Apc_prec`, `compute_Apc_prec_interpolated`, `compute_Apc_prec_exact` | Precessing amplitudes, interpolated or exact |
| `interpolate_N2m`, `compute_N2m_interpolated`, `compute_N2m_exact` | Newtonian eccentric mode amplitudes |
| `compute_Amplitudes` | Combines the two |
| `SUA_Amplitudes(times, m, interp_idxs, T_SPA)` | Shifted Uniform Asymptotics correction |
| `generate_waveform(freqs)` | Frequency domain, the primary output |
| `generate_tdomain_waveform(times, delta_t)` | Time domain, absent from the LISA snapshot |
| `return_start_time`, `return_end_time` | Bounds for building a time array |

**`__init__` does the physics.** Constructing the object integrates the radiation-reaction
equations; `generate_waveform` is comparatively cheap evaluation. **This is why changing a
tolerance means rebuilding the object, not re-calling the generator.**

Every `*_exact` method has an `*_interpolated` partner. **That pairing is the `~15x`
speedup**, and it is the first thing to switch off when validating.

## `functions.py`

| Function | Role |
|---|---|
| `initial_conditions_for_RR_eqs(...)` | Initial conditions, with `DJ2_tol=1e-10` on the `J^2` estimate |
| `solve_ivp_RR_eqs_t(...)` | The integration, per-variable `rtol`/`atol` vectors |
| `pyEFPE_PN_derivatives` | Class holding the PN right-hand sides |
| `derivatives_prec_avg` | Precession-averaged derivatives |
| `N20_Newtonian`, `N22_Newtonian` | Newtonian eccentric mode amplitudes |
| `Newtonian_orders_needed(e2, pmax, tol)` | **How many harmonics to keep**, driven by `Amplitude_tol` |
| `compute_ak_SUA(kmax)` | SUA constants, Eqs. (127-128) of arXiv:2106.10291 |
| `basic_prec_quantities`, `prec_avg_quantities_for_Dv` | Precession bookkeeping |
| `precesion_average_factors_betasigma` | With `_large_m` and `_small_m` branches at `mthreas=0.3` |
| `precesion_Euler_angles` | The angles the twisting-up approach would instead approximate |

**`Newtonian_orders_needed` is where eccentricity costs time.** At high `e` the number of
retained harmonics grows, so runtime is a function of eccentricity through this call.

**The `_large_m` / `_small_m` split at `mthreas=0.3` is a numerical stability branch.** Two
series expansions of the same quantity, valid in different regimes. `Tests/test_subroutines/`
contains the checks that they agree at the seam.

## `utils.py`

| Object | Role |
|---|---|
| `ivp_sol_interp` | Wraps a `solve_ivp` solution, supports derivatives and index selection |
| `series_reversion(a, order=5)` | Inverts a series; used for the stationary-time interpolant |
| `my_ellipPI(n, m, phi)` | Complete and incomplete elliptic `Pi` |
| `compute_necessary_Wigner_small_d2`, `compute_necessary_Wigner_D2` | Only the needed `l=2` elements |
| `compute_m2_Y2` | Spin-weighted spherical harmonics, `s=-2`, `l=2` |
| `sorted_vals_in_intervals`, `power_range`, `my_poly`, `my_where` | Numerical helpers |
| `mass_params_from_m1_m2`, `spherical_coords_from_vec` | Parameter conversions |

**`series_reversion` is what makes `stationary_times` fast.** Solving `f(t_SPA) = f` per
frequency by root finding would dominate the cost; reverting the series gives it
analytically to `Series_Reversion_Order`, default `5`.

## `Tests/`

| Directory | Contains |
|---|---|
| `test_theory/` | `correct_PN_derivatives.py` and its test: the PN right-hand sides |
| `test_subroutines/` | Wigner matrices, elliptic `Pi`, `expix` against `sincos`, interval sorting |
| `model_validation/` | Comparisons against other models, mismatch and eccentricity scatter plots |

**`Tests/model_validation/compare_waveforms.py` and `utils_compute_mismatches.py` are the
validation the paper reports.** The LISA snapshot additionally carries
`SEOBNRv5EHM_vs_pyEFPE.py`, a comparison against the eccentric SEOBNR model; see
[`../pyseobnr/SKILL.md`](../pyseobnr/SKILL.md).

## Reading order

1. The `pyEFPE.__init__` docstring, all of it
2. `functions.py:initial_conditions_for_RR_eqs`
3. `functions.py:solve_ivp_RR_eqs_t` and `pyEFPE_PN_derivatives`
4. `EFPE.py:generate_waveform`, then `SUA_Amplitudes`
5. `Tests/model_validation/`
