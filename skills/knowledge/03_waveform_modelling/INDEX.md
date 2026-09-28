# 03 waveform modelling

**Generated. Do not edit.** Rebuild with

```
python skills/_graph/build_map.py --group 03_waveform_modelling
```

36 files. Each title is the claim the file makes, not its subject, so this
index is usually enough to decide whether to open one. Paths are relative to the
repository root; [`../../MAP.md`](../../MAP.md) is the level above this one.

| id | what it claims | built on, in this group | depended on by |
|---|---|---|---|
| `backwards-one-body` | Run the light-ring congruence backwards and the merger falls out with nothing fitted | `modelling-approach-domains` | 4 |
| `bob-validation-and-the-superkick-disagreement` | Two papers disagree about whether BOB models the current quadrupole, and one says the other did not run BOB | `backwards-one-body` | 1 |
| `eccentric-eob-and-generic-orbits` | Eccentric radiation reaction is good to five percent where circular is good to a thousandth | `effective-one-body-foundations`, `resummation-and-the-logarithm-trap` | 4 |
| `eccentric-inspiral-matched-to-a-circular-merger` | Circularisation before merger is what lets an eccentric inspiral borrow a quasi-circular merger | `eccentric-surrogates-and-the-radial-phase`, `fitting-factor-and-detection-rate`, `waveform-accuracy-requirements` | - |
| `eccentric-phenom-models` | An expansion in e squared buys a factor of six per order, which is why 0.4 is the working limit | `eccentric-eob-and-generic-orbits`, `phenomenological-construction` | 2 |
| `eccentric-surrogates-and-the-radial-phase` | Changing what you parameterise by bought fifty times the accuracy, without more simulations | `eccentric-eob-and-generic-orbits`, `surrogates-and-the-numerical-relativity-error-floor` | 2 |
| `effective-one-body-foundations` | The effective-one-body map, and why it works where the PN series fails | `modelling-approach-domains` | 6 |
| `empirical-interpolation-and-reduced-order-quadrature` | Where you put the nodes decides whether interpolation works at all | `reduced-basis-and-the-greedy-algorithm`, `waveform-accuracy-requirements` | 5 |
| `eob-beyond-general-relativity` | The remnant moves the ringdown ten to a hundred times more than the modified spectrum does | `seobnrv5-construction` | 1 |
| `eob-waveform-models` | The two production EOB lineages, and what they are calibrated to | `effective-one-body-foundations`, `waveform-accuracy-requirements` | 2 |
| `equatorial-asymmetry-and-the-recoil` | A model that imposes the mode-symmetry relation predicts exactly zero out-of-plane recoil | `effective-one-body-foundations` | 2 |
| `fitting-factor-and-detection-rate` | Fitting factor, range, and the cube law for detection rate | `waveform-accuracy-requirements` | 1 |
| `frequency-domain-sign-conventions` | The Fourier kernel fixes the sign of the frequency-domain phase, and a match cannot undo the wrong choice | `stationary-phase-and-the-time-domain-families` | - |
| `hp-greedy-and-local-reduced-bases` | Splitting the parameter domain buys basis dimension and spends the error estimate | `empirical-interpolation-and-reduced-order-quadrature`, `reduced-basis-and-the-greedy-algorithm`, `the-dimensionality-wall-in-surrogate-training` | - |
| `hybridisation-and-the-length-of-a-simulation` | Below fifty solar masses most of an NR surrogate is not numerical relativity | `surrogates-and-the-numerical-relativity-error-floor` | 2 |
| `lisa-analysis-regime` | Why LISA analysis is not ground-based analysis | `waveform-accuracy-requirements` | 6 |
| `modelling-approach-domains` | Which waveform formalism is valid where | `lisa-analysis-regime`, `waveform-accuracy-requirements` | 7 |
| `multibanding-and-the-phase-curvature` | The grid you need thins as the eleven-sixths power of frequency, which is where the factor of fifty comes from | `phenomenological-construction`, `ringdown-mode-mixing` | 1 |
| `perturbation-theory-calibrated-to-numerical-relativity` | A one-parameter change of mass unit carries perturbation theory down to mass ratio two and a half | `the-dimensionality-wall-in-surrogate-training` | 1 |
| `phenomenological-construction` | Phenom solves no equation of motion, so calibration is not one ingredient among several | `modelling-approach-domains` | 7 |
| `post-minkowskian-eob-waveforms` | Scattering data calibrates a bound-orbit waveform, and it works | `effective-one-body-foundations`, `eob-waveform-models` | - |
| `reduced-basis-and-the-greedy-algorithm` | Smooth parameter dependence buys exponential compression | - | 6 |
| `remnant-surrogates` | An order of magnitude over the fitting formulae, and error bars that most fits do not carry | `surrogates-and-the-numerical-relativity-error-floor` | - |
| `resummation-and-the-logarithm-trap` | Freezing a logarithm before you Pade it costs a factor of three in waveform accuracy | `effective-one-body-foundations` | 3 |
| `ringdown-mode-mixing` | The spherical (3,2) ringdown channel is mostly leaked (2,2), and that is a spin effect | `phenomenological-construction` | 2 |
| `self-force-information-in-eob` | One formalism now spans mass ratios from one to fifty thousand, and the small-ratio end feeds the large | `modelling-approach-domains`, `seobnrv5-construction` | 1 |
| `seobnrv5-construction` | The dominant mode is accurate to a thousandth in ninety percent of cases, and the full mode set in half | `eob-waveform-models`, `resummation-and-the-logarithm-trap` | 2 |
| `stationary-phase-and-the-time-domain-families` | For a heavy binary the stationary phase approximation has broken down before the signal enters the band | `phenomenological-construction` | 2 |
| `surrogates-and-the-numerical-relativity-error-floor` | A surrogate at the simulation error floor cannot be improved by modelling, only by simulating | `modelling-approach-domains`, `reduced-basis-and-the-greedy-algorithm` | 10 |
| `surrogates-for-exotic-compact-objects` | A surrogate does not know its source is a black hole, which is the opportunity and the trap | `reduced-basis-and-the-greedy-algorithm`, `surrogates-and-the-numerical-relativity-error-floor`, `the-parametric-fit-is-the-remaining-free-choice`, `waveform-accuracy-requirements` | - |
| `the-dimensionality-wall-in-surrogate-training` | Fifteen hundred simulations in seven dimensions is under three points per dimension | `surrogates-and-the-numerical-relativity-error-floor` | 5 |
| `the-direct-wave-and-what-bob-explains` | A sum of quasinormal modes is not the whole merger, and what is left over is what BOB was describing | `backwards-one-body` | - |
| `the-parametric-fit-is-the-remaining-free-choice` | The greedy and the EIM come with bounds, the regression across parameters does not | `empirical-interpolation-and-reduced-order-quadrature`, `surrogates-and-the-numerical-relativity-error-floor`, `waveform-accuracy-requirements` | 3 |
| `tidal-phase-and-the-love-number` | A 5PN effect is measurable because its coefficient is eight thousand times natural size | `phenomenological-construction` | 1 |
| `twisting-up-and-its-limits` | A rotation cannot change ell, so a quadrupole-only co-precessing model can never produce an inertial ell of three | `equatorial-asymmetry-and-the-recoil`, `phenomenological-construction`, `stationary-phase-and-the-time-domain-families` | 1 |
| `waveform-accuracy-requirements` | How accurate a waveform model has to be | - | 17 |

## What this group is built on, elsewhere

Before a file here will make sense, these are the files it assumes. Load the group they
are in, or the files themselves, rather than reading around them.

| group | files |
|---|---|
| `02_binary_dynamics` | `innermost-circular-orbit`, `orbital-stability-criterion`, `post-minkowskian-expansion`, `spherical-harmonic-modes` |
| `04_black_holes` | `light-ring-and-the-eikonal-correspondence` |
| `08_black_hole_astrophysics` | `tov-equation-and-maximum-masses` |

## Software for this group

No file here names a package. `software:` attachments are carried by the ideas and
pitfalls trees, and knowledge files do not use them, so the absence is a property of
this tree rather than a statement that no code is relevant. Find the code maps by
domain tag instead, in the table at the end of [`../../MAP.md`](../../MAP.md).

## Where the files are

| id | path |
|---|---|
| `backwards-one-body` | `skills/knowledge/03_waveform_modelling/backwards_one_body.md` |
| `bob-validation-and-the-superkick-disagreement` | `skills/knowledge/03_waveform_modelling/bob_validation_and_the_superkick_disagreement.md` |
| `eccentric-eob-and-generic-orbits` | `skills/knowledge/03_waveform_modelling/eccentric_eob_and_generic_orbits.md` |
| `eccentric-inspiral-matched-to-a-circular-merger` | `skills/knowledge/03_waveform_modelling/eccentric_inspiral_matched_to_a_circular_merger.md` |
| `eccentric-phenom-models` | `skills/knowledge/03_waveform_modelling/eccentric_phenom_models.md` |
| `eccentric-surrogates-and-the-radial-phase` | `skills/knowledge/03_waveform_modelling/eccentric_surrogates_and_the_radial_phase.md` |
| `effective-one-body-foundations` | `skills/knowledge/03_waveform_modelling/effective_one_body_foundations.md` |
| `empirical-interpolation-and-reduced-order-quadrature` | `skills/knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md` |
| `eob-beyond-general-relativity` | `skills/knowledge/03_waveform_modelling/eob_beyond_general_relativity.md` |
| `eob-waveform-models` | `skills/knowledge/03_waveform_modelling/eob_waveform_models.md` |
| `equatorial-asymmetry-and-the-recoil` | `skills/knowledge/03_waveform_modelling/equatorial_asymmetry_and_the_recoil.md` |
| `fitting-factor-and-detection-rate` | `skills/knowledge/03_waveform_modelling/fitting_factor_and_detection_rate.md` |
| `frequency-domain-sign-conventions` | `skills/knowledge/03_waveform_modelling/frequency_domain_sign_conventions.md` |
| `hp-greedy-and-local-reduced-bases` | `skills/knowledge/03_waveform_modelling/hp_greedy_and_local_reduced_bases.md` |
| `hybridisation-and-the-length-of-a-simulation` | `skills/knowledge/03_waveform_modelling/hybridisation_and_the_length_of_a_simulation.md` |
| `lisa-analysis-regime` | `skills/knowledge/03_waveform_modelling/lisa_analysis_regime.md` |
| `modelling-approach-domains` | `skills/knowledge/03_waveform_modelling/modelling_approach_domains.md` |
| `multibanding-and-the-phase-curvature` | `skills/knowledge/03_waveform_modelling/multibanding_and_the_phase_curvature.md` |
| `perturbation-theory-calibrated-to-numerical-relativity` | `skills/knowledge/03_waveform_modelling/perturbation_theory_calibrated_to_numerical_relativity.md` |
| `phenomenological-construction` | `skills/knowledge/03_waveform_modelling/phenomenological_construction.md` |
| `post-minkowskian-eob-waveforms` | `skills/knowledge/03_waveform_modelling/post_minkowskian_eob_waveforms.md` |
| `reduced-basis-and-the-greedy-algorithm` | `skills/knowledge/03_waveform_modelling/reduced_basis_and_the_greedy_algorithm.md` |
| `remnant-surrogates` | `skills/knowledge/03_waveform_modelling/remnant_surrogates.md` |
| `resummation-and-the-logarithm-trap` | `skills/knowledge/03_waveform_modelling/resummation_and_the_logarithm_trap.md` |
| `ringdown-mode-mixing` | `skills/knowledge/03_waveform_modelling/ringdown_mode_mixing.md` |
| `self-force-information-in-eob` | `skills/knowledge/03_waveform_modelling/self_force_information_in_eob.md` |
| `seobnrv5-construction` | `skills/knowledge/03_waveform_modelling/seobnrv5_construction.md` |
| `stationary-phase-and-the-time-domain-families` | `skills/knowledge/03_waveform_modelling/stationary_phase_and_the_time_domain_families.md` |
| `surrogates-and-the-numerical-relativity-error-floor` | `skills/knowledge/03_waveform_modelling/surrogates_and_the_numerical_relativity_error_floor.md` |
| `surrogates-for-exotic-compact-objects` | `skills/knowledge/03_waveform_modelling/surrogates_for_exotic_compact_objects.md` |
| `the-dimensionality-wall-in-surrogate-training` | `skills/knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md` |
| `the-direct-wave-and-what-bob-explains` | `skills/knowledge/03_waveform_modelling/the_direct_wave_and_what_bob_explains.md` |
| `the-parametric-fit-is-the-remaining-free-choice` | `skills/knowledge/03_waveform_modelling/the_parametric_fit_is_the_remaining_free_choice.md` |
| `tidal-phase-and-the-love-number` | `skills/knowledge/03_waveform_modelling/tidal_phase_and_the_love_number.md` |
| `twisting-up-and-its-limits` | `skills/knowledge/03_waveform_modelling/twisting_up_and_its_limits.md` |
| `waveform-accuracy-requirements` | `skills/knowledge/03_waveform_modelling/waveform_accuracy_requirements.md` |
