---
name: iDQ
description: >
  Low-latency statistical data quality: learns from auxiliary detector channels whether a
  moment in the strain is likely contaminated, and reports a calibrated probability. Load
  this before using a data-quality product, or before assuming an auxiliary veto is safe.
  Covers the calibration step that turns a classifier output into a usable number, the
  safety requirement that keeps a veto from removing signals, and why the training data
  are the product.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [detector_characterization, machine_learning]
package: idq
mapped_against: "iDQ at commit f66ec50, 2026-04-21, from git.ligo.org, read 2026-09-02"
repository: https://git.ligo.org/reed.essick/iDQ
repository_access: public
pypi: https://pypi.org/project/idq/
documentation: repository doc/
related: [pyomicron, gwpy, bayeswave, gstlal]
knowledge:
  - knowledge/12_machine_learning/detector_characterization_and_noise_subtraction.md
  - knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md
  - knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md
  - knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md
---

# iDQ

Essick and collaborators' `iDQ` is a low-latency statistical data quality pipeline: it
learns, from auxiliary channels that do not witness gravitational waves, whether a given
moment in the strain channel is likely to be contaminated by an instrumental artefact, and
reports that as a calibrated probability rather than a binary veto.

It illustrates the result in
`skills/knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md`: a
converged classifier reproduces the likelihood ratio, so a learned data-quality statistic is
useful where the Gaussian-noise assumption fails, which is the glitch regime.

## Links

| | |
|---|---|
| Repository | https://git.ligo.org/reed.essick/iDQ |
| PyPI | https://pypi.org/project/idq/ |
| Documentation | repository `doc/` |

## Entry point

Configured by an ini file and run through the executables in `bin/`, in streaming or batch
mode. `src/idq/cli.py` is the command surface; `stream.py` and `batch.py` are the two
modes.

## Conventions and traps

**A usable veto requires safety, not accuracy.** An auxiliary channel is safe if it does not
witness gravitational waves; a channel that does would let the pipeline learn to veto real
signals. Safety is established by hardware injections, not by classifier performance, and a
classifier trained on an unsafe channel can score well and still veto real signals.

**Calibration is a separate step and it is the product.** `calibration.py` maps a raw
classifier output onto a probability that the strain is contaminated. An uncalibrated score
is not a probability; treating it as one is the failure
`skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md` warns
about in a different setting.

**The training period defines the classifier.** The classifier learns from auxiliary channel
behaviour during a particular period. A detector configuration change invalidates the
training, so the pipeline retrains continuously, and a historical iDQ product reflects the
instrument as it was.

**Multiple classifiers ship and they are swappable.** `classifiers/` holds several. Record
which was used; disagreement between them is informative about whether a moment is
marginal.

**The output is a time series, not a segment list.** `series.py` produces a continuous
statistic. Turning it into a veto requires a downstream threshold, with a dead-time and an
efficiency attached, where the detection-threshold reasoning of layer 07 applies.

**`synthetic.py` exists for validation.** Synthetic data with known contamination checks the
pipeline's calibration; a data-quality claim without such a check is unvalidated in the same
sense as an unrun probability-probability test.

**Low latency constrains the method.** Anything requiring the full future of the data is
unavailable, which excludes some otherwise sensible approaches by design.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). In short: `classifiers/` holds the learned models,
`features.py` builds inputs from auxiliary channels, `calibration.py` turns scores into
probabilities, `series.py` produces the time series, `stream.py` and `batch.py` the two
modes, and `reports.py` and `plots.py` the monitoring.

## Falling back to exploration

This map describes commit `f66ec50`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `src/idq/calibration.py` first, then
`src/idq/features.py` for what the classifier sees.

Probe (the safety test): run on data containing hardware injections and confirm the pipeline
does not flag them. Failing it means the tool removes real signals.
