# Registry of negative and null results

Every entry names its kind, its strength, the file that holds it, and **what it does not
imply**. Validated by `scripts/check_negative_results.py`: homes must exist, the
vocabulary is fixed, and no entry may omit `does_not_imply`.

`strength` is `exact` for a theorem under stated hypotheses, `conditional` for a statement
that holds within a stated regime or construction, and `observational` for a bound that
depends on a data set and a search.

---

## 1. Exact theoretical nulls and symmetry-forced zeros

### Vanishing static tidal Love numbers of black holes
- **type:** exact_null
- **strength:** exact
- **home:** `knowledge/04_black_holes/vanishing_tidal_love_numbers.md`
- **claim:** The static, conservative tidal Love numbers of an asymptotically flat black hole in four-dimensional vacuum general relativity vanish identically.
- **does_not_imply:** no dynamical response; no horizon absorption or dissipation; no logarithmic running; nothing about higher dimensions, matter, or modified gravity. `ideas/fundamental_physics/exotic_compact_objects.md` uses the exactness, and `ideas/fundamental_physics/horizon_tests.md` records that the corresponding bound on a surface location is only logarithmic.

### Zero recoil for a symmetric binary
- **type:** symmetry_zero
- **strength:** exact
- **home:** `knowledge/03_waveform_modelling/equatorial_asymmetry_and_the_recoil.md`
- **claim:** An equal-mass non-spinning binary radiates no net linear momentum, and a waveform whose negative-`m` modes are filled in by the equatorial symmetry relation gives exactly zero out-of-plane recoil: `P_z/E = 7.6e-17`.
- **does_not_imply:** that recoil is small in general. Breaking mass, spin or orientation symmetry permits it, and the superkick configuration reaches thousands of km/s. `ideas/astrophysics/hierarchical_black_hole_growth.md` derives that a globular cluster retains a remnant only above mass ratio `0.84`.

### Vanishing odd-m modes in exchange-symmetric systems
- **type:** symmetry_zero
- **strength:** exact
- **home:** `knowledge/02_binary_dynamics/spherical_harmonic_modes.md`
- **claim:** For an equal-mass non-precessing binary the odd-`m` waveform multipoles vanish.
- **does_not_imply:** that odd-`m` modes are ever negligible away from that symmetry. `ideas/fundamental_physics/black_hole_spectroscopy_programme.md` turns on precisely this: the `(3,3)` amplitude scales with the mass asymmetry, so the best-separated ringdown mode is absent exactly where it is most needed. The `phenomxpy` code map records the same zero appearing as a runtime behaviour, where odd modes are silently dropped at equal mass.

### No mass-dipole gravitational radiation in general relativity
- **type:** exact_null
- **strength:** exact
- **home:** `knowledge/01_fundamentals/multipole_moments_and_radiation.md`
- **claim:** Conservation of momentum removes the mass dipole, so the leading radiative multipole is the quadrupole and there is no `-1` PN dipole flux term.
- **does_not_imply:** that no dipole radiation exists in nature. Additional fields or charges produce it, which is exactly why it is a clean beyond-general-relativity target. `ideas/waveform_modelling/environmental_effects_in_waveforms.md` derives that an environmental term at the same post-Newtonian order is **exactly degenerate** with it inside one band.

---

## 2. No-go, non-completeness and definitional failures

### Quasinormal modes are not a complete basis
- **type:** non_completeness
- **strength:** exact
- **home:** `knowledge/04_black_holes/quasinormal_mode_definition.md`
- **claim:** A mode decaying in time diverges in space, so quasinormal modes are not normalisable and a quasinormal expansion is not in general a complete representation of black hole perturbations.
- **does_not_imply:** that overtone fits are meaningless. It does imply that **an improved fit is not evidence that the added overtone was excited**, which is the trap. `knowledge/03_waveform_modelling/the_direct_wave_and_what_bob_explains.md` identifies part of the leftover as a direct wave that is not a mode at all.

### Vacuum black holes have no reflecting surface
- **type:** no_go
- **strength:** exact
- **home:** `knowledge/04_black_holes/spectral_instability_and_echoes.md`
- **claim:** A classical Kerr black hole has a horizon rather than a material surface, so general relativity predicts no echoes from surface reflection.
- **does_not_imply:** that any late-time structure is new physics. The Kerr spectrum is **unstable** to distant perturbations, and ordinary scattering produces late-time tails, so a feature after the ringdown has mundane explanations before it has exotic ones.

### No unique relativistic eccentricity
- **type:** no_go
- **strength:** exact
- **home:** `knowledge/02_binary_dynamics/quasi_keplerian_eccentricities.md`
- **claim:** There is no single gauge- and convention-independent scalar eccentricity extending the Newtonian definition into the relativistic regime.
- **does_not_imply:** that eccentricity is unmeasurable. It implies that **a value is meaningless without its definition attached**, and that two numbers from different frameworks are not comparable. `ideas/waveform_modelling/eccentric_precessing_binaries.md` records that the standard definitions were built for non-precessing binaries and have no agreed extension under precession.

---

## 3. Approximation and model failure regimes

### Post-Newtonian expansion in the strong field
- **type:** approximation_breakdown
- **strength:** conditional
- **home:** `knowledge/03_waveform_modelling/modelling_approach_domains.md`
- **claim:** A truncated post-Newtonian series is not uniformly reliable through the late strong-field merger.
- **does_not_imply:** that post-Newtonian information is unusable there. It is the input effective-one-body resummation and numerical-relativity calibration are built from.

### Adiabatic evolution near the plunge
- **type:** approximation_breakdown
- **strength:** conditional
- **home:** `ideas/waveform_modelling/beyond_adiabatic_emri_dynamics.md`
- **claim:** The two-timescale expansion assumes the inspiral is slow compared with an orbit, and that separation degrades near the innermost stable orbit.
- **does_not_imply:** that the expansion fails everywhere. It fails in the regime carrying the most signal-to-noise ratio, which is worse than failing generally.

### First-order self-force is not enough
- **type:** approximation_breakdown
- **strength:** conditional
- **home:** `ideas/waveform_modelling/second_order_self_force_waveforms.md`
- **claim:** Adiabatic order omits a term of order one radian regardless of mass ratio, so first-order self-force alone cannot phase a long extreme-mass-ratio inspiral.
- **does_not_imply:** that ever higher orders are needed. **Post-adiabatic order clears the requirement by `141`**, so third order is unnecessary by two orders of magnitude. The theory has a floor and a ceiling one order apart.

### The stationary phase approximation at non-monotonic frequency
- **type:** approximation_breakdown
- **strength:** conditional
- **home:** `knowledge/03_waveform_modelling/stationary_phase_and_the_time_domain_families.md`
- **claim:** The simplest stationary phase approximation fails near turning points, abrupt termination, and strong precession modulation.
- **does_not_imply:** that frequency-domain models are unreliable. Uniform asymptotics or a direct transform restores accuracy.

### Twisting up is not exact
- **type:** approximation_breakdown
- **strength:** conditional
- **home:** `knowledge/03_waveform_modelling/twisting_up_and_its_limits.md`
- **claim:** Rotating an aligned-spin waveform captures much of precession and is not an exact representation of generic precessing radiation. A rotation cannot change `ell`, so a quadrupole-only precessing model can never produce an inertial `ell = 3`.
- **does_not_imply:** that the inertial `(2,1)` mode is intrinsic. At an opening angle of `0.7` rad, `32 %` of a co-precessing `(2,2)` appears there as geometry.

### Surrogate extrapolation outside the training domain
- **type:** approximation_breakdown
- **strength:** conditional
- **home:** `knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md`
- **claim:** Accuracy guarantees inside a validated parameter box do not extend outside it, and an extrapolation can look smooth while being wrong.
- **does_not_imply:** that a bigger training set fixes it. Sampling density goes as `N^(1/d)`, so doubling a seven-dimensional catalogue buys `10 %`.

---

## 4. Identifiability and degeneracy

### Distance and inclination
- **type:** identifiability_limit
- **strength:** conditional
- **home:** `knowledge/11_multimessenger/the_distance_inclination_degeneracy_and_alert_vetting.md`
- **claim:** Amplitude alone leaves distance and orientation strongly degenerate.
- **does_not_imply:** that the degeneracy is unbreakable. Higher modes, precession, a counterpart or a larger network break it partially. It **does** imply that the degeneracy is not reduced by loudness, so it does not average down over a catalogue, which `ideas/cosmology/standard_sirens.md` carries into the siren error budget.

### Mass ratio and spin
- **type:** identifiability_limit
- **strength:** conditional
- **home:** `knowledge/07_detection_and_inference/degeneracy_removing_coordinates_and_folding.md`
- **claim:** Over finite bandwidth and signal-to-noise ratio, combinations of mass ratio and spin mimic one another in the inspiral phasing.
- **does_not_imply:** that the parameters are unmeasurable. It implies that broad or biased posteriors are expected and that physics-aware coordinates help.

### Sky position with a small network
- **type:** identifiability_limit
- **strength:** conditional
- **home:** `knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md`
- **claim:** Two-detector timing and amplitude information can leave extended or multimodal sky regions.
- **does_not_imply:** that a non-detecting detector adds nothing. See the informative nondetection below, where a Virgo null shrank the GW170817 map by `6.1`.

### Finite signal-to-noise indistinguishability
- **type:** identifiability_limit
- **strength:** conditional
- **home:** `knowledge/03_waveform_modelling/waveform_accuracy_requirements.md`
- **claim:** Two physically distinct models are indistinguishable when their difference falls below the information in the data, which is the criterion `1 - M < 1/rho^2`.
- **does_not_imply:** that model differences are unimportant. The threshold moves as `rho^-2`, so `ideas/waveform_modelling/lisa_waveform_accuracy_gap.md` derives that a model `16` times better than today's requirement is `1000` times short of LISA's, with **no factor of the gap being physics**.

---

## 5. Numerical and computational floors

### Numerical relativity error floor
- **type:** numerical_floor
- **strength:** conditional
- **home:** `knowledge/10_numerical_relativity/catalogue_error_budgets.md`
- **claim:** Truncation, extraction, gauge, finite radius and initial data set an error budget; the SXS truncation mismatch is about `1e-4`.
- **does_not_imply:** that models cannot be better than simulations at anything, but it does mean **a model cannot be validated far below the reference it is compared against**. `knowledge/03_waveform_modelling/surrogates_and_the_numerical_relativity_error_floor.md` records that the best surrogates now straddle this floor rather than sitting above it.

### Inverse-problem non-uniqueness
- **type:** identifiability_limit
- **strength:** conditional
- **home:** `knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md`
- **claim:** A low residual identifies a model that fits, not the mechanism that produced the data. Fitting a ringdown with the overtone is conditioned `21` times worse at `t_0 = 20 M` than at the peak while a harmonic fit is unchanged, a two-mode fit to single-mode data returns an overtone amplitude of `0.3` times the noise, and one damped sinusoid mimics a genuine two-mode ringdown with the frequency right to `0.08 %` and the damping wrong by `34 %`.
- **does_not_imply:** that ringdown fitting is unsound, or that overtones are absent. It implies that an improved residual from an added mode is guaranteed by construction and therefore uninformative, and that **which parameter you read off decides whether you are right**. The observational question of whether overtones are present is the separate null test in Section 6.

### Discrete-grid floor in overlap calculations
- **type:** numerical_floor
- **strength:** conditional
- **home:** `knowledge/07_detection_and_inference/mismatch_in_practice.md`
- **claim:** Maximising over a discrete time grid imposes a floor near `1.7e-3` on measurable mismatch at default settings; sub-sample interpolation reduces it by about `75`.
- **does_not_imply:** that quoted mismatches below it are wrong, only that they were not measured that way. **LISA's `1e-7` target is four orders of magnitude below the standard tool's default floor**, so the requirement cannot be verified by the usual call.

---

## 6. Observational nondetections and null tests

Everything in this section is `observational`: conditional on a data set, a pipeline, a
set of priors and an observing run. **None of it is a proof of absence**, and each entry
is superseded by the next catalogue rather than settled.

### Stochastic background, ground-based
- **type:** observational_nondetection
- **strength:** observational
- **home:** `knowledge/07_detection_and_inference/stochastic_background_detection.md`
- **claim:** Ground-based cross-correlation searches have set upper limits without an established terrestrial detection.
- **does_not_imply:** anything about the nanohertz band, where pulsar timing arrays report evidence for a background. **Keeping the two separate is the single most common error in reading this result.**

### Continuous waves
- **type:** observational_nondetection
- **strength:** observational
- **home:** `knowledge/07_detection_and_inference/continuous_waves_and_the_spindown_limit.md`
- **claim:** Targeted, directed and all-sky searches have produced upper limits rather than a detection. Limits are now reaching `epsilon` of a few times `1e-6`, at the edge of what a neutron star crust is thought able to sustain.
- **does_not_imply:** that neutron stars are not deformed. **A limit above a pulsar's spindown limit constrains nothing that timing had not already established**, and the spindown limit is easiest to beat where it is least interesting: for the millisecond pulsar J0437-4715 it corresponds to `epsilon = 6.3e-9`, five orders below the crustal maximum. A `2 f_rot` null also says nothing about r-modes, which radiate near `4/3 f_rot`.

### The all-sky sensitivity ceiling
- **type:** numerical_floor
- **strength:** conditional
- **home:** `knowledge/07_detection_and_inference/coherent_and_semicoherent_searches.md`
- **claim:** A fully coherent all-sky search cannot be run: the template count grows as `T^5`, so doubling the observation multiplies the cost by `32` and the sensitivity by `1.41`. Semi-coherent searches gain only `T^(1/4)`, so matching a coherent search requires the square of the observing time.
- **does_not_imply:** that all-sky and targeted upper limits are comparable. A targeted search knows the sky position and phase from radio timing, so its template count is one and it can be coherent. **At fixed computing budget the achievable all-sky sensitivity can fall as the observation lengthens**, because cost outruns sensitivity by `T^(19/4)`.

### Unmodelled bursts
- **type:** observational_nondetection
- **strength:** observational
- **home:** `ideas/data_analysis/unmodelled_discovery_space.md`
- **claim:** Broad burst searches return rate and energy upper limits for specified waveform families.
- **does_not_imply:** exclusion of arbitrary signals. That file derives the reason: without a template the threshold rises as the fourth root of the cells searched, which is `33` in signal-to-noise ratio and `3.8e4` in volume.

### Intermediate-mass black hole mergers
- **type:** observational_nondetection
- **strength:** observational
- **home:** `ideas/astrophysics/intermediate_mass_black_holes.md`
- **claim:** Dedicated searches have returned upper limits without establishing a confident population.
- **does_not_imply:** that the population is absent. That file derives that `1e3` to `1e4` solar mass binaries merge at `4.4` to `0.44` Hz, **between the instruments**, so the non-detection is partly a statement about coverage rather than about nature.

### Parameterized deviations from general relativity
- **type:** null_test
- **strength:** observational
- **home:** `knowledge/09_tests_of_general_relativity/parametrized_post_einsteinian_framework.md`
- **claim:** Catalogue tests find deformation coefficients broadly consistent with general relativity.
- **does_not_imply:** a bound on any particular theory. `ideas/fundamental_physics/modified_gravity_waveforms.md` records that mapping a coefficient onto a theory needs that theory's waveform **through merger**, which almost no alternative theory has.

### Kerr remnant spectroscopy
- **type:** null_test
- **strength:** observational
- **home:** `knowledge/04_black_holes/black_hole_spectroscopy.md`
- **claim:** Ringdown measurements have not established compelling deviations from Kerr.
- **does_not_imply:** that the test is currently sharp. `ideas/fundamental_physics/black_hole_spectroscopy_programme.md` derives that the overtone route is `26` times harder to resolve than the harmonic route and that the harmonic vanishes at equal mass.

### Multipolar no-hair consistency
- **type:** null_test
- **strength:** observational
- **home:** `knowledge/09_tests_of_general_relativity/multipolar_no_hair_test.md`
- **claim:** Measured multipole structure is consistent with Kerr within current precision.
- **does_not_imply:** a strong constraint per event. Constraints are weak individually and model dependent.

### Inspiral-merger-ringdown consistency
- **type:** null_test
- **strength:** observational
- **home:** `ideas/fundamental_physics/strong_field_consistency_tests.md`
- **claim:** Remnant parameters inferred from the two halves of a signal agree within uncertainties.
- **does_not_imply:** that the model is correct. That file derives both failure limits: **correlated model errors make the test blind, uncorrelated ones make it produce a false deviation**, and nobody has measured which regime the models are in.

### Speed of gravity and propagation
- **type:** null_test
- **strength:** observational
- **home:** `knowledge/11_multimessenger/gw170817_and_the_speed_of_gravity.md`
- **claim:** The `1.7` s delay over `130` million years bounds the fractional speed difference at `4.1e-16`.
- **does_not_imply:** a graviton mass limit, and it does **not** improve with a closer event. The bound is a lever arm, so tightening it requires a counterpart **further** away.

---

## 7. Informative nondetections

### Virgo's weak response to GW170817
- **type:** informative_nondetection
- **strength:** observational
- **home:** `knowledge/11_multimessenger/sky_localization_and_the_informative_non_detection.md`
- **claim:** Virgo sat in a null with `|F| = 0.304` against Hanford's `0.889`, and the resulting non-detection shrank the sky map from `190` to `31` square degrees, a factor of `6.1`.
- **does_not_imply:** a detector fault. **This is the entry that shows the category is not a consolation prize**: because `F+^2 + Fx^2` is polarization independent, the inference needs no assumption about source orientation, and a null was worth a factor of six.

---

## 8. Entries with no home yet

Recorded as absences rather than omitted. Each is a real negative result from the field
guide that this repository does not currently carry.

| Entry | Kind | Why it is missing |
|---|---|---|
| Persistent directional and radiometer searches | observational_nondetection | `stochastic_background_detection.md` covers isotropic backgrounds only |
| Non-tensorial polarization null tests | null_test | Layer 01 establishes the two tensor polarizations; nothing covers scalar or vector content or what a network can separate |
| Modified dispersion null tests | null_test | The speed-of-gravity bound is covered; a frequency-dependent dispersion relation is not |
| Residual coherent power tests | null_test | Nothing covers subtracting a best-fit waveform and testing the residual against noise |
| Floating-point and cancellation floors | numerical_floor | Several files rely on differences of nearly equal quantities without stating a conditioning limit |

**Inverse-problem non-uniqueness was the seventh entry here and has been written**, into
`knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md`, and now
appears in Section 5. It was closed first because this repository's own tooling is exposed
to it: the machine-learning layer and the symbolic-regression work the `gwAgent` map
describes both rest on fits whose uniqueness is not established, and the non-complete
quasinormal basis in Section 2 is the same failure wearing different clothes.

**Continuous waves was the largest of the remaining six and has been written**, as two
files in layer 07 covering the source and the search, and both now appear above. It was
the largest because the whole source class was absent from the knowledge tree rather than
merely a null result about it, so closing it added physics rather than an index entry.

Five remain, and they are narrower: each is a specific test or floor rather than a missing
source class.
