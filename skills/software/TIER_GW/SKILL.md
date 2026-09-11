---
name: TIER_GW
description: >
  Wadekar's TIER, a machine-learning classifier that augments a search pipeline's detection
  statistic using summary statistics of the extended strain around a candidate rather than
  only the template overlap. Load this for the idea and the feature list, since the
  repository is one notebook and the data sits behind a tokenized Zenodo link. Its own
  progression from random forest to a ratio estimator to deep sets is the useful part.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [searches, machine_learning]
package: TIER_GW
mapped_against: "TIER_GW at commit 3d26efd, 2025-07-16, read 2026-09-02"
repository: https://github.com/JayWadekar/TIER_GW
repository_access: public
pypi: none
documentation: none
related: [gwIAS-HM, pycbc, gstlal, iDQ, pyomicron, flywheel]
knowledge:
  - knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md
  - knowledge/12_machine_learning/signal_duration_and_the_analysis_window.md
  - knowledge/12_machine_learning/equivariance_and_the_pose_of_the_data.md
  - knowledge/12_machine_learning/detector_characterization_and_noise_subtraction.md
  - knowledge/07_detection_and_inference/search_pipeline_architecture.md
  - knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md
---

# TIER_GW

`TIER`, **Trigger Inference using Extended strain Representation**, improves the
sensitivity of a gravitational-wave search by adding machine-learned information from the
strain **around** a candidate to the detection statistic.

Wadekar, Pimpalkar, Cheung, Wandelt, Berti *et al.* (2025), "Improving gravitational wave
search sensitivity with TIER", arXiv:2507.08318.

**The premise is a gap in how searches work.**
`skills/knowledge/07_detection_and_inference/search_pipeline_architecture.md` describes a
pipeline that forms its statistic from a small region of strain near the candidate. `TIER`'s
observation is that roughly `10` seconds of surrounding strain carries **complementary**
information about whether the trigger is a glitch, and that a classifier on summary
statistics of that window captures it cheaply.

`skills/knowledge/12_machine_learning/signal_duration_and_the_analysis_window.md` is the
knowledge file about the window choice, and this is a study that treats the window as the
variable rather than as a setting.

## Links

| | |
|---|---|
| Repository | https://github.com/JayWadekar/TIER_GW |
| PyPI | not on PyPI |
| Documentation | none |

## What the repository actually is

**One Jupyter notebook, `Glitches_ML.ipynb`, and a README.** Fifty-one cells. There is no
package, no module, no tests and no installer. **Treat it as the paper's appendix in
executable form.**

**The data is not public in the ordinary sense.** The README links a Zenodo record through a
**share token embedded in the URL**. Follow the link from the repository rather than from
here; this map does not reproduce the token, because a tokenized link is an access
credential rather than a citation. Expect the record to become an ordinary public DOI on
publication.

The notebook expects the files under a local `Data/O3b` directory, as
`Cands_bank_{ib}.pkl` and `inds_sorted_{ib}.pkl`, with `ib` a template-bank index, `9` in
the shipped cell.

## The features are the contribution

Per detector, `H1` then `L1`, the summary statistics are:

| Index | Feature |
|---|---|
| `0` | **Band eraser mask**, from arXiv:2405.17400 |
| `1` | Time to the nearest region excised by the LIGO pipeline, the "hole" |
| `2` | **Norm factor**, `int df |h_norm(f)|^2 / ...` |
| `3` | **PSD drift**, `< PSD_global(f) / PSD_local(f) >` |
| `4` | **Trigger list** in the surrounding window, `triglist_dim = 4` per trigger |

**None of these is the template overlap**, which is the point. They describe the *condition
of the data* around the candidate: whether the band was contaminated, how close the excised
regions are, and how far the local noise has drifted from the global estimate.

**PSD drift is the physically transparent one.** A ratio of global to local power spectral
density near one means the noise is behaving; far from one means the candidate sits in a
period the global PSD does not describe, which is exactly when a matched filter's
optimality argument in
`skills/knowledge/07_detection_and_inference/matched_filtering_optimality.md` stops
applying.

**The trigger list is variable length**, padded to `3` and sorted by descending SNR by
`triglist_pad_fn`. **That padding is a modelling choice**, and it is why the third
architecture below exists.

## Three architectures, and the progression is the lesson

| Section | Model |
|---|---|
| "Training RF with only nonlocal info" | `sklearn` `RandomForestClassifier` |
| "Training a simple MLP to see if I can replicate RF results" | `NeuralRatioEstimator`, a PyTorch MLP |
| "Training deepset network" | Deep sets over the trigger list |

**The middle one is named for what a classifier is.**
`skills/knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md`
derives that a classifier trained to separate two populations estimates their likelihood
ratio, which is what lets its output be folded into a detection statistic rather than used
as a cut. **The class in this notebook is literally `NeuralRatioEstimator`**, and its output
is used as a log-probability added to the ranking.

**The deep sets model exists because a trigger list has no order.** Padding and sorting by
SNR imposes one that is not physical. A permutation-invariant architecture with an
`empty_embedding` for absent triggers is the correct inductive bias, and
`skills/knowledge/12_machine_learning/equivariance_and_the_pose_of_the_data.md` is why that
matters: building a symmetry of the problem into the architecture is worth more than
learning it from data.

## Conventions and traps

**The train-test split avoids nearby times deliberately.** The notebook's comment says
"avoiding double counting of nearby times", with `train_iters = 4` folds. **Candidates close
in time share the same noise realisation**, so a naive random split leaks between train and
test and inflates measured sensitivity. This is the single most important methodological
detail in the notebook and it is easy to miss.

**Class weights are set, not left uniform.** Background candidates vastly outnumber
injections, and the weights compensate. A classifier's raw accuracy on this problem is
meaningless.

**Cross-validation is by fold index, `i_test`.** Results are per-fold, and one fold is not
the answer.

**The classifiers are trained per detector**, `H1` and `L1` separately, and combined
afterwards. Coincidence is handled outside the model; see
`skills/knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md`.

**`MKL_NUM_THREADS` and `OMP_NUM_THREADS` are pinned to `1` at the top.** That is deliberate,
not leftover: thread oversubscription is a real problem with `sklearn` inside a loop.

**This is a search augmentation, not a data-quality veto.** [`../iDQ/SKILL.md`](../iDQ/SKILL.md)
produces a data-quality statistic from auxiliary channels; `TIER` uses the strain itself, in
a wider window, and feeds the ranking rather than gating it. **The two are complementary and
the distinction matters when combining them**, since a statistic used twice is not
independent evidence.

**Related work by the same group is a wavelet-based network**, `WaveletNet`,
arXiv:2601.14326, which addresses the same non-Gaussian noise problem with a different
inductive bias. It is not in this repository.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `3d26efd`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read the
notebook top to bottom, since it is short, paying attention to cell `12`, which documents the
feature indices, and cell `19`, which builds the split.

A good probe: retrain the random forest with the **PSD drift feature removed** and compare
the score histograms. **That isolates how much of the gain is noise-stationarity information
rather than trigger structure**, which is the question that decides whether the method
generalises to a different observing run.
