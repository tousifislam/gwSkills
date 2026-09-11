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
integration **without a stochastic sampler**. The likelihood over a bank of precomputed
waveforms becomes a matrix multiplication, so the posterior is obtained by weighting bank
elements rather than by exploring a space.

All interfacing with data, waveforms and sampling utilities goes through
[`cogwheel`](../cogwheel/SKILL.md), so `dot-PE` is best read as a layer on top of it rather
than as a standalone stack.

**Its failure mode is different from every other package in this tree.** A sampler fails by
not converging, which is at least detectable in principle. **A bank method fails by not
containing the answer**, and the symptom is a clean, confident, wrong posterior.

## Links

| | |
|---|---|
| Repository | https://github.com/JonathanMushkin/dot-PE |
| PyPI | not on PyPI, install from the repository |
| Documentation | repository README |

Install by cloning; the repository ships an `environment.yml` for a conda environment.
**[verified]** 2026-09-02: no `dot-pe` or `dotpe` project exists on PyPI.

## Entry point

The package is organised around building banks and then contracting them. The modules that
matter in order of use: `sample_banks_flexible.py` to construct the intrinsic bank,
`likelihood_calculating.py` for the likelihood matrices, `coherent_processing.py` and
`parallel_extrinsic.py` to handle the extrinsic parameters, and `marginalization.py` to
integrate.

## Conventions and traps

**The bank is the prior and the resolution is the accuracy floor.** A stochastic sampler
can in principle reach any point; a bank method can only return what is in the bank.
**Increasing the signal-to-noise ratio does not improve a bank-limited posterior**, it
narrows the true posterior below the bank spacing and the method silently reports the bank.
This is the coverage failure above, and it is the question to ask of any result.

**Intrinsic and extrinsic parameters are separated, and that separation is the speed.**
Intrinsic parameters, masses and spins, determine the waveform; extrinsic ones, sky
position, distance, inclination, polarization and time, act on it linearly or by known
transformations. `single_detector.py`, `coherent_processing.py` and
`parallel_extrinsic.py` implement the split. **A parameter that does not factor cleanly
breaks the method**, which is why eccentricity and precession are harder here than for a
sampler.

**`LinearFree` in `likelihood_calculating.py` is a linear-free alignment.** It removes the
time and phase degeneracy analytically rather than by sampling, which is the same
maximisation a match performs. Understand it before interpreting the returned parameters:
some are marginalized rather than sampled.

**`pick_top_values` prunes.** The method keeps the highest-likelihood bank elements, and
the threshold is a choice. **Pruning too hard turns a broad posterior into a narrow wrong
one**, and the diagnostic is whether the retained weight saturates.

**Evidence is a first-class output here, unusually.** Most compact-binary pipelines treat
the evidence as a byproduct with poor accuracy. The matrix formulation computes it
directly, which is the reason to use this package for model comparison. Note the caution in
`skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md`: an
evidence is only as good as the prior it integrates.

**`mass_prior.py` and `power_law_mass_prior.py` are explicit prior modules.** In a bank
method the prior enters through how the bank was drawn as well as through a weight, so the
prior is not fully separable from the method. Read both.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `sample_banks_flexible.py` builds banks,
`likelihood_calculating.py` computes likelihood matrices, `coherent_processing.py` and
`parallel_extrinsic.py` handle extrinsic parameters, `marginalization.py` integrates,
`thin_coherent.py` prunes, and `mp_inference.py` drives it in parallel.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `6f6739f`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`dot_pe/likelihood_calculating.py` first for the matrix formulation, then
`dot_pe/base_sampler_free_sampling.py` for the workflow. **Read
[`../cogwheel/SKILL.md`](../cogwheel/SKILL.md) alongside it**, since the data and waveform
conventions are cogwheel's.

A good probe: recover a known injection and then halve the bank resolution. **If the
posterior does not widen, the result was bank-limited rather than data-limited**, which is
the check this method needs and a sampler does not.
