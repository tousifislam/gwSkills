---
name: bayeswave
description: >
  Wavelet-based Bayesian reconstruction that separates gravitational-wave signal, glitch
  and Gaussian noise without a waveform model, using a trans-dimensional sampler over
  Morlet-Gabor wavelets. Load this before an unmodelled reconstruction, a residuals test of
  general relativity, or a glitch subtraction. Covers the trans-dimensional model that has
  no fixed parameter count, the three-way signal-glitch-noise competition, and why a
  reconstruction is not a detection.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [detector_characterization, searches, parameter_estimation]
package: BayesWaveUtils
mapped_against: "bayeswave at commit 3970a54, 2026-04-30, from git.ligo.org, read 2026-09-02"
repository: https://git.ligo.org/lscsoft/bayeswave
repository_access: public
pypi: none
documentation: https://git.ligo.org/lscsoft/bayeswave
related: [gwpy, pycbc, bilby, pyomicron, iDQ]
knowledge:
  - knowledge/12_machine_learning/detector_characterization_and_noise_subtraction.md
  - knowledge/07_detection_and_inference/search_pipeline_architecture.md
  - knowledge/09_tests_of_general_relativity/testing_strategy_and_theory_requirements.md
  - knowledge/11_multimessenger/burst_sources_and_the_energy_distance_wall.md
---

# BayesWave

Cornish and Littenberg's `BayesWave` reconstructs a signal from the data as a **sum of
Morlet-Gabor wavelets, with the number of wavelets itself a parameter**, sampled
trans-dimensionally. It fits three competing hypotheses at once: a coherent
**signal** across detectors, incoherent **glitches** in individual detectors, and
**Gaussian noise**.

**It is the model-independent counterpart to everything else in this tree.** No waveform
family, no template, no compact-binary assumption. That is what makes it the tool for the
residuals test of general relativity and for glitch subtraction, and it is why
`skills/negative_results/REGISTRY.md` records the residual test's caveat: an unmodelled
deviation degenerate with the source parameters can evade it.

## Links

| | |
|---|---|
| Repository | https://git.ligo.org/lscsoft/bayeswave |
| PyPI | not on PyPI, build from the repository |
| Documentation | https://git.ligo.org/lscsoft/bayeswave |

## Entry point

The sampler is a compiled C program; the Python package `BayesWaveUtils` provides the
pipeline and the post-processing.

```
bayeswave --ifo H1 --ifo L1 [flags]
bayeswave_post [flags]
```

`bayeswave_pipe` builds the workflow, and `bayeswave_plot` reads the output.

## Conventions and traps

**The number of wavelets is inferred, not set.** A trans-dimensional sampler moves between
models with different parameter counts, so there is no fixed dimension and no fixed
parameterisation of the answer. **The reconstruction is a posterior over waveforms**, and
quoting a single "the reconstructed waveform" is quoting a summary of a distribution.

**Signal, glitch and noise compete, and the competition is the result.** A feature is
assigned to the signal model only if it is coherent across detectors with a consistent time
delay and amplitude ratio. **A single-detector analysis cannot make that distinction**, so
a BayesWave run on one detector is a different, weaker statement than a network run.

**A reconstruction is not a detection.** The sampler will happily reconstruct noise: given
enough wavelets, a flexible basis fits anything. **This is exactly the non-completeness
trap** that
`skills/pitfalls/ringdown/good_qnm_fit_not_qnm_detection.md` derives for quasinormal modes,
in a different basis: **flexibility guarantees a good fit, so the fit quality carries no
evidence.** The evidence is in the Bayes factor between the signal and glitch models, not
in how well the reconstruction looks.

**The residuals test inherits the subtraction.** Subtracting a best-fit compact-binary
waveform and asking BayesWave whether coherent power remains is only as good as the
subtraction. `skills/ideas/fundamental_physics/strong_field_consistency_tests.md` derives
the general version: a test against a model is bounded by that model's error.

**The prior on wavelet parameters matters more than usual.** With a variable number of
components, the prior on how many and on each one's amplitude sets the Occam penalty, and
therefore the Bayes factor. **Two runs with different wavelet priors are not comparable.**

**The C sampler and the Python utilities are separate installs.** `BayesWaveUtils` alone
does not give you the sampler.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: the C sources are the sampler,
`BayesWaveUtils/bayeswave_pipe/` builds workflows,
`BayesWaveUtils/bayeswave_plot/` reads and plots output including the wavelet
representation, and `wavelet_params/` extracts the fitted wavelets.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `3970a54`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`BayesWaveUtils/bayeswave_plot/BW_Flags.py` for the option surface, and
`bayeswave_plot/wavelets.py` for how a reconstruction is represented, then the C sources
for the sampler.

A good probe: run on a stretch of data with no signal and inspect the reconstruction.
**It will produce one.** Reading the Bayes factor rather than the reconstruction is the
habit this package requires.
