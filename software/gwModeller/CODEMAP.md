# gwModeller — Code Map

> **Provenance.** Mapped against gwModeller 0.2.0, repository state of 2026-08-19.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

> Agent-oriented index of every public class/function, plus the import/data-flow graph.
> Generated 2026-07-14, last updated 2026-07-15. Regenerate when signatures change:
> `grep -nE '^(class |def )' gwModeller/**/*.py`
> Paper↔module map for `eccentricity/`: see `gwModeller/eccentricity/references.txt`.

`gwModeller` is a toolkit for handling, modelling, and analysing gravitational
waveforms. It combines post-Newtonian analytic expressions, numerical relativity
data loaders (six catalogs), black-hole perturbation theory simulations,
waveform model interfaces, and signal-processing utilities into a single package
with consistent conventions ($q \geq 1$, $(l,m)$ tuple keys, geometric units).

Layer roles: `utils/` (leaf: conversions, decomposition, waveform ops) →
`pn/` (analytic PN coefficients, self-contained) · `nr/` (NR data loaders) ·
`bhpt/` (BHPT simulations + calibration) · `eccentricity/` (eccentricity estimation) ·
`memory/` (GW memory) · `denoise/` (artifact removal) →
`core/` (waveform processing + comparison) · `modelling/` (filtering, SVD, hybridization) ·
`waveform_models/` (external model interfaces).

---

## Dependency graph

```
pn/* ──────────────> numpy only (leaf layer, self-contained)

utils/* ───────────> numpy/scipy/gwtools (leaf layer)

core/process ──────> utils.{decomposition, rotation, waveform_ops}
core/comparison ───> utils.{decomposition, rotation, waveform_ops} + gwtools

modelling/hybridize > utils.peak_finder + gwtools
modelling/filter ──> numpy/scipy
modelling/svd ─────> numpy/scipy

nr/{sxs,rit,maya,core,iccub,bam} ──> utils.{mass_conversions, spin_conversions, peak_finder}
                                      + sxs [sxs_nr only] · mayawaves [maya_nr queries]

bhpt/calibration ──> utils.{mass_conversions, spin_conversions, error_metrics, peak_finder}
                     + gwtools
bhpt/alpha_beta_series > utils.peak_finder + numpy/scipy
bhpt/scaling_fits ─> numpy (self-contained)
bhpt/sim ──────────> utils.{mass_conversions, spin_conversions}

eccentricity/Moore2016_ecc_ano_evolution > pn.pn_utils + numpy/scipy
eccentricity/Moore2016_ecc_time_evolution > numpy (self-contained)
eccentricity/Moore2016_kepler_solution ─────> numpy (self-contained)
eccentricity/Moore2016_gauge_invariant_parametrization > numpy (self-contained)
eccentricity/Moore2016_phase_evolution ─────> numpy (self-contained)
eccentricity/Moore2016_waveform_smallecc ──> Moore2016_{ecc_ano_evolution, ecc_time_evolution, phase_evolution}
eccentricity/Tiec2011_periastron_advance_self_force > numpy (self-contained)
eccentricity/KG2006_conservative_kepler ────> numpy (self-contained)
eccentricity/KG2006_conservative_radial_motion > numpy (self-contained)
eccentricity/KG2006_conservative_angular_motion > KG2006_conservative_kepler
eccentricity/KG2006_conservative_dynamics ──> KG2006_conservative_{kepler, radial_motion, angular_motion} (umbrella)
eccentricity/KG2006_quadrupolar_polarizations > KG2006_conservative_dynamics
eccentricity/KG2006_periodic_variations ────> numpy (self-contained)
eccentricity/KG2006_reactive_evolution ────> KG2006_{conservative_kepler, conservative_radial_motion, conservative_angular_motion, quadrupolar_polarizations, periodic_variations} + scipy
eccentricity/Gamboa2024_keplerian_evolution > numpy/scipy (self-contained)
eccentricity/Gamboa2024_initial_conditions > Gamboa2024_keplerian_evolution
eccentricity/Gamboa2024_qk_transformations > Gamboa2024_{keplerian_evolution, initial_conditions}
eccentricity/Gamboa2024_eccentric_corr_factors > Gamboa2024_keplerian_evolution
eccentricity/Gamboa2024_h22_modes > Gamboa2024_{keplerian_evolution, initial_conditions}
eccentricity/Laxman2026_bhp_pn_conversion > Gamboa2024_keplerian_evolution
eccentricity/Laxman2026_analytic_evolution > Gamboa2024_keplerian_evolution
eccentricity/Laxman2026_orbital_elements > Gamboa2024_keplerian_evolution
eccentricity/Laxman2026_h22_amplitude > Gamboa2024_keplerian_evolution
eccentricity/Laxman2026_waveform > Laxman2026_{analytic_evolution, orbital_elements, h22_amplitude}
eccentricity/Sridhar2024_ode_evolution > Gamboa2024_keplerian_evolution
eccentricity/Sridhar2024_analytic_evolution > Gamboa2024_keplerian_evolution
eccentricity/Mora2002_ecc_ano_from_strain > utils.{decomposition, peak_finder, waveform_ops}
eccentricity/Islam2023_eccentric_modulations > utils.{decomposition, waveform_ops}

memory/* ──────────> utils.{mass_conversions, spin_conversions}

denoise/* ─────────> numpy/scipy (self-contained)

waveform_models/teob ──> utils.{mass_conversions, spin_conversions, peak_finder}
                         + EOBRun_module [optional]
waveform_models/seob ──> utils.{mass_conversions, spin_conversions, peak_finder}
                         + pyseobnr [optional]
waveform_models/wasabi > utils.{mass_conversions, spin_conversions}
                         + wolframclient/Wolfram Engine [optional]
```

External hard deps: **numpy**, **scipy**, **matplotlib**, **h5py**, **gwtools**.
Optional deps: **sxs** (SXS NR loader), **mayawaves** (Maya catalog queries), **EOBRun_module** (TEOBResumS), **pyseobnr** (SEOBNRv5), **wolframclient** + Wolfram Engine (WaSABI).

---

## Symbol index

### `pn/` — post-Newtonian analytic expressions (numpy only)

**pn_utils.py** — shared helpers
- `t_to_tau(t, nu, t0)` · `tau_to_t(tau, nu, t0)` — coordinate ↔ PN time
- `pn_hlm_modes(Hhat_modes, x, nu, psi)` — assemble full $h^{lm}$ from $\hat{H}^{lm}$ coefficients
- `v_from_x(x)` — PN parameter $x \to v = \sqrt{x}$

**nospin_l2m2_blanchet2023.py** — 4.5PN phasing + 4PN (2,2) amplitude ([Blanchet+ 2023, 2304.11185](https://arxiv.org/abs/2304.11185))
- `pn_x_of_tau(tau, nu, order=4.5)` — PN parameter $x(\tau)$
- `pn_psi_of_x(x, nu, psi0, order)` — GW half-phase $\psi(x)$
- `pn_Hl2m2_of_x(x, nu, order)` — complex $(2,2)$ mode coefficient $H_{22}(x)$
- `pn_E_of_x(x, nu, order)` · `pn_F_of_x(x, nu, order)` — binding energy / GW flux
- `pn_psi_of_tau` · `pn_Hl2m2_of_tau` · `pn_hl2m2_of_tau` — composites of $\tau$
- `pn_x_of_t` · `pn_psi_of_t` · `pn_Hl2m2_of_t` · `pn_hl2m2_of_t` — convenience wrappers of $t$

**nospin_lm_blanchet2008.py** — 3PN orbital dynamics + mode coefficients ([Blanchet+ 2008, 0802.1249](https://arxiv.org/abs/0802.1249))
- `pn_omega2_of_r(r, nu)` — orbital frequency from separation at 3PN
- `pn_gamma_of_x(x, nu)` — compactness parameter $\gamma(x)$
- `pn_r_of_x(x, nu)` — separation from frequency
- `pn_Hhat_modes(x, nu)` → dict — all $\hat{H}^{lm}$ at 3PN, $l=2$–$8$
- `pn_Hhat_leading_order(l, m, x, nu)` — generalized leading-order $\hat{H}^{lm}$ for arbitrary $(l,m)$, Eqs. (5.8)–(5.9)

**nospin_lm_henry2022.py** — 3.5PN nonspinning modes ([Henry 2022, 2210.15602](https://arxiv.org/abs/2210.15602))
- `pn_Hhat_modes_nospin(x, nu)` → dict — 45 modes, $l=2$–$9$, all $m$

**spin_lm_henry2022.py** — 3.5PN spinning modes ([Henry+ 2022, 2209.00374](https://arxiv.org/abs/2209.00374))
- `pn_Hhat_modes_spin(x, nu, chi1, chi2, kappa1, kappa2, lambda1, lambda2)` → dict — 44 modes with SO+SS

**nospin_lm_bhpt_fujita2010.py** — 5.5PN test-particle modes ([Fujita & Iyer 2010, 1005.2266](https://arxiv.org/abs/1005.2266))
- `pn_Hhat_modes_bhpt(x)` → dict — 84 modes, $l=2$–$13$, $\nu=0$ limit

**nospin_l2m1_henry2021.py** — 3.5PN (2,1) mode ([Henry+ 2021, 2105.10876](https://arxiv.org/abs/2105.10876))
- `pn_Hhat21_3p5pn(x, nu)` — standalone $(2,1)$ coefficient at 3.5PN

---

### `utils/` — conversions, waveform operations, error metrics (leaf layer)

**mass_conversions.py** — all `calculate_X_from_Y` pattern
- `calculate_{qhat_from_q, q_from_qhat, nu_from_q, q_from_nu, delta_from_q, q_from_delta}`
- `calculate_{delta_from_nu, nu_from_delta, nu_from_m1m2, delta_from_m1m2}`
- `calculate_{Mc_from_m1m2, Mc_from_Mq, Mc_from_Mnu, M_from_Mcq, M_from_Mcnu}`
- `calculate_{m1m2_from_Mq, m1m2_from_Mnu, m1m2_from_Mcnu}`

**spin_conversions.py**
- `calculate_{chi_eff, chi_hat, chi_s, chi_a, Shat, atot, Stilde, Dtilde}` — aligned-spin derived quantities
- `calculate_{chi1perp, chi2perp, chiperp, Sperp}` — in-plane spin quantities
- `calculate_{Delta_perp, chi_perp, Delta_parallel, chi_parallel}` — precessing-spin quantities

**tidal_conversions.py**
- `calculate_{Lambda_from_k2_C, k2_from_Lambda_C, lambda_dim_from_Lambda_M, ...}`
- `calculate_{Lambda_tilde, delta_Lambda_tilde, kappa2T}` — binary tidal parameters

**unit_conversions.py**
- `calculate_{t,f,h}_{SI_from_geo, geo_from_SI}(value, M_tot[, dist_mpc])`
- `calculate_fgw_isco_from_Mtot(M_tot)`
- Constants: `MSUN_SI`, `MTSUN_SI`, `MRSUN_SI`, `PC_SI`, `G_SI`, `C_SI`

**decomposition.py** — waveform mode decomposition
- `calculate_{hlm_from_h_real_h_imag, hlm_from_amplitude_phase}` — construct $h_{lm}$
- `calculate_{h_real_h_imag_from_hlm, amplitude_phase_from_hlm, amplitude_from_hlm, phase_from_hlm}`
- `calculate_{omega,f}_from_t_{hlm,phi}` · `calculate_omega_orb_from_t_hlm_m` · `calculate_x_from_t_h22`

**waveform_ops.py** — common waveform manipulations
- `align_peak_to_zero(t, h_dict)` · `align_phase(h_dict, t, t_ref)` · `interpolate_to_grid(t, h_dict, t_new)`
- `get_orbital_phase(t, h_dict)` · `generate_negative_m_modes(h_dict)`
- `sum_modes(h_dict)` · `sum_amplitudes(h_dict)`

**waveform_utils.py** — time/phase alignment helpers
- `create_common_time_grid(time_arrays)` · `do_time_alignment(t, h, t_common)`
- `do_phase_alignment(t, h)` · `do_pi_rotation(h_dict)` · `do_neg_pi_rotation(h_dict)`
- `get_orbital_phase_at_tref(t, h, t_ref)` · `get_orbital_phase_at_merger(t, h, t_merger)`

**waveform_catalog.py** — batch catalog processing
- `create_common_time_grid(time_arrays)` · `process_waveform(t, h_dict, t_common)` · `process_catalog(waveform_list, t_common)`

**waveform_splitter.py** — inspiral/ringdown extraction
- `get_inspiral(t, h_dict, t_merger)` · `get_ringdown(t, h_dict, t_merger)` · `get_window(t, h_dict, tmin, tmax)`

**rotation.py** — frame rotations
- `phase_rotation(h_dict, delta_orb_phase)` · `apply_pi_rotation(h_dict)` · `apply_neg_pi_rotation(h_dict)`
- `coorbital_to_inertial(h_coorb)` · `inertial_to_coorbital(h_inertial)`

**error_metrics.py**
- `mathcalE_error(h1, h2)` · `simple_mismatch(h1, h2)` · `cumulative_dephasing(h1, h2)`

**peak_finder.py**
- `get_peak(t, func, method)` · `get_peak_via_spline` · `get_peak_via_quadratic_fit` · `peak_time_of_ht`

**average_trend.py**
- `class PeakFinderCrude` · `class GenericPeakFinder` · `class PeakFinderScipy` · `class AverageTimeSeriesEstimator`

**misc.py**
- `find_closest_pair(x, x0)` · `find_min_max_of_four_closest(x, x0)` · `find_closest_pair_symmetric(x, x0)`

**rcparams.py** — `set_rcparams()` (matplotlib publication style)

---

### `nr/` — numerical relativity data loaders

All loaders return `(t, h_dict, metadata)` with standardized metadata keys.

**sxs_nr.py** — SXS catalog (requires `sxs` package)
- `query_sxs_catalog(sxs_id)` → metadata dict
- `load_sxs_simulation(sxs_id, lev, modes, remove_memory)` → (t, h_dict, metadata)

**rit_nr.py** — RIT catalog
- `query_rit_catalog(rit_id)` · `download_rit_metadata(rit_id)` · `download_rit_strain(rit_id)`
- `download_and_load_rit_simulation(rit_id, ...)` · `load_rit_simulation(datafile, ...)`

**maya_nr.py** — Georgia Tech Maya catalog
- `query_maya_catalog(maya_id)` · `download_maya_strain(maya_id)`
- `download_and_load_maya_simulation(maya_id, ...)` · `load_maya_simulation(datafile, ...)`

**core_nr.py** — CoRe catalog (HTTP-based LFS download)
- `query_core_catalog(core_id)` · `download_core_simulation(core_id)`
- `download_and_load_core_simulation(core_id, ...)` · `load_core_simulation(sim_path, ...)`

**iccub_nr.py** — ICCUB catalog
- `query_iccub_catalog(iccub_id)` · `download_iccub_simulation(iccub_id)`
- `download_and_load_iccub_simulation(iccub_id, ...)` · `load_iccub_simulation(datafile, ...)`

**bam_nr.py** — BAM catalog (Zenodo download)
- `query_bam_catalog(name)` · `download_bam_simulation(name)`
- `download_and_load_bam_simulation(name, ...)` · `load_bam_simulation(datafile, ...)`

---

### `bhpt/` — black-hole perturbation theory

**bhpt_sim.py** — ppBHPT simulation data loading
- `load_bhpt_simulation_raw(data_dir, q, chi, ...)` → (t, h_dict, metadata)
- `load_bhpt_simulation_h5(datafile, modes)` → (t, h_dict, metadata)

**bhpt_convert.py** — format conversion
- `convert_dat_to_npy(input_dir, filename, output_dir)` · `convert_txt_to_npy(...)`
- `save_bhpt_h5(t, h_dict, filepath, q, chi, ...)` — save to HDF5

**bhpt_scaling_fits.py** — NR calibration scaling parameters
- `alpha_1d(q, l)` · `beta_1d(q)` · `scaling_params_1d(q, modes)` — 1D fits (q only)
- `alpha_2d(q, chi1z, l)` · `beta_2d(q, chi1z)` · `scaling_params_2d(q, chi1z, modes)` — 2D fits (q, chi)

**bhpt_calibration.py** — optimize alpha-beta scaling to NR
- `apply_scaling(t, h_dict, alpha, beta)` — apply time/amplitude scaling
- `class AlphaBetaOptimizer` — optimize alpha, beta to minimize mismatch with NR

**bhpt_alpha_beta_series.py** — local (time-dependent) alpha-beta estimates ([Islam, Khanna 2023, 2307.03155](https://arxiv.org/abs/2307.03155), Sec. II A)
- `find_mode_peaks(t, h_dict, mode, method, t_max)` — spline-refined local maxima of Re(h_lm)
- `alpha_beta_at_peaks(t_bhpt, h_bhpt, t_nr, h_nr, mode, ...)` — α_peak, β_peak at every matched pre-merger peak [Sec. II A 3]
- `alpha_beta_windowed(..., peaks_per_window=10, stride)` — windowed L2 fits; default = the paper's 5-cycle α, β averages [Sec. II A 4]
- `local_alpha_beta(...)` — driver returning both series: {'peaks', 'windowed'}

---

### `eccentricity/` — eccentricity estimation and evolution

**Moore2016_ecc_ano_evolution.py** — 3PN secular evolution of e_t and mean anomaly l, O(e0^2) ([Moore+ 2016, 1605.00304](https://arxiv.org/abs/1605.00304))
- `pn_et_of_x(x, x0, e0, nu)` · `pn_l_of_x(x, x0, e0, nu, cl)` — frequency domain, Eqs. (4.17), (C2)
- `pn_et_of_tau(tau, tau0, e0, nu)` · `pn_l_of_tau(tau, tau0, e0, nu, cl)` — time domain, Eqs. (C1), (C3)
- `pn_et_of_t` · `pn_l_of_t` — wrappers of coordinate time t
- `eccentricity_evolution_from_e0_omega0(e_0, omega_0, omega, nu)` — Eq. (4.17) parametrized by $M\omega_\phi = x^{3/2}$
- `build_eccentricity_omega_interpolation(Momega_0, e_0, nu, ...)` — spline interpolant for $e_t(M\omega_\phi)$

**Moore2016_ecc_time_evolution.py** — TaylorT2 quantities, O(e0^2) ([Moore+ 2016, 1605.00304](https://arxiv.org/abs/1605.00304))
- `pn_time_to_coalescence_of_x(x, x0, e0, nu, order)` — time to coalescence $t_c - t$, Eq. (6.7); circular to 3.5PN, eccentric to 3PN
- `pn_coalescence_time_of_x0(x0, e0, nu, order)` — coalescence time from the reference point, $t_c - t_0$, Eq. (4.20)

**Moore2016_gauge_invariant_parametrization.py** — eccentricity from gauge invariants ([Moore+ 2016, 1605.00304](https://arxiv.org/abs/1605.00304), Appendix E)
- `pn_etsq_of_k_xi(xi, k, nu, order)` — e_t²(k, ξ=Mn) at 3PN, Eq. (E1); k = periastron advance (gauge invariant)
- `pn_etsq_of_k_xiphi(xiphi, k, nu, order)` — e_t²(k, ξ_φ=M⟨ω_φ⟩) at relative 2PN, Eq. (E3); near-circular sensitivity caveat in docstring

**Moore2016_kepler_solution.py** — analytic small-e_t solution of the 3PN Kepler equation ([Moore+ 2016, 1605.00304](https://arxiv.org/abs/1605.00304))
- `pn_u_of_l_smallecc(l, n, et, nu)` — eccentric anomaly $u(l)$ to O($e_t^3$) and 3PN, Eq. (A2); analytic counterpart of the numerical `pn_u_of_l` (same Kepler equation, KG 2006 Eq. (27))

**Moore2016_phase_evolution.py** — secular orbital-phase/frequency evolution, TaylorT2/T3 ([Moore+ 2016, 1605.00304](https://arxiv.org/abs/1605.00304))
- `pn_phi_orb_of_x_smallecc(x, x0, e0, nu, phi_c)` — secular orbital phase $\langle\phi\rangle(x)$, Eq. (6.6); circular to 3.5PN, eccentric O($e_0^2$) to 3PN
- `pn_x_of_tau_smallecc(tau, tau0, e0, nu)` — TaylorT3 frequency $x(\tau)$, Eq. (6.8) (see paper caution near ISCO)
- `pn_phi_orb_of_tau_smallecc(tau, tau0, e0, nu, phi_c)` — TaylorT3 phase, Eq. (6.9)

**Moore2016_waveform_smallecc.py** — small-e_t dynamics, polarizations, waveform driver ([Moore+ 2016, 1605.00304](https://arxiv.org/abs/1605.00304))
- `pn_k_circ_of_x(x, nu)` — 3PN periastron advance, $e_t \to 0$, Eq. (3.21); `pn_n_of_x_smallecc(x, nu)` — mean motion from x
- `pn_{r, rdot, W, phidot}_of_l_smallecc(l, n, et, nu)` — 2PN, O($e_t^2$) dynamics, Eq. (A3)
- `pn_hplus_hcross_of_l_smallecc(l, phi, x, et, nu, inclination, distance)` — Newtonian polarizations to O($e_t^3$), Eq. (A4)
- `pn_waveform_smallecc(t, x0, e0, nu, ...)` — time-domain $h_+, h_\times$ driver from (e0, x0) via the TaylorT2 route

**Sridhar2024_ode_evolution.py** — 3PN spinning eccentric evolution in the modified PN parameter y = √(x/(1−e²)), MH gauge ([Sridhar, Bhattacharyya, Paul, Mishra 2024, 2412.10909](https://arxiv.org/abs/2412.10909); fluxes from Henry & Khalil 2308.13606)
- `pn_ydot_of_y_e(y, e, nu, chi1, chi2, kappa1, kappa2)` · `pn_edot_of_y_e(...)` — dy/dt, de_t/dt, 3PN + SO + SS, closed O(e⁸) series
- `pn_dedy_of_y_e(...)` — time-eliminated de_t/dy
- `pn_y_of_x_e` · `pn_x_of_y_e` — parameter conversions
- `pn_sridhar_evolution(t, y0, e0, nu, ...)` — ODE driver for (y, e_t)

**Sridhar2024_analytic_evolution.py** — closed-form 3PN spinning eccentric evolution, parametrized by (y₀, e₀) ([Sridhar+ 2024, 2412.10909](https://arxiv.org/abs/2412.10909))
- `pn_e_of_y(y, y0, e0, nu, ...)` — analytic e_t(y) ∝ e₀(y₀/y)^{19/6}, O(e₀⁷)
- `pn_t_of_y(...)` — TaylorT2 t−t_c, O(e₀⁸); `pn_phi_orb_of_y(..., resum)` — TaylorT2 orbital phase (expanded / resummed), O(e₀⁸)
- `pn_l_of_y(...)` · `pn_K_of_y(...)` — analytic mean anomaly and periastron advance [App. B; spin blocks complete to 3PN, O(e₀²); nonspinning parts at printed leading order]
- `pn_l_full_of_y(...)` · `pn_K_full_of_y(...)` — composition wrappers adding the full nonspinning content (Moore2016 l(x), KG2006 k)

**Tiec2011_periastron_advance_self_force.py** — GSF periastron advance ([Le Tiec+ 2011, 1106.3278](https://arxiv.org/abs/1106.3278); reprinted as Eqs. (3.19)-(3.20) of Moore+ 2016, 1605.00304)
- `pn_k_gsf_of_x(x, nu)` — nu-improved self-force periastron advance $k = K - 1$, Eq. (3.19); exact Schwarzschild at $\nu \to 0$, valid for $x < 1/6$
- `pn_rho_gsf_of_x(x)` — GSF fitting function $\rho(x)$, Eq. (3.20)

**KG2006_conservative_kepler.py** — 3PN Kepler equation + parametrization support, modified harmonic gauge ([Koenigsdoerffer, Gopakumar 2006, gr-qc/0603056](https://arxiv.org/abs/gr-qc/0603056))
- `pn_minus2E_of_n(n, et, nu)` · `pn_minus2EL2_of_n(n, et, nu)` — orbital energy/momentum variables, Eq. (21)
- `pn_ephi_of_n(n, et, nu)` — angular eccentricity $e_\phi$ (MGS harmonic ratios composed with Eq. (21))
- `pn_v_minus_u_of_u(u, n, et, nu)` · `pn_v_of_u` — exact true-minus-eccentric anomaly, Eq. (A1)
- `pn_kepler_l_of_u(u, n, et, nu)` — 3PN Kepler equation, Eq. (27); `pn_u_of_l(l, n, et, nu)` — numerical inversion
- `pn_n_of_x(x, et, nu)` — mean motion from $x = (M\omega_\phi)^{2/3}$ via fixed-point solve of $x^{3/2} = (1+k)n$ with the full eccentric k

**KG2006_conservative_radial_motion.py** — 3PN radial motion ([KG 2006, gr-qc/0603056](https://arxiv.org/abs/gr-qc/0603056))
- `pn_r_of_u(u, n, et, nu)` — separation $r(u)$, Eq. (23)
- `pn_rdot_of_u(u, n, et, nu)` — radial velocity, Eq. (24)

**KG2006_conservative_angular_motion.py** — 3PN angular motion ([KG 2006, gr-qc/0603056](https://arxiv.org/abs/gr-qc/0603056))
- `pn_k_of_n(n, et, nu)` — periastron advance, Eq. (25)
- `pn_W_of_u(u, n, et, nu)` · `pn_phi_of_u(u, l, n, et, nu)` — orbital phase $\phi = \lambda + W$, Eq. (25)
- `pn_phidot_of_u(u, n, et, nu)` — angular velocity, Eq. (26)

**KG2006_conservative_dynamics.py** — umbrella: re-exports the three KG2006 constituent modules
- `pn_conservative_dynamics_of_l(l, n, et, nu)` — full Sec. III A dynamics on a mean-anomaly grid (t, l, u, v, r, rdot, phi, phidot, k)

**KG2006_quadrupolar_polarizations.py** — quadrupolar GW polarizations ([KG 2006, gr-qc/0603056](https://arxiv.org/abs/gr-qc/0603056))
- `pn_hplus_hcross_of_dynamics(r, rdot, phi, phidot, nu, inclination, distance)` — Eq. (3)
- `pn_hplus_hcross_of_l(l, n, et, nu, ...)` — Eq. (3) on the 3PN conservative dynamics (nonevolving orbit, any $e_t < 1$)

**KG2006_periodic_variations.py** — orbital-timescale oscillations at leading (2.5PN) reactive order ([KG 2006, gr-qc/0603056](https://arxiv.org/abs/gr-qc/0603056))
- `pn_ntilde_of_u` · `pn_ettilde_of_u` — Eqs. (36a,b); `pn_cltilde_of_u` · `pn_clambdatilde_of_u` — Eqs. (36c,d)
- `pn_ltilde_lambdatilde_of_u` — phase oscillations $\tilde{l}, \tilde{\lambda}$, Eqs. (39)-(40) composed at leading reactive order

**KG2006_reactive_evolution.py** — secular radiation-reaction evolution + full waveform driver ([KG 2006, gr-qc/0603056](https://arxiv.org/abs/gr-qc/0603056))
- `pn_dndt_of_n(n, et, nu)` · `pn_detdt_of_n(n, et, nu)` — secular dnbar/dt, debar_t/dt, Eq. (32); any $e_t < 1$, 1PN-relative reactive order (no tails)
- `pn_secular_evolution(t, n0, et0, nu, ...)` — ODE driver co-integrating (nbar, ebar_t, lbar, lambdabar) [Eqs. (32), (33), (38)]
- `pn_waveform_KG2006(t, x0, e0, nu, ...)` — full time-domain $h_+, h_\times$ from (e0, x0) for any $e_0 < 1$ [chains Eqs. (25), (32), (36), (27), (23)-(26), (3)]

**Gamboa2024_keplerian_evolution.py** — 3PN evolution of the Keplerian parameters (x, e, ζ), EOB coordinates, aligned spins ([Gamboa, Khalil, Buonanno 2024, 2412.12831](https://arxiv.org/abs/2412.12831); SEOBNRv5EHM)
- `pn_edot_of_x_e(x, e, nu, chi1, chi2, kappa1, kappa2, resum)` — de/dt, Eq. (D1); `resum=True` uses the eccentricity-resummed tails (SEOBNRv5EHM choice)
- `pn_xdot_of_x_e(...)` — dx/dt, Eq. (D2), same options
- `pn_zetadot_of_x_e_zeta(x, e, zeta, nu, ...)` — relativistic-anomaly evolution, Eq. (D3)
- `pn_x_of_omega_e_zeta(Momega, e, zeta, nu, ...)` — $x = \langle M\Omega\rangle^{2/3}$ from the instantaneous frequency, Eq. (D4)
- `pn_omega_of_x_e_zeta(x, e, zeta, nu, ...)` — instantaneous $M\Omega$ from x (numerical inverse of Eq. (D4), fixed-point)
- `pn_keplerian_evolution(t, x0, e0, zeta0, nu, ...)` — ODE driver co-integrating (x, e, ζ); eccentricity floored at 1e-4; expression kernels JIT-compiled when numba is available

**Gamboa2024_h22_modes.py** — 3PN eccentric (2,2) waveform mode ([Gamboa, Khalil, Buonanno 2024, 2412.12831](https://arxiv.org/abs/2412.12831), Sec. VII, App. E; aligned spins)
- `pn_H22_inst_of_r_pr_L(r, pr, L, nu, ...)` — instantaneous mode amplitude in EOB coordinates (generic planar orbits)
- `pn_H22_inst_of_x_e_zeta(x, e, zeta, nu, ..., alpha, beta)` — instantaneous in Keplerian parameters (not e-expanded; PA pieces carry the RR gauge)
- `pn_H22_tail_of_x_e_zeta(..., resum)` · `pn_H22_memosc_of_x_e_zeta(..., resum)` — tail and oscillatory-memory pieces, O(e⁶), eccentricity-resummed by default; DC memory = 0 for (2,2)
- `pn_h22_of_x_e_zeta(x, e, zeta, phi, nu, ...)` — assembled h₂₂ = (8ν/R)√(π/5) e^(−2iφ) x [H^inst + H^tail + H^mem,osc]

**Gamboa2024_eccentric_corr_factors.py** — 3PN eccentricity correction factors of SEOBNRv5EHM ([Gamboa, Khalil, Buonanno 2024, 2412.12831](https://arxiv.org/abs/2412.12831), Secs. VI C, VII E; nonspinning, O(e⁶))
- `pn_Fphi_ecc_of_x_e_zeta(x, e, zeta, nu)` · `pn_Fr_ecc_of_x_e_zeta(...)` — RR-force corrections: F_φ = F_φ^modes·F_φ^ecc, F_r = (p_r/p_φ)F_φ^modes·F_r^ecc; → 1 as e → 0
- `pn_h22_ecc_of_x_e_zeta(x, e, zeta, nu)` — complex (2,2)-mode correction h₂₂^F = h₂₂^F,qc(x)·h₂₂^ecc [1PN truncation = Eq. (99)]; other (l,m) available in the Supplemental Material

**Gamboa2024_qk_transformations.py** — 3PN maps between the EOB Keplerian (x, e, ζ) and quasi-Keplerian (e_t, l) parametrizations ([Gamboa, Khalil, Buonanno 2024, 2412.12831](https://arxiv.org/abs/2412.12831), Eqs. (A2a)–(A2b))
- `pn_et_of_x_e(x, e, nu, ...)` — QK time eccentricity e_t (MH gauge) from Keplerian e, Eq. (A2a); closed form in e (bridge to Moore2016/KG2006 variables)
- `pn_l_of_x_e_zeta(x, e, zeta, nu, ..., alpha, beta)` — QK mean anomaly l, Eq. (A2b); Newtonian to O(e⁸), PN blocks to O(e⁷); includes the 2.5PN RR-gauge term omitted in the printed (A2b)
- `pn_e_of_x_et` · `pn_zeta_of_x_e_l` — numerical inverses (fixed point)

**Gamboa2024_initial_conditions.py** — 3PN EOB–Keplerian transformations and eccentric initial-condition relations ([Gamboa, Khalil, Buonanno 2024, 2412.12831](https://arxiv.org/abs/2412.12831), Secs. III C, VIII, App. B; SEOBNRv5EHM)
- `pn_r_of_x_e_zeta` · `pn_pr_of_x_e_zeta` · `pn_prstar_of_x_e_zeta` · `pn_L_of_x_e_zeta` · `pn_H_of_x_e_zeta` — EOB phase-space variables from (x, e, ζ), incl. 2.5PN postadiabatic pieces (RR-gauge α, β; SEOBNRv5EHM defaults −16/3, −13/2)
- `pn_phidot_of_x_e_zeta` — instantaneous MΩ(x, e, ζ) (closed-form counterpart of `pn_omega_of_x_e_zeta`)
- `pn_rdot_of_x_e_zeta` · `pn_rdot_diss_of_L_e_zeta` · `pn_prstardot_of_x_e_zeta(include_rr)` — rates used in the SEOBNRv5EHM IC prescription
- `pn_x_of_L_e(L, e, nu, ...)` — x from angular momentum and eccentricity
- `pn_initial_conditions(x, e, zeta, nu, ...)` — driver returning {r, p_r, p_r*, p_φ, H, MΩ, ṙ, ...}

**Laxman2026_bhp_pn_conversion.py** — BHP ↔ PN parametrization dictionary in the test-particle limit ([Laxman, Fujita, Mishra 2026, 2602.21018](https://arxiv.org/abs/2602.21018), Sec. II B; nonspinning, η → 0, O(v¹⁰, e¹⁰))
- `pn_vb_of_v_eb(v, eb)` — v_b = 1/√p from the PN velocity and Darwin eccentricity [eq:vbvrelation]; v → 0 limit = binomial of v/√(1−e_b²)
- `pn_ebsq_of_v_et(v, et)` · `pn_eb_of_v_et` — Darwin e_b from the PN pair [eq:eberelation, via Munna–Evans e_t(v_b, e_b)]
- `pn_vb_eb_of_v_et(v, et)` — full map (v, e_t) → (v_b, e_b); `pn_v_of_vb_eb` · `pn_et_of_v_eb` — numerical inverses
- validated against exact Schwarzschild geodesic frequencies (quadrature): v(v_b, e_b) vs (MΩ_φ)^{1/3} to 2e-13; composite with the supplemental MeanMotion vs Ω_r to 1e-12

**Laxman2026_analytic_evolution.py** — closed-form hybrid PN+BHPT evolution ([Laxman+ 2026, 2602.21018](https://arxiv.org/abs/2602.21018); nonspinning; η-complete 3PN + test-mass to 5PN; all functions take `order` (≤12 for circular phasing) and `ecc_order`)
- `pn_et_of_v(v, v0, e0, nu, ...)` — analytic e_t(v), O(e₀⁹) [Eccentricity[n,k], eq:str_et2e0]
- `pn_t_of_v(...)` — TaylorT2 t−t_c, O(e₀¹⁰), circular to 12PN [TaylorT2Time[n,k]]
- `pn_phi_orb_of_v(...)` — TaylorT2 ⟨φ⟩−φ_c [TaylorT2Phase[n,k]]
- `pn_v_of_t(t, ...)` — monotone-grid inversion (the pipeline's only numerical step)

**Laxman2026_orbital_elements.py** — orbital elements + amplitude phase angles ([Laxman+ 2026](https://arxiv.org/abs/2602.21018))
- `pn_n_of_v_et` · `pn_k_of_v_et` — mean motion and periastron advance [MeanMotion/PeriastronPrecession[n,k]]; validated vs exact Schwarzschild geodesics
- `pn_l_of_phi_orb` — l = ⟨φ⟩/(1+k) [eq:BHPphaseangles-l]; `pn_true_anomaly_of_l` — ν(l) [TrueAnomaly[n,k]]
- `pn_W_of_l` [eq:W(l)_function, O(e_t)] · `pn_xi_of_l` [eq:elltoxi_5PNe1] · `pn_psi_of_phi` [eq:phitopsi_5PNe1] · `pn_lnv0p_of_v0` [eq:logv0p_logv0]

**Laxman2026_h22_amplitude.py** — hybrid (2,2) amplitude Ĥ₂₂(v, e_t, ξ), 5PN × O(e_t¹⁰), every [n,k] term accessible
- `pn_H22_term(n, k, v, et, xi, nu)` · `pn_H22_nk_available()` — individual coefficient blocks (110 terms)
- `pn_Hhat22_of_v_et_xi(v, et, xi, nu, order, ecc_order)` — summed amplitude; circular limit = Blanchet 3PN exactly and Fujita–Iyer test-mass moduli to v¹¹

**Laxman2026_waveform.py** — driver
- `pn_waveform_laxman2026(t, v0, e0, nu, inclination, distance, ...)` — full pipeline v(t) → e_t, ⟨φ⟩ → l → (ξ, ψ) → Ĥ₂₂ → h₊, h₊; closed-form except the t→v inversion

**Mora2002_ecc_ano_from_strain.py** — frequency-based eccentricity estimation ([Mora, Will 2002, gr-qc/0208089](https://arxiv.org/abs/gr-qc/0208089))
- `class EccentricityEstimator` — estimate eccentricity, zeta = M/p, and mean anomaly from waveform frequency oscillations [Eq. (4)]
- `calculate_eccentricity_from_omegap_omegaa(omega_p, omega_a)` — Mora-Will eccentricity, Eq. (4)
- `calculate_zeta_from_omegap_omegaa(omega_p, omega_a)` — inverse semilatus rectum $\zeta = M/p$, Eq. (4) [property Eq. (5)]

**Islam2023_eccentric_modulations.py** — eccentric modulations as eccentric/circular waveform differences and ratios ([Islam 2024, 2403.15506](https://arxiv.org/abs/2403.15506))
- `class EccentricModulations` — extract and fit eccentric modulation patterns

---

### `memory/` — gravitational wave memory

**memory_pn.py** — PN-based memory
- `compute_h20_memory_pn(q, omega, chi1z, chi2z)` — PN $(2,0)$ memory mode
- `compute_hl0_memory_favata(q, omega, ell, alpha)` — Favata multipolar memory formula

**memory_mwm.py** — minimal waveform model memory
- `time_domain_mwm_memory(q, time, inc, phase, rm)` — MWM memory waveform

**memory_kludge.py** — direct time-domain integration
- `quadrupolar_memory(t, h22)` — from $(2,2)$ mode only
- `multipolar_memory(t, h22, h21, h32, h44)` — from multiple modes

---

### `denoise/` — wiggle detection and removal for ppBHPT waveforms

**denoise_wiggles.py**
- `class FindWiggles` — detect wiggle artifacts in BHPT waveforms

**denoise_smoothing.py**
- `class SmoothWaveform` — spline-based smoothing with Planck-taper blending
- `class SmoothWaveformSavgol` — Savitzky–Golay smoothing variant

**denoise_wrappers.py** — convenience wrappers
- `find_wiggles(time, hwf)` · `obtain_denoised_wf(time, hwf, ...)` · `obtain_denoised_wf_savgol(...)`

---

### `modelling/` — signal processing and hybridization

**filter.py**
- `class FilterData` — bandpass/lowpass/highpass Butterworth filtering
- `apply_savgol_filter(data, window_length, polyorder)` — Savitzky–Golay smoothing
- `perform_STFT(time, h, f_res, ...)` — short-time Fourier transform

**svd.py**
- `class SVDDecomposition` — SVD decomposition of waveform catalogs
- `class SVDFit` — fit waveform parameters using SVD basis

**hybridize.py**
- `get_frequency(t, h)` — instantaneous GW frequency
- `class WaveformHybridizer` — NR-model waveform hybridization
- `class OptimizedWaveformHybridizer` — optimized hybridization with automatic window selection

---

### `core/` — waveform processing and comparison

**process.py**
- `class ProcessWFData` — unified waveform data processing pipeline (align, interpolate, decompose, coorbital transform, plot)

**waveform_comparison.py**
- `align_hdict_to_hrefdict(t1, h1, t2, h2, ...)` — align multimode waveforms via mismatch minimization
- `align_h_to_href(t1, h1, t2, h2)` — align single waveforms
- `plot_aligned_hdicts(res, labels, ...)` · `plot_aligned_harrays(res, labels, ...)` — comparison plots

---

### `waveform_models/` — external waveform model interfaces

**teob.py** — TEOBResumS (optional, requires `EOBRun_module`)
- `generate_teob_waveform(q, chi1z, chi2z, e_ref, ano_ref, omega_start, modes, ...)` → (t, h_dict, metadata)

**seob.py** — SEOBNRv5 family (requires `pyseobnr`)
- `generate_seob_waveform(q, chi1, chi2, omega_start, modes, approximant, ...)` → (t, h_dict, metadata)
  - Approximants: `SEOBNRv5HM`, `SEOBNRv5PHM`, `SEOBNRv5EHM`

**wasabi.py** — WaSABI waveform model (requires `wolframclient` + Wolfram Engine)
- `class WaSABIWaveform` — generate WaSABI waveforms with mode selection

---

## End-to-end data flow

```
                      ┌─────────────────────────────────────────────────┐
                      │               Waveform Sources                  │
                      ├───────────┬───────────┬─────────────┬───────────┤
                      │  nr/      │  bhpt/    │ waveform_   │  pn/      │
                      │  6 NR     │  ppBHPT   │ models/     │  analytic │
                      │  catalogs │  sims     │ TEOB/SEOB/  │  Hhat^lm  │
                      │           │           │ WaSABI      │           │
                      └─────┬─────┴─────┬─────┴──────┬──────┴─────┬─────┘
                            │           │            │            │
                            ▼           ▼            ▼            ▼
                      (t, h_dict, metadata)    pn_hlm_modes(Hhat, x, nu, psi)
                            │                        │
                            ├────────────────────────┘
                            ▼
                   ┌────────────────────┐
                   │    utils/          │
                   │  decomposition     │    ┌──────────────┐
                   │  waveform_ops      │◄───│ eccentricity │
                   │  conversions       │    │ estimation   │
                   │  error_metrics     │    └──────────────┘
                   └────────┬───────────┘
                            │
              ┌─────────────┼──────────────┐
              ▼             ▼              ▼
        ┌──────────┐  ┌──────────┐  ┌────────────┐
        │  core/   │  │modelling/│  │  memory/   │
        │ process  │  │ SVD, FFT │  │  PN/MWM/   │
        │ compare  │  │ hybridize│  │  kludge    │
        └──────────┘  └──────────┘  └────────────┘
```
