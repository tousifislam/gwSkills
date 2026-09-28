# 07 detection and inference

**Generated. Do not edit.** Rebuild with

```
python skills/_graph/build_map.py --group 07_detection_and_inference
```

17 files. Each title is the claim the file makes, not its subject, so this
index is usually enough to decide whether to open one. Paths are relative to the
repository root; [`../../MAP.md`](../../MAP.md) is the level above this one.

| id | what it claims | built on, in this group | depended on by |
|---|---|---|---|
| `bayesian-parameter-estimation-and-the-fisher-matrix` | Errors fall as one over SNR, and correlations always make them worse | `matched-filtering-optimality` | 13 |
| `coherent-and-semicoherent-searches` | A coherent search gains as the square root of time and costs the fifth power of it, which is why no all-sky search is coherent | `continuous-waves-and-the-spindown-limit`, `detection-thresholds-and-coincidence`, `matched-filtering-optimality`, `search-pipeline-architecture`, `stochastic-background-detection` | - |
| `continuous-waves-and-the-spindown-limit` | A continuous-wave null result says nothing until it beats the spindown limit, and then it says a great deal | `matched-filtering-optimality` | 1 |
| `degeneracy-removing-coordinates-and-folding` | Multimodality is a symmetry, and folding removes it exactly | `bayesian-parameter-estimation-and-the-fisher-matrix`, `posterior-sampling-and-calibration` | 1 |
| `detection-thresholds-and-coincidence` | Where 7.5 sigma comes from, and why a thousand templates cost almost nothing | `matched-filtering-optimality` | 6 |
| `eccentric-pe-priors-and-anomalies` | An eccentricity Bayes factor is set as much by the prior's lower edge as by the data | `pe-priors-lvk-and-ias` | - |
| `hellings-downs-correlation` | The smoking gun is a factor of two at zero separation | `matched-filtering-optimality`, `stochastic-background-detection` | 4 |
| `hierarchical-population-inference` | The denominator is the whole problem | `bayesian-parameter-estimation-and-the-fisher-matrix` | 7 |
| `higher-mode-searches` | Extrinsic parameters do not belong in a template bank | `detection-thresholds-and-coincidence`, `matched-filtering-optimality` | 2 |
| `inverse-problems-and-non-uniqueness` | A fit that is good is not a decomposition that is right, and the overtone pair proves it | `bayesian-parameter-estimation-and-the-fisher-matrix`, `matched-filtering-optimality` | 7 |
| `matched-filtering-optimality` | Why the optimal filter is the signal itself, and why that makes it a likelihood | - | 14 |
| `mismatch-in-practice` | A mismatch below a thousandth is usually measuring the time grid | `matched-filtering-optimality` | 5 |
| `pe-priors-lvk-and-ias` | LVK and IAS priors differ in spin and distance, and the spin difference moves chi_eff by a factor of four | `bayesian-parameter-estimation-and-the-fisher-matrix`, `hierarchical-population-inference`, `posterior-sampling-and-calibration` | 1 |
| `posterior-sampling-and-calibration` | How to know a posterior is right, and the one factor that limits model selection | `bayesian-parameter-estimation-and-the-fisher-matrix` | 8 |
| `pulsar-timing-residuals-and-noise` | The timing model absorbs the signal, and 13/3 comes from Peters | `hellings-downs-correlation` | - |
| `search-pipeline-architecture` | Matched filtering is one line of algebra; the pipeline is everything else | `detection-thresholds-and-coincidence`, `higher-mode-searches`, `matched-filtering-optimality` | 2 |
| `stochastic-background-detection` | A search whose sensitivity grows as the fourth root of time | `detection-thresholds-and-coincidence`, `matched-filtering-optimality` | 8 |

## What this group is built on, elsewhere

Before a file here will make sense, these are the files it assumes. Load the group they
are in, or the files themselves, rather than reading around them.

| group | files |
|---|---|
| `01_fundamentals` | `circular-binary-strain`, `gw-frequency-bands`, `multipole-moments-and-radiation`, `quadrupole-formula` |
| `02_binary_dynamics` | `circular-orbital-decay`, `eccentricity-evolution`, `inclination-and-polarization-amplitudes`, `quasi-keplerian-eccentricities` |
| `03_waveform_modelling` | `eccentric-eob-and-generic-orbits`, `eccentric-phenom-models` |
| `04_black_holes` | `excitation-factors`, `kerr-qnm-spectrum`, `quasinormal-mode-definition` |
| `06_propagation_and_cosmology` | `cosmological-propagation-and-standard-sirens` |
| `08_black_hole_astrophysics` | `tov-equation-and-maximum-masses` |

## Software for this group

No file here names a package. `software:` attachments are carried by the ideas and
pitfalls trees, and knowledge files do not use them, so the absence is a property of
this tree rather than a statement that no code is relevant. Find the code maps by
domain tag instead, in the table at the end of [`../../MAP.md`](../../MAP.md).

## Where the files are

| id | path |
|---|---|
| `bayesian-parameter-estimation-and-the-fisher-matrix` | `skills/knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md` |
| `coherent-and-semicoherent-searches` | `skills/knowledge/07_detection_and_inference/coherent_and_semicoherent_searches.md` |
| `continuous-waves-and-the-spindown-limit` | `skills/knowledge/07_detection_and_inference/continuous_waves_and_the_spindown_limit.md` |
| `degeneracy-removing-coordinates-and-folding` | `skills/knowledge/07_detection_and_inference/degeneracy_removing_coordinates_and_folding.md` |
| `detection-thresholds-and-coincidence` | `skills/knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md` |
| `eccentric-pe-priors-and-anomalies` | `skills/knowledge/07_detection_and_inference/eccentric_pe_priors_and_anomalies.md` |
| `hellings-downs-correlation` | `skills/knowledge/07_detection_and_inference/hellings_downs_correlation.md` |
| `hierarchical-population-inference` | `skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md` |
| `higher-mode-searches` | `skills/knowledge/07_detection_and_inference/higher_mode_searches.md` |
| `inverse-problems-and-non-uniqueness` | `skills/knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md` |
| `matched-filtering-optimality` | `skills/knowledge/07_detection_and_inference/matched_filtering_optimality.md` |
| `mismatch-in-practice` | `skills/knowledge/07_detection_and_inference/mismatch_in_practice.md` |
| `pe-priors-lvk-and-ias` | `skills/knowledge/07_detection_and_inference/pe_priors_lvk_and_ias.md` |
| `posterior-sampling-and-calibration` | `skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md` |
| `pulsar-timing-residuals-and-noise` | `skills/knowledge/07_detection_and_inference/pulsar_timing_residuals_and_noise.md` |
| `search-pipeline-architecture` | `skills/knowledge/07_detection_and_inference/search_pipeline_architecture.md` |
| `stochastic-background-detection` | `skills/knowledge/07_detection_and_inference/stochastic_background_detection.md` |
