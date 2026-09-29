---
name: pesummary
description: >
  The bridge from a finished parameter-estimation run to a result anyone can read: one file
  format for every sampler's output, parameter conversions, posterior comparison including
  Jensen-Shannon divergence, and the summary pages LVK publishes. Load this before comparing
  two posteriors, and know that its JS statistic has a ceiling of 0.69 nats.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [parameter_estimation]
package: pesummary
mapped_against: "pesummary at commit 3bc32e9, 2026-07-07, read 2026-09-02"
repository: https://git.ligo.org/lscsoft/pesummary
repository_access: public
pypi: https://pypi.org/project/pesummary/
documentation: https://lscsoft.docs.ligo.org/pesummary
related: [bilby, dynesty, nessai, pycbc, RIFT, ligo-gracedb, gwosc, gwpopulation]
knowledge:
  - knowledge/12_machine_learning/neural_posterior_estimation_and_js_divergence.md
  - knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md
  - knowledge/07_detection_and_inference/hierarchical_population_inference.md
  - knowledge/11_multimessenger/what_emits_light_and_what_does_not.md
---

# pesummary

The postprocessing layer of gravitational-wave parameter estimation. It reads any sampler's
output into one format, converts between parameterisations, compares posteriors, and
generates the summary pages the LVK publishes with each event.

[`../bilby/SKILL.md`](../bilby/SKILL.md), [`../RIFT/SKILL.md`](../RIFT/SKILL.md) and
[`../pycbc/SKILL.md`](../pycbc/SKILL.md) all write different files; `pesummary` reads them
into the same object, which makes cross-pipeline comparison possible.

## Links

| | |
|---|---|
| Repository | https://git.ligo.org/lscsoft/pesummary |
| PyPI | https://pypi.org/project/pesummary/ |
| Documentation | https://lscsoft.docs.ligo.org/pesummary |

## The Jensen-Shannon divergence has a ceiling

`summaryjscompare` computes the Jensen-Shannon divergence between posteriors, the standard
statistic for asking whether two analyses of the same event agree.

`skills/knowledge/12_machine_learning/neural_posterior_estimation_and_js_divergence.md`
fixes the scale at both ends; read it before quoting one:

```
JS(p, q)  <=  log 2  =  0.6931 nats        with equality for disjoint support
```

A Jensen-Shannon divergence larger than `log 2` is impossible in nats, and the knowledge file
records a published paper quoting values of order a few. Check the units before comparing to
a threshold: the ceiling is `0.693` in nats and `1` in bits.

The same file gives the floor, the sampling-noise level below which a difference is not
resolvable. Read a JS divergence against both ends, not against zero.

## Conventions and traps

**Conversions.** `gw/conversions/` derives the parameters a sampler did not sample: component
masses from chirp mass and mass ratio, effective spins, source-frame masses from
detector-frame. Source-frame masses require a cosmology, `gw/cosmology.py`, so a source-frame
mass posterior is conditional on a cosmological model the sampler never saw.

**Reweighting.** `reweight.py` exists in both `core/` and `gw/` and changes the prior.
Posterior samples carry the prior they were sampled under. Comparing two analyses that used
different priors without reweighting compares priors as much as likelihoods, and
`skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md` records
why this matters most in population work, where the sampling prior must be divided out.

**Editing.** `summarymodify` edits a results file, so a `pesummary` file is not automatically
a faithful record of the run that produced it. Check provenance in the metadata.

**`summarypages`.** The headline command produces the full webpage, plots and comparison for
one or many results files. `summarypageslw` is the lightweight form.

**Classification.** `gw/classification.py` and `summaryclassification` produce `HasNS` and
similar, the same quantities [`../gwcelery/SKILL.md`](../gwcelery/SKILL.md) computes in low
latency. The low-latency and offline values differ, and
`skills/knowledge/11_multimessenger/what_emits_light_and_what_does_not.md` derives how
sensitive they are to the tidal-radius coefficient.

**Combining against mixing.** `summarycombine` merges results files;
`summarycombine_posteriors` mixes posteriors. Mixing posteriors from different waveform
models is a model-averaging choice and must be stated. The mixture's variance is the weighted
mean of the input variances plus the variance of their means, so part of its width is the
disagreement between models, which is systematic rather than statistical.

**Reproducibility.** `summarypipe` reconstructs the configuration from a run directory, which
makes a result reproducible after the fact.

**Public results.** `gw/fetch.py` and `core/fetch.py` download them, so posteriors from
[`../gwosc/SKILL.md`](../gwosc/SKILL.md) can be pulled directly.

**Review.** `summaryreview` and `summarytest` support the LVK review process; the package's
primary user is a collaboration workflow.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

This map describes commit `3bc32e9`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `pesummary/cli/` to see the command surface,
then `gw/conversions/`, where physics assumptions enter postprocessing.

A good probe: take one results file, convert to source-frame masses under two cosmologies,
and compare. The shift is the cosmology's contribution to a number usually quoted as a
measurement.
