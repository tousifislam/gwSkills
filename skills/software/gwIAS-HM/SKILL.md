---
name: gwIAS-HM
description: >
  The IAS search pipeline extended to higher modes by mode-by-mode filtering, which keeps
  the template bank tractable when harmonics are added. Load this before reasoning about
  higher-mode searches or reading an IAS-HM candidate list. Covers why adding harmonics
  normally loses sensitivity, the coherent score that ranks candidates, and the pipeline
  dependence of any event list.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [searches]
package: gwIAS-HM
mapped_against: "gwIAS-HM at commit d044504, 2025-08-07, read 2026-09-02"
repository: https://github.com/JayWadekar/gwIAS-HM
repository_access: public
pypi: none
documentation: repository README and Tutorial_notebooks/
related: [pycbc, gstlal, cogwheel, dot-PE, gwpy]
knowledge:
  - knowledge/07_detection_and_inference/higher_mode_searches.md
  - knowledge/07_detection_and_inference/search_pipeline_architecture.md
  - knowledge/07_detection_and_inference/matched_filtering_optimality.md
  - knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md
---

# gwIAS-HM

Wadekar and collaborators' `IAS-HM` is a compact-binary search whose template bank
includes higher modes, which almost no production search does. The README gives two
reasons: the computational cost rises sharply, and the search can lose sensitivity if the
new degrees of freedom are not added properly.

Extra template dimensions raise the number of independent trials, so the threshold rises,
and a bank that gains signal-to-noise on a few systems while raising the threshold for all
of them can be a net loss. The pipeline's answer is mode-by-mode filtering;
`skills/knowledge/07_detection_and_inference/higher_mode_searches.md` covers the physics.

The code implements arXiv:2405.17400 on mode-by-mode filtering and arXiv:2310.15233 on
higher-harmonic template banks.

## Links

| | |
|---|---|
| Repository | https://github.com/JayWadekar/gwIAS-HM |
| PyPI | not on PyPI, run from the repository |
| Documentation | repository README and `Tutorial_notebooks/` |

## Entry point

Start with the notebooks, which are numbered in pipeline order:
`1.Template_banks.ipynb`, `2.Astrophysical_prior.ipynb`,
`3.Trig_Coin_test_with_injection.ipynb`, `4.Trig_Coin_on_cluster.ipynb`,
`5.Ranking_candidates.ipynb`.

## Conventions and traps

**Event lists.** An event list is a property of a pipeline.
`skills/knowledge/07_detection_and_inference/search_pipeline_architecture.md` makes the
general point and this package is a direct instance: IAS-HM finds candidates other pipelines
do not, and the difference is the bank and the ranking rather than the data.

**Ranking statistic.** `ranking_HM.py` and `coherent_score_hm_search.py` combine the
per-detector filtering into a coherent score with an astrophysical prior. Two searches with
identical matched filters disagree on significance because they rank differently, so a
false-alarm rate is not portable between pipelines.

**Astrophysical prior.** The prior is inside the search, not applied afterwards: IAS
pipelines fold a prior over masses and spins into the ranking (notebook 2). That improves
sensitivity where the prior is right and places an assumption inside a detection claim;
state it when comparing to a pipeline that does not do it.

**Mode-by-mode filtering.** Rather than filtering against full higher-mode templates, the
pipeline filters each harmonic separately and combines, which keeps the cost bearable.
Sensitivity is won or lost in the combination step; read that part.

**Machine-learning components.** `ML_modules.py` is part of the pipeline. The caution
in `skills/knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md`
applies: a converged classifier reproduces the likelihood ratio, so a learned stage helps
where the Gaussian-noise assumption fails, which in a search means glitches, and it must be
validated on real noise rather than simulated.

**Cluster execution.** `triggering_on_cluster.py` and `download_data.py` assume a research
pipeline run on a cluster. The notebooks reproduce results on public LVK strain data.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). `Pipeline/template_bank_generator_HM.py` builds the bank,
`gw_detect_file.py` and `triggering_on_cluster.py` do the filtering, `coincidence_HM.py` the
coincidence, `coherent_score_hm_search.py` and `ranking_HM.py` the ranking, and `params.py`
and `template_bank_params_O3a_HM.py` the configuration.

## Falling back to exploration

This map describes commit `d044504`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): work the tutorial notebooks in order, then read
`ranking_HM.py`, which holds the ranking.

Probe: run notebook 3 with an injection that has strong higher modes, at a mass ratio where
the `(3,3)` amplitude is large, and compare recovery against a dominant-mode bank. The sign
of the difference tests what the mode-by-mode construction is meant to deliver.
