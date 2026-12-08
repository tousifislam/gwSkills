# Layer 07: Detection and inference

Seventeen knowledge files, 92 checks, all passing. Anchored on Ezquiaga & van de Meent
(2026), NBI lecture notes, Chapter 7, with Veitch et al. (2015), arXiv:1409.7215,
Ashton et al. (2019), arXiv:1811.02042, and Roulet et al. (2022), arXiv:2207.03508,
for the practice of inference, and Sathyaprakash & Schutz (2009),
arXiv:0903.0338, for detection statistics, and five pipeline papers
(arXiv:1902.10341, 2010.05082, 2407.07820, 2310.15233, 2405.17400) for how searches
are actually built.

Machine-learning alternatives are treated in `skills/knowledge/12_machine_learning`,
which is anchored on a separate review and derives why a learned detection statistic
cannot beat the matched filter where the matched filter is optimal.

`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md` covers practice:
inner products, match, PyCBC, power-spectral-density traps. The other files cover the
statistical foundations it assumes: where the inner product comes from, why the
matched filter is optimal, and what an uncertainty on a measured parameter means.

## Files

| File | Source | Exists to prevent |
|---|---|---|
| `matched_filtering_optimality.md` | EvdM 7.2.1, (7.2.1)-(7.2.13) | Calling matched filtering optimal without qualification |
| `bayesian_parameter_estimation_and_the_fisher_matrix.md` | EvdM 7.2.2, (7.2.30)-(7.2.53) | Quoting `1/sqrt(Gamma_ii)` as the measurement error |
| `hierarchical_population_inference.md` | EvdM 7.2.3, (7.2.68)-(7.2.71) | Omitting the selection denominator |
| `posterior_sampling_and_calibration.md` | Veitch V, VI; Ashton | Reading a passing P-P plot as validating the waveform |
| `degeneracy_removing_coordinates_and_folding.md` | Roulet III-V, (4), (32) | Treating multimodality as sampler noise |
| `detection_thresholds_and_coincidence.md` | SS 4.8, (71), (72) | Quoting `rho > 8` as a fixed threshold |
| `stochastic_background_detection.md` | SS 4.7.3, 8.1, (133), (134) | Expecting `T^(1/2)` improvement without a template |
| `higher_mode_searches.md` | WB I, II; WP III, IV | Adding mode SNRs in quadrature |
| `search_pipeline_architecture.md` | IAS; GST; ARES | Treating one pipeline's event list as the event list |
| `mismatch_in_practice.md` | numerical experiment, PyCBC and LALSuite 7.26 | Quoting a mismatch below `1e-3` at default settings, or scoring real parts without aligning the phase |
| `hellings_downs_correlation.md` | NANOGrav `pulsar_timing_school`; SKAO | Reporting a common red process as a background detection |
| `pulsar_timing_residuals_and_noise.md` | NANOGrav `pulsar_timing_school`; SKAO | Quoting a PTA sensitivity without timing-model marginalization |
| `inverse_problems_and_non_uniqueness.md` | derived; `qnm` 0.4.4 | Reading an improved residual as a detection |
| `continuous_waves_and_the_spindown_limit.md` | Riles, arXiv:2206.06447 | Quoting a limit that does not beat the spindown limit as a constraint |
| `coherent_and_semicoherent_searches.md` | Riles, arXiv:2206.06447 | Comparing an all-sky upper limit against a targeted one |
| `pe_priors_lvk_and_ias.md` | GWTC-4.0 methods; IAS O3a; Roulet (B2), (B3); bilby, bilby_pipe, cogwheel code | Comparing LVK and IAS posteriors, or reading `chi_eff ~ 0` or a `chi_p` median, without the prior |
| `eccentric_pe_priors_and_anomalies.md` | Planas (2.4)-(2.7); Gupte; Romero-Shaw 2022; Ramos-Buades 2023; pyseobnr, TEOBResumS code | Quoting an eccentricity or its Bayes factor without definition, reference frequency and prior |

## One object appears three times

For stationary Gaussian noise the probability of a noise realization is
`p[n] ~ exp(-(n|n)/2)`, so the noise-weighted inner product is the log-likelihood.
Every downstream quantity is the same object:

| Appearance | Expression |
|---|---|
| optimal signal-to-noise | `rho^2 = (h|h)` |
| posterior | `~ p(theta) exp[(d|h) - (h|h)/2]` |
| Fisher matrix | `Gamma_ij = (d_i h | d_j h)` |

A change of noise model changes all three together. Detection and parameter
estimation are the same calculation read two ways.

## Optimality, Fisher errors and selection

Matched filtering is optimal by Cauchy-Schwarz, and the optimal filter is
`stilde/S_n`, confirmed as the maximum over random filters. It is independent of
amplitude, which is why distance is marginalized analytically rather than searched.

Errors fall as `1/rho`, and correlations always inflate them. For any Fisher matrix,
`(Gamma^-1)_ii >= 1/Gamma_ii`, symbolically and numerically, with equality only for
an uncorrelated parameter. `1/sqrt(Gamma_ii)` is the error you would have if
everything else were known exactly, and quoting it as a measurement understates the
uncertainty, sometimes by more than an order of magnitude.

The selection denominator controls the population problem. Simulating a power-law
mass function with a mass-dependent detection probability, fitting without the
denominator recovers a significantly flatter slope; including it recovers the truth.
Using per-event point estimates instead of posteriors inflates the inferred width.
The two biases act on different quantities: selection moves the location, ignored
measurement error broadens the width.

Checked in `scripts/check_inference.py`: `check_optimal_filter_is_the_signal_over_the_noise`,
`check_filter_is_independent_of_amplitude`, `check_fisher_toy_model_gives_one_over_snr`,
`check_marginalized_error_never_beats_the_conditional_one`,
`check_ignoring_selection_biases_the_population`,
`check_point_estimates_inflate_the_inferred_width`,
`check_the_two_biases_act_on_different_quantities`.

## Checks

```
python scripts/check_inference.py
python scripts/check_continuous_waves.py
python scripts/check_eccentric_priors.py
python scripts/check_higher_modes.py
python scripts/check_mismatch_practice.py
python scripts/check_non_uniqueness.py
python scripts/check_pipelines.py
python scripts/check_priors.py
python scripts/check_pulsar_timing.py
python scripts/check_sampling.py
python scripts/check_thresholds.py
```
