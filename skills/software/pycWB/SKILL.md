---
name: pycWB
description: >
  A modular Python framework for the coherent WaveBurst unmodelled burst search, wrapping
  the cWB C++ core with YAML configuration and compartmentalised modules. Load this before
  running an unmodelled search or interpreting a cWB result. Covers the C++ core that is
  still doing the work, the wavelet transform the whole method rests on, and the coherent
  network statistic that decides what counts as a signal.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [searches]
package: pycwb
mapped_against: "pycWB at commit e93feb5, 2026-09-02, from git.ligo.org, read 2026-09-02"
repository: https://git.ligo.org/yumeng.xu/pycwb
repository_access: public
pypi: https://pypi.org/project/PycWB/
documentation: repository docs and arXiv coherent WaveBurst literature
related: [bayeswave, gstlal, pycbc, gwpy]
knowledge:
  - knowledge/07_detection_and_inference/search_pipeline_architecture.md
  - knowledge/11_multimessenger/burst_sources_and_the_energy_distance_wall.md
  - knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md
  - knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md
---

# pycWB

Xu and collaborators' `pycWB` is a **modular Python framework for coherent WaveBurst**, the
unmodelled burst search. It replaces cWB's C++ driver scripts and configuration with YAML
and compartmentalised Python modules, while the algorithmic core remains C++ under
`cwb-core/`.

**Unmodelled means no template**, so this is the pipeline
`skills/ideas/data_analysis/unmodelled_discovery_space.md` is about: that file derives that
without a template the detection threshold rises as the fourth root of the number of
time-frequency cells searched, which for a long observation is `33` in signal-to-noise
ratio and `3.8e4` in volume.

## Links

| | |
|---|---|
| Repository | https://git.ligo.org/yumeng.xu/pycwb |
| PyPI | https://pypi.org/project/PycWB/ |
| Documentation | repository `docs/` |

**The canonical repository is the LIGO GitLab one.** The GitHub `ElsevierSoftwareX`
repository is the SoftwareX paper's snapshot, not the development source.

## Entry point

Configured by YAML and run through the CLI or the workflow layer.

```
pycwb run config.yaml
```

`examples/` holds working configurations, `benchmark/` performance runs.

## Conventions and traps

**The C++ core is still doing the work.** `cwb-core/` carries the wavelet transform, the
clustering and the coherent statistics. **A question about what the algorithm does is a
C++ question**; the Python is configuration, orchestration and post-production. Reading
only the Python gives a misleading picture of where the method lives.

**The method is a wavelet time-frequency decomposition, not a filter bank.** Wilson-Daubechies-Meyer
wavelets tile the time-frequency plane at multiple resolutions, and excess power is
clustered across those resolutions. **The resolution set is a configuration choice** and it
determines which signal morphologies the search is sensitive to, so a null result is a
statement about the tiling as much as about the sky.

**Coherence across the network is the discriminator.** A candidate is ranked by how
consistently the same waveform appears in every detector with the right time delays and
antenna responses. **This is what separates a signal from a glitch without a template**,
and it is why a single-detector cWB analysis is a much weaker statement, the same structural
point as in [`../bayeswave/SKILL.md`](../bayeswave/SKILL.md).

**Machine-learning modules ship and are optional physics.** `autoencoder` and `cwb_xgboost`
appear under `modules/`. Note the caution from
`skills/knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md`: a
converged classifier reproduces the likelihood ratio, so a learned ranking can only beat a
hand-built one where the assumed noise model fails. **That is a real opportunity here,
since glitches are exactly where Gaussianity fails**, and it is also why such a stage must
be validated on real noise rather than simulated.

**Two coherence implementations exist.** `coherence_native` and `coherence_root` under
`modules/` mean there is a path that depends on ROOT and one that does not. **Record which
was used**, since numerical agreement between them is a check rather than a given.

**`cwb_interop` and `cwb_conversions` exist because the old formats persist.** Comparing a
pycWB result with a historical cWB one goes through these, and a conversion is a place for
conventions to shift.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `cwb-core/` is the C++ algorithm,
`pycwb/modules/` the compartmentalised stages, `pycwb/config/` the YAML handling,
`pycwb/workflow/` and `prefect_flow/` the orchestration, and `post_production/` the results.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `e93feb5`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`examples/` for a working YAML, since the configuration is the analysis, then
`pycwb/modules/` to see the stage decomposition, then `cwb-core/` for the algorithm.

A good probe: run on a stretch of quiet data and inspect the background distribution.
**The false-alarm rate is estimated from time-shifted data**, and understanding how many
shifts produced it is understanding what a significance means.
