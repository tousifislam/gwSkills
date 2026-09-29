# gwIAS-HM: code map

**Provenance.** Mapped against gwIAS-HM at commit d044504, dated 2025-08-07, read 2026-09-02. Paths are relative to the repository root. Where the installed code disagrees with this map, the code wins; see the `Falling back to exploration` section of `SKILL.md`.

## Directory structure

```
Pipeline/
├── template_bank_generator_HM.py    # build the higher-mode bank
├── template_bank_params_O3a_HM.py   # the bank configuration actually used
├── params.py                        # pipeline configuration
├── gw_detect_file.py                # filtering
├── triggering_on_cluster.py         # the cluster driver
├── coincidence_HM.py                # coincidence across detectors
├── coherent_score_hm_search.py      # the coherent score
├── coherent_score_mz_fast.py        # a fast variant
├── ranking_HM.py                    # THE RANKING: where significance is decided
├── ML_modules.py                    # machine-learning components
├── download_data.py, readligo.py    # public LVK strain
└── utils.py, python_utils.py
Tutorial_notebooks/
├── 1.Template_banks.ipynb
├── 2.Astrophysical_prior.ipynb
├── 3.Trig_Coin_test_with_injection.ipynb
├── 4.Trig_Coin_on_cluster.ipynb
└── 5.Ranking_candidates.ipynb
```

## Module guide

### `Tutorial_notebooks/`: the pipeline, in order
The sequence is bank, prior, trigger and coincidence on an injection, the same on a
cluster, then ranking. In this script-driven pipeline the notebooks are the documentation.

### `template_bank_generator_HM.py`
Builds the bank with higher modes. Per the README, adding harmonics raises cost and can
lose sensitivity if the degrees of freedom are not added properly, because more template
dimensions means more independent trials and a higher threshold.
`skills/knowledge/07_detection_and_inference/higher_mode_searches.md` covers it.

### `ranking_HM.py` and `coherent_score_hm_search.py`
The coherent score and the ranking statistic. Significance comes from here, not from the
matched-filter signal-to-noise ratio, which is why two pipelines with identical filters
disagree on false-alarm rates.

### `2.Astrophysical_prior.ipynb` and the prior
IAS pipelines fold a prior over masses and spins into the ranking. That improves
sensitivity where the prior is right and places an assumption inside a detection claim.

### `ML_modules.py`
Learned components. `skills/knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md`
establishes that a converged classifier reproduces the likelihood ratio, so the gain has to
come from where Gaussianity fails, which in a search means glitches, and validation must be
on real noise.

## Dependencies

`numpy`, `scipy`, `h5py`, `lalsuite`, `matplotlib`, and cluster tooling. Public LVK strain
is fetched by `download_data.py`.

## Papers

This is the code behind arXiv:2405.17400 on mode-by-mode filtering and arXiv:2310.15233 on
higher-harmonic template banks.
