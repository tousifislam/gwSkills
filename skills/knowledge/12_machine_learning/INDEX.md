# 12 machine learning

**Generated. Do not edit.** Rebuild with

```
python skills/_graph/build_map.py --group 12_machine_learning
```

12 files. Each title is the claim the file makes, not its subject, so this
index is usually enough to decide whether to open one. Paths are relative to the
repository root; [`../../MAP.md`](../../MAP.md) is the level above this one.

| id | what it claims | built on, in this group | depended on by |
|---|---|---|---|
| `amortized-inference-and-the-training-prior` | The training distribution is the prior, and importance sampling buys it back at the cost of being likelihood-free | `neural-posterior-estimation-and-js-divergence` | 5 |
| `conditioning-on-the-noise-and-the-analysis-settings` | A network conditioned on the noise still has the distribution of noises frozen | `amortized-inference-and-the-training-prior` | - |
| `detector-characterization-and-noise-subtraction` | Glitches outnumber signals four thousand to one, and 25 Mpc of range is worth 11 percent of the sky | - | 1 |
| `end-to-end-population-inference` | Skipping the per-event posterior removes the Monte Carlo noise that the denominator introduces | `neural-posterior-estimation-in-practice` | - |
| `equivariance-and-the-pose-of-the-data` | One symmetry is exact and the other is broken by the antenna patterns | `neural-posterior-estimation-in-practice` | - |
| `importance-sampling-and-the-sample-efficiency` | Ten percent sample efficiency is a proposal off by one and a half posterior widths | `amortized-inference-and-the-training-prior`, `neural-posterior-estimation-in-practice` | 1 |
| `learned-classifiers-and-the-likelihood-ratio` | A perfectly trained classifier is a matched filter, so a network cannot win where matched filtering is optimal | - | 1 |
| `neural-posterior-estimation-and-js-divergence` | The metric used to validate learned posteriors has a ceiling of 0.69 nats and a floor of 0.002 | - | 3 |
| `neural-posterior-estimation-in-practice` | The speed is real and it is not the interesting part | `amortized-inference-and-the-training-prior`, `neural-posterior-estimation-and-js-divergence` | 4 |
| `real-time-inference-for-neutron-star-mergers` | A thirty percent smaller sky map is thirty percent fewer galaxies, and minutes of warning is a different thing entirely | `neural-posterior-estimation-in-practice` | 1 |
| `signal-duration-and-the-analysis-window` | A one-second window on a ten-second chirp keeps 64 percent of the signal-to-noise, not 9 | `the-mlgwsc-benchmark` | - |
| `the-mlgwsc-benchmark` | A factor of 1.4 in distance is a factor of 2.7 in events, and it is entirely the real-noise term | `detector-characterization-and-noise-subtraction`, `learned-classifiers-and-the-likelihood-ratio` | 1 |

## What this group is built on, elsewhere

Before a file here will make sense, these are the files it assumes. Load the group they
are in, or the files themselves, rather than reading around them.

| group | files |
|---|---|
| `01_fundamentals` | `antenna-patterns-and-network-geometry` |
| `07_detection_and_inference` | `bayesian-parameter-estimation-and-the-fisher-matrix`, `detection-thresholds-and-coincidence`, `hierarchical-population-inference`, `matched-filtering-optimality`, `posterior-sampling-and-calibration` |
| `11_multimessenger` | `counterpart-searches-and-the-galaxy-count` |

## Software for this group

No file here names a package. `software:` attachments are carried by the ideas and
pitfalls trees, and knowledge files do not use them, so the absence is a property of
this tree rather than a statement that no code is relevant. Find the code maps by
domain tag instead, in the table at the end of [`../../MAP.md`](../../MAP.md).

## Where the files are

| id | path |
|---|---|
| `amortized-inference-and-the-training-prior` | `skills/knowledge/12_machine_learning/amortized_inference_and_the_training_prior.md` |
| `conditioning-on-the-noise-and-the-analysis-settings` | `skills/knowledge/12_machine_learning/conditioning_on_the_noise_and_the_analysis_settings.md` |
| `detector-characterization-and-noise-subtraction` | `skills/knowledge/12_machine_learning/detector_characterization_and_noise_subtraction.md` |
| `end-to-end-population-inference` | `skills/knowledge/12_machine_learning/end_to_end_population_inference.md` |
| `equivariance-and-the-pose-of-the-data` | `skills/knowledge/12_machine_learning/equivariance_and_the_pose_of_the_data.md` |
| `importance-sampling-and-the-sample-efficiency` | `skills/knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md` |
| `learned-classifiers-and-the-likelihood-ratio` | `skills/knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md` |
| `neural-posterior-estimation-and-js-divergence` | `skills/knowledge/12_machine_learning/neural_posterior_estimation_and_js_divergence.md` |
| `neural-posterior-estimation-in-practice` | `skills/knowledge/12_machine_learning/neural_posterior_estimation_in_practice.md` |
| `real-time-inference-for-neutron-star-mergers` | `skills/knowledge/12_machine_learning/real_time_inference_for_neutron_star_mergers.md` |
| `signal-duration-and-the-analysis-window` | `skills/knowledge/12_machine_learning/signal_duration_and_the_analysis_window.md` |
| `the-mlgwsc-benchmark` | `skills/knowledge/12_machine_learning/the_mlgwsc_benchmark.md` |
