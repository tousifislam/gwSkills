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
[`../enterprise/SKILL.md`](../enterprise/SKILL.md). **In practice this is the package PTA
analyses are written against**, because assembling a full array model signal by signal is
laborious and the community has standardised on a numbered set.

## Links

| | |
|---|---|
| Repository | https://github.com/nanograv/enterprise_extensions |
| PyPI | https://pypi.org/project/enterprise_extensions/ |
| Documentation | none; `models.py` is the reference |

**The README is out of date on installation.** It says the package "is not yet available on
the Python Package Index" and directs you to `pip install git+https://...`. **It is on PyPI**,
at `3.0.3` when this map was made. Either route works; the README is simply stale.

## The numbered models are the interface

`models.py` defines the models whose numbers appear throughout the PTA literature:

| Function | Roughly |
|---|---|
| `model_singlepsr_noise` | One pulsar, noise only |
| `model_1` | Per-pulsar red noise, no common signal |
| `model_2a` | **Common uncorrelated red noise**, power law |
| `model_2b`, `model_2c`, `model_2d` | Common signal with dipole, monopole and further variants |
| `model_3a` | **Common red noise with Hellings-Downs correlation** |
| `model_3b`, `model_3c`, `model_3d` | Correlated variants |
| `model_general` | The configurable superset |
| `model_2a_drop_be` | Dropout variant, backend excluded |

**The `2a` against `3a` comparison is the entire evidence claim of a PTA background
detection.** `skills/knowledge/07_detection_and_inference/hellings_downs_correlation.md`
derives why: a common red process present in every pulsar, `2a`, is much weaker evidence
than a process whose **inter-pulsar correlation follows the Hellings-Downs curve**, `3a`.
The curve's fingerprint is the factor of two at zero separation, and nothing weaker
establishes a gravitational-wave origin. **Quoting a detection from `2a` alone is the
central pitfall of the field, and these two function names are where it lives in code.**

`model_2b` and `model_2c` carry dipole and monopole correlations, which matter because
**clock errors produce a monopole and solar-system ephemeris errors a dipole**. Those are
the systematics that mimic a common signal, and the numbered models exist to fit them
explicitly rather than hope they are absent.

## Conventions and traps

**`model_orfs.py` is the file that tests the correlation.** It holds Hellings-Downs
alongside monopole, dipole and other overlap reduction functions. **Fitting the correlation
pattern rather than assuming it is the honest analysis**, and this is where the alternatives
come from.

**`hypermodel.py` is model selection by sampling.** It samples a discrete model index
alongside the parameters, so the Bayes factor between, say, `2a` and `3a` comes out of one
run. **A hypermodel Bayes factor is only as good as the chain's mixing over that index**;
check that it visits both models.

**`chromatic/` is radio-frequency-dependent noise**, dispersion measure variations and
scattering. **These are the largest per-pulsar systematics in real data**, they are not
gravitational-wave signal, and leaving them out biases the red-noise estimate against which
the common signal is measured.

**`dropout.py` and `sky_scrambles.py` are the null tests.** Dropout removes one pulsar at a
time to check that no single pulsar drives the result. **Sky scrambles randomise the pulsar
positions**, destroying the true angular correlation while preserving everything else, which
is how the significance of a Hellings-Downs recovery is calibrated. **A quoted correlation
significance without a scramble background is not calibrated.**

**`empirical_distr.py` supplies empirical proposal distributions to the sampler.** PTA
posteriors are high-dimensional and badly conditioned, and the community's chains rely on
these. Without them mixing is poor, and a short chain looks converged when it is not.

**`gibbs_sampling/` and `frequentist/` are alternative inference routes**, the latter
including optimal-statistic style estimators. The optimal cross-correlation statistic is
derived in `hellings_downs_correlation.md`.

**`blocks.py` is the composable middle layer**, between raw `enterprise` signals and the
numbered models. Read it when a numbered model is nearly but not quite right.

**`timing.py` handles timing-model parameter variation**, for when the linearised
marginalisation `enterprise` performs is not enough.

**`load_feathers.py` reads the fast serialised pulsar format**, which matters when an array
has scores of pulsars and decades of data.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `0448a5f`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`models.py:model_2a` and `model_3a` side by side, because the difference between those two
function bodies is the difference between a common signal and a detection.

A good probe: run `model_2a` and `model_3a` on the same dataset through `hypermodel.py` and
look at the Bayes factor, then repeat under `sky_scrambles.py`. **The scrambled distribution
is the null**, and where your unscrambled Bayes factor sits within it is the only calibrated
significance available.
