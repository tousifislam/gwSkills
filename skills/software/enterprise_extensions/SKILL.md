---
name: enterprise_extensions
description: >
  The layer where real PTA analyses are actually written: numbered standard models, the
  alternative overlap reduction functions that test whether a correlation is Hellings-Downs,
  hypermodel model selection, and chromatic noise. Load this rather than raw enterprise when
  reproducing a published PTA result, since the model numbers people quote are defined here.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [pulsar_timing, parameter_estimation]
package: enterprise_extensions
mapped_against: "enterprise_extensions at commit 0448a5f, 2026-07-15, read 2026-09-02"
repository: https://github.com/nanograv/enterprise_extensions
repository_access: public
pypi: https://pypi.org/project/enterprise_extensions/
documentation: none
related: [enterprise, PTMCMCSampler, hasasia, gwpopulation]
knowledge:
  - knowledge/07_detection_and_inference/hellings_downs_correlation.md
  - knowledge/07_detection_and_inference/pulsar_timing_residuals_and_noise.md
  - knowledge/07_detection_and_inference/stochastic_background_detection.md
---

# enterprise_extensions

Extensions, model shortcuts and utilities for
[`../enterprise/SKILL.md`](../enterprise/SKILL.md). PTA analyses are in practice written
against this package, because assembling a full array model signal by signal is laborious
and the community has standardised on a numbered set.

## Links

| | |
|---|---|
| Repository | https://github.com/nanograv/enterprise_extensions |
| PyPI | https://pypi.org/project/enterprise_extensions/ |
| Documentation | none; `models.py` is the reference |

The README is out of date on installation. It says the package "is not yet available on
the Python Package Index" and directs you to `pip install git+https://...`. It is on PyPI,
at `3.0.3` at mapping time. Either route works.

## The numbered models are the interface

`models.py` defines the models whose numbers appear throughout the PTA literature:

| Function | Roughly |
|---|---|
| `model_singlepsr_noise` | One pulsar, noise only |
| `model_1` | Per-pulsar red noise, no common signal |
| `model_2a` | Common uncorrelated red noise, power law |
| `model_2b`, `model_2c`, `model_2d` | Common signal with dipole, monopole and further variants |
| `model_3a` | Common red noise with Hellings-Downs correlation |
| `model_3b`, `model_3c`, `model_3d` | Correlated variants |
| `model_general` | The configurable superset |
| `model_2a_drop_be` | Dropout variant, backend excluded |

The evidence claim of a PTA background detection rests on the `2a` against `3a`
comparison. `skills/knowledge/07_detection_and_inference/hellings_downs_correlation.md`
derives why: a common red process present in every pulsar, `2a`, is much weaker evidence
than a process whose inter-pulsar correlation follows the Hellings-Downs curve, `3a`. The
curve's fingerprint is the factor of two at zero separation, and nothing weaker
establishes a gravitational-wave origin. Quoting a detection from `2a` alone is the
central pitfall of the field.

`model_2b` and `model_2c` carry dipole and monopole correlations: clock errors produce a
monopole and solar-system ephemeris errors a dipole. These systematics mimic a common
signal, and the numbered models fit them explicitly.

## Conventions and traps

**`model_orfs.py`.** Tests the correlation. It holds Hellings-Downs alongside monopole,
dipole and other overlap reduction functions, so the correlation pattern can be fitted
rather than assumed.

**`hypermodel.py`.** Model selection by sampling a discrete model index alongside the
parameters, so the Bayes factor between, say, `2a` and `3a` comes out of one run. A
hypermodel Bayes factor is only as good as the chain's mixing over that index; check that
it visits both models.

**`chromatic/`.** Radio-frequency-dependent noise: dispersion measure variations and
scattering. These are the largest per-pulsar systematics in real data, and leaving them
out biases the red-noise estimate against which the common signal is measured.

**`dropout.py` and `sky_scrambles.py`.** The null tests. Dropout removes one pulsar at a
time to check that no single pulsar drives the result. Sky scrambles randomise the pulsar
positions, destroying the true angular correlation while preserving everything else, which
calibrates the significance of a Hellings-Downs recovery. A quoted correlation
significance without a scramble background is not calibrated.

**`empirical_distr.py`.** Supplies empirical proposal distributions to the sampler. PTA
posteriors are high-dimensional and badly conditioned; without these, mixing is poor and a
short chain looks converged when it is not.

**`gibbs_sampling/` and `frequentist/`.** Alternative inference routes, the latter
including optimal-statistic style estimators. The optimal cross-correlation statistic is
derived in `hellings_downs_correlation.md`.

**`blocks.py`.** The composable middle layer between raw `enterprise` signals and the
numbered models. Read it when a numbered model is nearly but not quite right.

**`timing.py`.** Timing-model parameter variation, for when the linearised
marginalisation `enterprise` performs is not enough.

**`load_feathers.py`.** Reads the fast serialised pulsar format, relevant when an array has
scores of pulsars and decades of data.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

This map describes commit `0448a5f`; where the code disagrees, the code wins. Follow the
protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read `models.py:model_2a` and
`model_3a` side by side; their difference is the difference between a common signal and a
detection.

Probe: run `model_2a` and `model_3a` on the same dataset through `hypermodel.py` and read
the Bayes factor, then repeat under `sky_scrambles.py`. The scrambled distribution is the
null, and the position of the unscrambled Bayes factor within it is the only calibrated
significance available.
