---
name: cwinpy
description: >
  Pitkin's Bayesian inference for continuous waves from known pulsars: heterodyne the data
  to the expected phase, then sample the amplitude and orientation, with a hierarchical layer
  for populations. Load this for targeted pulsar searches, which are the case where the
  spindown limit is a real threshold rather than a formality, and note that it is built on
  bilby.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [continuous_waves, parameter_estimation]
package: cwinpy
mapped_against: "cwinpy at commit 2cbb5be, 2026-06-13, read 2026-09-02"
repository: https://github.com/cwinpy/cwinpy
repository_access: public
pypi: https://pypi.org/project/cwinpy/
documentation: https://cwinpy.readthedocs.io
related: [PyFstat, soapcw, bilby, bilby_pipe, gwpy, lalsuite, gwpopulation]
knowledge:
  - knowledge/07_detection_and_inference/continuous_waves_and_the_spindown_limit.md
  - knowledge/07_detection_and_inference/coherent_and_semicoherent_searches.md
  - knowledge/07_detection_and_inference/hierarchical_population_inference.md
  - knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md
---

# cwinpy

`CWInPy`, CW Inference in Python, performs Bayesian inference on continuous
gravitational-wave signals from pulsars whose parameters are already known from radio or
X-ray timing. JOSS `10.21105/joss.04568`.

`skills/knowledge/07_detection_and_inference/continuous_waves_and_the_spindown_limit.md`
establishes that a continuous-wave upper limit says nothing until it beats the spindown
limit, the strain the pulsar could emit if all of its observed rotational energy loss went
into gravitational waves. For a targeted search that limit is computable in advance,
because the pulsar's frequency and spindown are measured, so it can be printed before
running.

## Links

| | |
|---|---|
| Repository | https://github.com/cwinpy/cwinpy |
| PyPI | https://pypi.org/project/cwinpy/ |
| Documentation | https://cwinpy.readthedocs.io |

## The two stages, and why they are separate

| Stage | Module | Does |
|---|---|---|
| Heterodyne | `cwinpy/heterodyne/` | Multiply the strain by the expected phase evolution and downsample hard |
| Inference | `cwinpy/pe/` | Sample the amplitude, inclination, polarisation and phase |

The pulsar's phase model, from the `.par` file, demodulates the signal to near-DC, after
which the data can be downsampled by a large factor. This is a fully coherent operation
over the whole observation, affordable only because the sky position and frequency
evolution are known and need no search. `coherent_and_semicoherent_searches.md` derives
why that is not an option for an all-sky search.

`fastheterodyne.pyx` is Cython because this stage touches every strain sample.

`cwinpy/knope/` runs both stages end to end, named for the older `lalpulsar_knope` pipeline.

## Conventions and traps

**`.par` file.** It is the model, and its uncertainties matter. `parfile.py` reads
TEMPO-style pulsar parameter files. A slightly wrong phase model destroys coherence
abruptly, because the heterodyne assumes the phase to high accuracy over a year.

**`knope/skyshift.py`.** Builds a background. Shifting the assumed sky position off the
pulsar produces a null dataset with the same noise properties, which gives a background
distribution when there is only one true target. It is the continuous-wave analogue of
time slides and the way to calibrate a significance.

**`bilby`.** Built on `bilby`. Samplers, priors and the result object come from there, so
[`../bilby/SKILL.md`](../bilby/SKILL.md) governs the sampling behaviour and
`skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md` applies
unchanged.

**`pe/roq.py`.** Reduced-order quadrature for the CW likelihood, the acceleration
`skills/knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md`
derives for compact binaries.

**`hierarchical.py`.** A population layer for the ensemble of pulsars.
`skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md` applies,
with the same selection-function caution: the targetable pulsars are the ones that were
timed, which is not a random sample of the population.

**Ellipticity.** The measurable is `h0`, but the astrophysical statement is usually the
neutron star's mass quadrupole. Converting requires the moment of inertia, which is
assumed, conventionally `1e38 kg m^2`, and is uncertain at the tens of percent level. An
ellipticity upper limit inherits that assumption.

**`condor/`.** The intended scale is a cluster, one job per pulsar across hundreds of
targets; `pe_pipeline` builds the DAG.

**`pe/webpage.py` and `summary.py`.** Produce results pages, the format in which large
targeted searches are reported.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

This map describes commit `2cbb5be`; where the code disagrees, the code wins. Follow the
protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read `heterodyne/heterodyne.py`
first, then `pe/likelihood.py`.

Probe: run the pipeline on one pulsar and print the recovered upper limit as a ratio to
that pulsar's spindown limit. A ratio above one is not a constraint on the star, and the
result should be reported that way.
