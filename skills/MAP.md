# The map

**Generated. Do not edit.** Rebuild with

```
python skills/_graph/build_map.py
```

This is the cheap view of the set: what exists, and where to look next. It is meant to
be read in full before any question is answered, so it says what each group is and
nothing about what any file in it claims.

Three levels, each loaded only when the one above says it is worth it:

| level | file | what it gives |
|---|---|---|
| 1 | this file | the trees, the groups, and the door into each one |
| 2 | `<group>/INDEX.md` | every file in one group, as the claim it makes |
| 3 | the file itself | the result, its assumptions, its validity range, its checks |

Edges are followed the same way at every level: `requires:` names what a file is built
on, and the reverse of that relation names what would break if it were wrong. Software
maps hang off files as `software:` attachments and are grouped by the domain tags at
the end of this document.

[`GRAPH.md`](GRAPH.md) is the other view, for auditing the structure rather than using
it: depth distributions, cycles, layer inversions and a full reverse index.
[`REFERENCES.md`](REFERENCES.md) is where every source landed.

## The trees

| tree | files | groups | what it holds |
|---|---|---|---|
| [`knowledge/`](knowledge) | 195 | 14 | source-anchored results, one file one result |
| [`ideas/`](ideas) | 33 | 5 | open problems, each with the size of its gap derived |
| [`pitfalls/`](pitfalls) | 11 | 4 | traps, each sprung by its own check |
| [`scientific_practice/`](scientific_practice) | 13 | 12 | how to think about science, anchored in this record |
| [`negative_results/`](negative_results/REGISTRY.md) | registry | - | what is ruled out, and what that does not imply |
| [`software/`](software) | 111 | 21 | code maps, one per package, tagged by domain |

## Knowledge layers

Each layer is anchored on one open primary source and stops where that source stops.
**Start here** names the files in the layer that the most others are built on, which
is where an unfamiliar question is usually best entered.

| layer | files | start here |
|---|---|---|
| [`01_fundamentals`](knowledge/01_fundamentals/INDEX.md) | 23 | `gw-frequency-bands`, `circular-binary-strain`, `quadrupole-formula` |
| [`02_binary_dynamics`](knowledge/02_binary_dynamics/INDEX.md) | 27 | `pn-order-counting`, `circular-orbital-decay`, `chirp-mass` |
| [`03_waveform_modelling`](knowledge/03_waveform_modelling/INDEX.md) | 36 | `waveform-accuracy-requirements`, `surrogates-and-the-numerical-relativity-error-floor`, `modelling-approach-domains` |
| [`04_black_holes`](knowledge/04_black_holes/INDEX.md) | 19 | `kerr-qnm-spectrum`, `light-ring-and-the-eikonal-correspondence`, `quasinormal-mode-definition` |
| [`05_environmental_effects`](knowledge/05_environmental_effects/INDEX.md) | 4 | `dynamical-friction-and-accretion`, `environmental-dephasing` |
| [`06_propagation_and_cosmology`](knowledge/06_propagation_and_cosmology/INDEX.md) | 3 | `cosmological-propagation-and-standard-sirens`, `short-wave-expansion` |
| [`07_detection_and_inference`](knowledge/07_detection_and_inference/INDEX.md) | 17 | `matched-filtering-optimality`, `bayesian-parameter-estimation-and-the-fisher-matrix`, `posterior-sampling-and-calibration` |
| [`08_black_hole_astrophysics`](knowledge/08_black_hole_astrophysics/INDEX.md) | 15 | `formation-channels`, `tov-equation-and-maximum-masses`, `massive-black-hole-growth` |
| [`09_tests_of_general_relativity`](knowledge/09_tests_of_general_relativity/INDEX.md) | 4 | `testing-strategy-and-theory-requirements`, `multipolar-no-hair-test`, `parametrized-post-einsteinian-framework` |
| [`10_numerical_relativity`](knowledge/10_numerical_relativity/INDEX.md) | 9 | `the-3plus1-decomposition-and-hyperbolicity`, `the-2005-breakthrough`, `catalogue-error-budgets` |
| [`11_multimessenger`](knowledge/11_multimessenger/INDEX.md) | 10 | `counterpart-searches-and-the-galaxy-count`, `burst-sources-and-the-energy-distance-wall`, `kilonova-timescales-and-the-opacity-split` |
| [`12_machine_learning`](knowledge/12_machine_learning/INDEX.md) | 12 | `amortized-inference-and-the-training-prior`, `neural-posterior-estimation-in-practice`, `neural-posterior-estimation-and-js-divergence` |
| [`13_detector_characterization`](knowledge/13_detector_characterization/INDEX.md) | 7 | `data-quality-vetoes-and-the-marginal-event`, `the-noise-budget-and-where-sensitivity-comes-from`, `duty-factor-and-coincident-observing-time` |
| [`14_scattering_amplitudes`](knowledge/14_scattering_amplitudes/INDEX.md) | 9 | `scattering-observables-and-the-pm-programme`, `radiation-reaction-enters-through-angular-momentum-first`, `waveform-from-the-five-point-amplitude-and-the-cut` |

## Ideas

| group | files | start here |
|---|---|---|
| [`astrophysics`](ideas/astrophysics/INDEX.md) | 7 | `hierarchical-black-hole-growth`, `massive-black-hole-seeds` |
| [`cosmology`](ideas/cosmology/INDEX.md) | 5 | `early-universe-backgrounds`, `primordial-black-holes` |
| [`data_analysis`](ideas/data_analysis/INDEX.md) | 6 | `global-fit-problem`, `overlapping-lisa-sources` |
| [`fundamental_physics`](ideas/fundamental_physics/INDEX.md) | 6 | `black-hole-spectroscopy-programme`, `horizon-tests` |
| [`waveform_modelling`](ideas/waveform_modelling/INDEX.md) | 9 | `waveform-systematics-at-high-snr`, `lisa-waveform-accuracy-gap` |

## Pitfalls

| group | files | start here |
|---|---|---|
| [`parameter_estimation`](pitfalls/parameter_estimation/INDEX.md) | 2 | `prior-dominated-posterior`, `waveform-systematics-as-parameter-bias` |
| [`ringdown`](pitfalls/ringdown/INDEX.md) | 3 | `good-qnm-fit-not-qnm-detection` |
| [`surrogate_modeling`](pitfalls/surrogate_modeling/INDEX.md) | 3 | `eim-nodes-are-not-optimal-nodes`, `mean-error-hides-worst-case` |
| [`waveform_modeling`](pitfalls/waveform_modeling/INDEX.md) | 3 | `alignment-window-dependence`, `low-mismatch-is-not-pointwise-accuracy` |

## Scientific practice

| group | files | start here |
|---|---|---|
| [`anderson`](scientific_practice/anderson/INDEX.md) | 1 | `more-is-different` |
| [`chandrasekhar`](scientific_practice/chandrasekhar/INDEX.md) | 1 | `simplicity-as-a-mark-of-truth` |
| [`dirac`](scientific_practice/dirac/INDEX.md) | 1 | `mathematical-beauty-as-a-guide` |
| [`einstein`](scientific_practice/einstein/INDEX.md) | 1 | `theoretical-concepts-are-constructed` |
| [`feynman`](scientific_practice/feynman/INDEX.md) | 2 | `report-evidence-against-your-own-hypothesis`, `the-first-principle-is-not-to-fool-yourself` |
| [`kuhn`](scientific_practice/kuhn/INDEX.md) | 1 | `discovery-is-a-process-not-an-event` |
| [`medawar`](scientific_practice/medawar/INDEX.md) | 1 | `the-paper-misrepresents-the-reasoning` |
| [`platt`](scientific_practice/platt/INDEX.md) | 1 | `strong-inference` |
| [`poincare`](scientific_practice/poincare/INDEX.md) | 1 | `some-structures-are-conventions` |
| [`polya`](scientific_practice/polya/INDEX.md) | 1 | `verification-is-not-proof` |
| [`popper`](scientific_practice/popper/INDEX.md) | 1 | `a-claim-that-cannot-fail-says-nothing` |
| [`wigner`](scientific_practice/wigner/INDEX.md) | 1 | `mathematics-developed-elsewhere-fits` |

## Software, by domain

One map per package under `software/<package>/SKILL.md`, each tagged with the domains
it serves. A package may carry several tags. The count after each tag is how many maps
carry it, so a tag with a small count is a thin corner of the set rather than a
well-covered one.

| family | tags |
|---|---|
| **waveforms** | `numerical_relativity` (12), `perturbation_theory` (9), `ringdown_and_remnants` (11), `waveform_modelling` (31) |
| **detection** | `data_access` (3), `detector_characterization` (4), `searches` (11) |
| **inference** | `forecasting` (4), `machine_learning` (9), `parameter_estimation` (29) |
| **bands** | `continuous_waves` (3), `lisa` (5), `pulsar_timing` (4), `stochastic_background` (1) |
| **astrophysics** | `cosmology` (1), `environmental_effects` (2), `lensing` (5), `multimessenger` (8), `populations` (19), `tests_of_gr` (2) |
| **meta** | `llm_agents` (2) |
