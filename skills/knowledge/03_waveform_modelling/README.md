# Layer 03: Waveform modelling

Thirty-six knowledge files, 149 checks, all passing. Anchored on the LISA Consortium
Waveform Working Group white paper, arXiv:2311.01300v3, with the modern
effective-one-body, phenomenological, surrogate and Backwards One Body literatures
carrying the rest.

Four modelling approaches are covered: nine files on the effective-one-body side,
seven on the phenomenological side, eleven on surrogates, three on Backwards One Body,
and `modelling_approach_domains.md` above them. They fail differently, which is the
practical reason to run more than one:

| | inside the calibration set | outside it |
|---|---|---|
| surrogate | best available, at the simulation error floor | undefined, and the failure is not graceful |
| EOB | very good | degrades towards an exact limit |
| Phenom | very good | an ansatz with no physical content |
| BOB | comparable, with nothing fitted | no calibration region to leave |

The files connect a waveform model to an analysis: how accurate a model has to be,
what an inaccurate one costs, which formalism applies where, and why LISA cannot be
treated as a scaled-up ground-based problem.

## Files

| File | Source | Exists to prevent |
|---|---|---|
| `waveform_accuracy_requirements.md` | LWG 3.2 | Quoting one accuracy number for all LISA sources |
| `fitting_factor_and_detection_rate.md` | LWG 3.2.1, Eq. (6) | Reading a high fitting factor as evidence of an accurate model |
| `modelling_approach_domains.md` | LWG 4, Fig. 2 | Treating PN and PM as the same expansion |
| `lisa_analysis_regime.md` | LWG 3.1, Eq. (5) | Scaling ground-based analysis practice to LISA |
| `effective_one_body_foundations.md` | BD IV, V, (4.22)-(5.6) | Assuming EOB adds physics rather than resumming it |
| `eob_waveform_models.md` | RB, RIE | Trusting `GetApproximantFromString` without round-tripping |
| `post_minkowskian_eob_waveforms.md` | BMPP | Assuming scattering data cannot calibrate a bound-orbit model |
| `seobnrv5_construction.md` | PBEK, KBE | Quoting the `(2,2)` accuracy for a higher-mode analysis |
| `self_force_information_in_eob.md` | vdM, LBvdM, AGNB | Treating mass ratio as a partition between formalisms |
| `resummation_and_the_logarithm_trap.md` | NCG (6), (7) | Padeing a series with its logarithms frozen |
| `equatorial_asymmetry_and_the_recoil.md` | EBEFP, A25 | Quoting a recoil from a model that imposes the mode-symmetry relation |
| `eccentric_eob_and_generic_orbits.md` | AGB, FvdMB | Carrying a quasi-circular accuracy figure into an eccentric analysis |
| `eob_beyond_general_relativity.md` | JPB | Modifying the QNM spectrum while keeping the GR remnant fit |
| `reduced_basis_and_the_greedy_algorithm.md` | TV | Assuming a basis that fits also interpolates |
| `empirical_interpolation_and_reduced_order_quadrature.md` | TV, TV21 | Assuming the EIM nodes are well conditioned because they are invertible |
| `hp_greedy_and_local_reduced_bases.md` | C22, C23 | Reading a leaf's greedy residual as the model error at depth |
| `the_parametric_fit_is_the_remaining_free_choice.md` | B21, TV21b | Quoting a fit residual as the waveform error |
| `phenomenological_construction.md` | PHF, GCH, LKF | Treating a Phenom accuracy figure as a property of the model |
| `stationary_phase_and_the_time_domain_families.md` | EBH | Assuming the two Phenom families share a mode set |
| `frequency_domain_sign_conventions.md` | measured against LALSimulation TaylorF2 | Dropping an `exp(+2 pi i f t)` phase into a LAL-convention pipeline |
| `multibanding_and_the_phase_curvature.md` | GHMB | Setting the interpolation budget from the model's accuracy |
| `ringdown_mode_mixing.md` | GCH, RHB | Fitting the spherical (3,2) ringdown with one frequency |
| `twisting_up_and_its_limits.md` | PGC, HCT, THL | Reading a large inertial (2,1) as intrinsic |
| `tidal_phase_and_the_love_number.md` | ADB, CRJ, ARC | Dismissing the tidal term because it is 5PN |
| `eccentric_phenom_models.md` | PRG, PRB | Quoting an eccentricity without its reference frequency |
| `surrogates_and_the_numerical_relativity_error_floor.md` | BFG, VFS | Validating a surrogate with a default `match` call |
| `the_dimensionality_wall_in_surrogate_training.md` | VFS, BFS | Assuming a bigger catalogue fixes the coverage |
| `hybridisation_and_the_length_of_a_simulation.md` | VFS, YMV | Reading a hybrid surrogate's mismatch as an NR comparison |
| `perturbation_theory_calibrated_to_numerical_relativity.md` | IFH, RFK | Mixing `m1` and `M` durations |
| `remnant_surrogates.md` | VGS, DMS | Using a remnant prediction without its uncertainty |
| `eccentric_surrogates_and_the_radial_phase.md` | NRF, IVL | Comparing eccentricities without their reference times |
| `eccentric_inspiral_matched_to_a_circular_merger.md` | H18, P25 | Using it where the binary has not circularised |
| `surrogates_for_exotic_compact_objects.md` | L24 | Reading a good exotic fit as evidence against a black hole |
| `backwards_one_body.md` | McW (4), (6), (7) | Using `sech^(1/2)` with BOB's `gamma` |
| `bob_validation_and_the_superkick_disagreement.md` | KBM, MZS, MME | Quoting a BOB result without its flavour |
| `the_direct_wave_and_what_bob_explains.md` | KBM 2026 | Treating the post-merger signal as a mode sum plus noise |

## The criteria, in one place

```
single source        1 - M  <~  1 / SNR^2
population of N_s    1 - M  <~  1 / ( N_s SNR^2 )
detection rate       scales as F^3
```

For MBHBs, `O(10)` sources at `O(1000)` SNR gives a mismatch target of `1e-7`. But
`LWG` says that these thresholds "are likely to be much too conservative for many
applications", and that requirements must be established per science goal. At the
other end, 2PN waveforms already suffice for 90 percent of LISA-relevant
stellar-origin black hole binaries. The spread is four orders of magnitude, and a
single number for "LISA waveform accuracy" does not exist.

Checked in `scripts/check_accuracy_requirements.py`:
`check_mbhb_threshold_reproduces_the_paper`, `check_thresholds_span_four_orders_of_magnitude`.

`LWG` sets no final requirements, and nothing here should be read as a LISA
requirement.

## Boundary

Quasi-normal mode spectra are in layer 04 (LWG 4.4). No LISA response or time-delay
interferometry, which `LWG` does not cover; no knowledge file covers detector
response for a space-based instrument.
`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md` is the
long-wavelength ground-based case and does not apply to LISA.
