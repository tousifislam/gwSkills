---
name: dot-PE
description: >
  Sampler-free parameter estimation and evidence integration by matrix multiplication over
  precomputed intrinsic and extrinsic banks, built on cogwheel. Load this when a stochastic
  sampler is the bottleneck, or when an evidence rather than a posterior is the goal.
  Covers the bank resolution that sets the accuracy floor, the separation of intrinsic from
  extrinsic that makes it fast, and why its failure mode is coverage rather than
  convergence.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [parameter_estimation]
package: dot_pe
mapped_against: "dot-PE at commit 6f6739f, 2026-07-19, read 2026-09-02"
repository: https://github.com/JonathanMushkin/dot-PE
repository_access: public
pypi: none
documentation: repository README
related: [cogwheel, bilby, jim, pycbc, lalsuite]
knowledge:
  - knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md
  - knowledge/07_detection_and_inference/degeneracy_removing_coordinates_and_folding.md
  - knowledge/07_detection_and_inference/matched_filtering_optimality.md
  - knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md
---

# dot-PE

Mushkin, Roulet and collaborators' `dot-PE` performs parameter estimation and evidence
integration without a stochastic sampler. The likelihood over a bank of precomputed
waveforms becomes a matrix multiplication, so the posterior is obtained by weighting bank
elements rather than by exploring a space.

All interfacing with data, waveforms and sampling utilities goes through
[`cogwheel`](../cogwheel/SKILL.md), so `dot-PE` is a layer on top of it rather than a
standalone stack.

A sampler fails by not converging, which is detectable in principle. A bank method fails
by not containing the answer, and the symptom is a clean, confident, wrong posterior.

## Links

| | |
|---|---|
| Repository | https://github.com/JonathanMushkin/dot-PE |
| PyPI | not on PyPI, install from the repository |
| Documentation | repository README |

Install by cloning; the repository ships an `environment.yml` for a conda environment.
On 2026-09-02 no `dot-pe` or `dotpe` project existed on PyPI.

## Entry point

The package builds banks and then contracts them. Modules in order of use:
`sample_banks_flexible.py` to construct the intrinsic bank, `likelihood_calculating.py`
for the likelihood matrices, `coherent_processing.py` and `parallel_extrinsic.py` for the
extrinsic parameters, and `marginalization.py` to integrate.

## Conventions and traps

**Bank resolution.** The bank is the prior and its resolution is the accuracy floor. A
stochastic sampler can in principle reach any point; a bank method can only return what is
in the bank. Increasing the signal-to-noise ratio does not improve a bank-limited
posterior: it narrows the true posterior below the bank spacing and the method reports the
bank, with no warning raised.

**Intrinsic and extrinsic split.** The speed comes from separating them. Intrinsic
parameters, masses and spins, determine the waveform; extrinsic ones, sky position,
distance, inclination, polarization and time, act on it linearly or by known
transformations. `single_detector.py`, `coherent_processing.py` and
`parallel_extrinsic.py` implement the split. A parameter that does not factor cleanly
breaks the method, which is why eccentricity and precession are harder here than for a
sampler.

**`LinearFree`.** In `likelihood_calculating.py`, a linear-free alignment that removes the
time and phase degeneracy analytically rather than by sampling, the same maximisation a
match performs. Some returned parameters are marginalized rather than sampled.

**`pick_top_values`.** Prunes to the highest-likelihood bank elements, with a
user-chosen threshold. Pruning too hard turns a broad posterior into a narrow wrong one;
the diagnostic is whether the retained weight saturates.

**Evidence.** Most compact-binary pipelines treat the evidence as a byproduct with poor
accuracy. The matrix formulation computes it directly, which makes this package suited to
model comparison. The caution in
`skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md`
applies: an evidence is only as good as the prior it integrates.

**`mass_prior.py` and `power_law_mass_prior.py`.** Explicit prior modules. In a bank
method the prior also enters through how the bank was drawn, so it is not fully separable
from the method. Read both.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). In short: `sample_banks_flexible.py` builds banks,
`likelihood_calculating.py` computes likelihood matrices, `coherent_processing.py` and
`parallel_extrinsic.py` handle extrinsic parameters, `marginalization.py` integrates,
`thin_coherent.py` prunes, and `mp_inference.py` drives it in parallel.

## Falling back to exploration

This map describes commit `6f6739f`; where the code disagrees, the code wins. Follow the
protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`dot_pe/likelihood_calculating.py` first for the matrix formulation, then
`dot_pe/base_sampler_free_sampling.py` for the workflow. Read
[`../cogwheel/SKILL.md`](../cogwheel/SKILL.md) alongside it, since the data and waveform
conventions are cogwheel's.

Probe: recover a known injection and then halve the bank resolution. If the posterior does
not widen, the result was bank-limited rather than data-limited.
