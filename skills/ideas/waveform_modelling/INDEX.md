# waveform modelling

**Generated. Do not edit.** Rebuild with

```
python skills/_graph/build_map.py --group waveform_modelling
```

9 files. Each title is the claim the file makes, not its subject, so this
index is usually enough to decide whether to open one. Paths are relative to the
repository root; [`../../MAP.md`](../../MAP.md) is the level above this one.

| id | what it claims | built on, in this group | depended on by |
|---|---|---|---|
| `beyond-adiabatic-emri-dynamics` | Transient resonances are seven orders of magnitude larger than the term everyone is computing | `second-order-self-force-waveforms` | 1 |
| `eccentric-precessing-binaries` | Eccentricity and precession together are nine dimensions, and seven is already past the limit | - | - |
| `environmental-effects-in-waveforms` | Environments enter at negative PN order, so the same cycles that measure gravity best measure gas best, and the two are degenerate | `generic-emri-waveforms` | 3 |
| `faster-high-accuracy-waveforms` | Accuracy and speed are the same budget, and LISA needs three more orders of magnitude of each | `lisa-waveform-accuracy-gap` | 2 |
| `generic-emri-waveforms` | EMRI waveforms must be generic, accurate to a radian over a hundred thousand cycles, and fast enough to sample | `beyond-adiabatic-emri-dynamics`, `second-order-self-force-waveforms` | 1 |
| `intermediate-mass-ratio-gap` | At mass ratio one hundred, numerical relativity costs thirteen hundred times equal mass and self-force is still seven times short | `second-order-self-force-waveforms` | - |
| `lisa-waveform-accuracy-gap` | The gap between LISA's accuracy requirement and today's best waveforms is a factor of a thousand, and none of it is physics | - | 4 |
| `second-order-self-force-waveforms` | Second-order self-force is necessary and sufficient for EMRIs, and exists only for the simplest orbit | - | 3 |
| `waveform-systematics-at-high-snr` | A model that is unbiased today is biased at forty sigma at LISA signal-to-noise, without changing | - | 5 |

## What this group is built on, elsewhere

Before a file here will make sense, these are the files it assumes. Load the group they
are in, or the files themselves, rather than reading around them.

| group | files |
|---|---|
| `02_binary_dynamics` | `first-law-and-self-force-comparison`, `innermost-circular-orbit`, `orbital-precession-and-the-carrier-phase`, `pn-order-counting`, `quasi-keplerian-eccentricities` |
| `03_waveform_modelling` | `eccentric-eob-and-generic-orbits`, `eccentric-phenom-models`, `eccentric-surrogates-and-the-radial-phase`, `empirical-interpolation-and-reduced-order-quadrature`, `hybridisation-and-the-length-of-a-simulation`, `lisa-analysis-regime`, `modelling-approach-domains`, `multibanding-and-the-phase-curvature`, `perturbation-theory-calibrated-to-numerical-relativity`, `reduced-basis-and-the-greedy-algorithm`, `self-force-information-in-eob`, `surrogates-and-the-numerical-relativity-error-floor`, `the-dimensionality-wall-in-surrogate-training`, `twisting-up-and-its-limits`, `waveform-accuracy-requirements` |
| `04_black_holes` | `kerr-geodesics-and-the-carter-constant`, `teukolsky-equation` |
| `05_environmental_effects` | `dynamical-friction-and-accretion`, `environmental-dephasing` |
| `07_detection_and_inference` | `bayesian-parameter-estimation-and-the-fisher-matrix`, `hierarchical-population-inference`, `mismatch-in-practice` |
| `09_tests_of_general_relativity` | `parametrized-post-einsteinian-framework`, `testing-strategy-and-theory-requirements` |
| `10_numerical_relativity` | `catalogue-error-budgets` |

## Software attached to this group

[`BHPTNRSurrogate`](../../software/BHPTNRSurrogate/SKILL.md), [`BHPTNR_Remnant`](../../software/BHPTNR_Remnant/SKILL.md), [`BHPTutils`](../../software/BHPTutils/SKILL.md), [`FastEMRIWaveforms`](../../software/FastEMRIWaveforms/SKILL.md), [`KerrGeoPy`](../../software/KerrGeoPy/SKILL.md), [`bhptoolkit`](../../software/bhptoolkit/SKILL.md), [`bilby`](../../software/bilby/SKILL.md), [`cogwheel`](../../software/cogwheel/SKILL.md), [`gwfast`](../../software/gwfast/SKILL.md), [`gwsurrogate`](../../software/gwsurrogate/SKILL.md), [`jax-nrsur7dq4-nn`](../../software/jax-nrsur7dq4-nn/SKILL.md), [`lalsuite`](../../software/lalsuite/SKILL.md), [`phenomxpy`](../../software/phenomxpy/SKILL.md), [`pyEFPE`](../../software/pyEFPE/SKILL.md), [`pycbc`](../../software/pycbc/SKILL.md), [`pyseobnr`](../../software/pyseobnr/SKILL.md), [`sxs`](../../software/sxs/SKILL.md), [`teobresums`](../../software/teobresums/SKILL.md)

Each is a map of one package: what it does, how it is used, and what it gets wrong.

## Where the files are

| id | path |
|---|---|
| `beyond-adiabatic-emri-dynamics` | `skills/ideas/waveform_modelling/beyond_adiabatic_emri_dynamics.md` |
| `eccentric-precessing-binaries` | `skills/ideas/waveform_modelling/eccentric_precessing_binaries.md` |
| `environmental-effects-in-waveforms` | `skills/ideas/waveform_modelling/environmental_effects_in_waveforms.md` |
| `faster-high-accuracy-waveforms` | `skills/ideas/waveform_modelling/faster_high_accuracy_waveforms.md` |
| `generic-emri-waveforms` | `skills/ideas/waveform_modelling/generic_emri_waveforms.md` |
| `intermediate-mass-ratio-gap` | `skills/ideas/waveform_modelling/intermediate_mass_ratio_gap.md` |
| `lisa-waveform-accuracy-gap` | `skills/ideas/waveform_modelling/lisa_waveform_accuracy_gap.md` |
| `second-order-self-force-waveforms` | `skills/ideas/waveform_modelling/second_order_self_force_waveforms.md` |
| `waveform-systematics-at-high-snr` | `skills/ideas/waveform_modelling/waveform_systematics_at_high_snr.md` |
