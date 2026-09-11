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

Essick and collaborators' `iDQ` is a **low-latency statistical data quality pipeline**: it
learns, from auxiliary channels that do not witness gravitational waves, whether a given
moment in the strain channel is likely to be contaminated by an instrumental artefact, and
reports that as a calibrated probability rather than a binary veto.

**It is the clearest example in this tree of the result in
`skills/knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md`**:
a converged classifier reproduces the likelihood ratio, so the value of a learned
data-quality statistic is precisely that it operates where the Gaussian-noise assumption
fails. Glitches are that regime.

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

**Safety is the requirement that makes a veto usable, and it is not accuracy.** An
auxiliary channel is **safe** if it does not witness gravitational waves. A channel that
does would let the pipeline learn to veto real signals. **Safety is established by hardware
injections, not by classifier performance**, and a classifier trained on an unsafe channel
can be excellent and catastrophic at once.

**Calibration is a separate step and it is the product.** `calibration.py` maps a raw
classifier output onto a probability that the strain is contaminated. **An uncalibrated
score is not a probability**, and using one as if it were is the failure that
`skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md`
warns about in a different setting.

**The training data are the product.** The classifier learns from the auxiliary channel
behaviour during a particular period. **A detector configuration change invalidates the
training**, and the pipeline retrains continuously for that reason. A historical iDQ
product reflects the instrument as it was.

**Multiple classifiers ship and they are swappable.** `classifiers/` holds several. A
result should record which was used, and disagreement between them is informative about
whether a moment is genuinely marginal.

**The output is a time series, not a segment list.** `series.py` produces a continuous
statistic. **Turning it into a veto requires a threshold, and that threshold is a
downstream choice** with a dead-time and an efficiency attached, which is where the
detection-threshold reasoning of layer 07 applies.

**`synthetic.py` exists for validation.** Synthetic data with known contamination is how
the pipeline's calibration is checked, and a data-quality claim without such a check is
unvalidated in the same sense as an unrun probability-probability test.

**Low latency constrains the method.** Anything requiring the full future of the data is
unavailable, which excludes some otherwise sensible approaches and is a design constraint
rather than an oversight.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `classifiers/` holds the learned models,
`features.py` builds inputs from auxiliary channels, `calibration.py` turns scores into
probabilities, `series.py` produces the time series, `stream.py` and `batch.py` the two
modes, and `reports.py` and `plots.py` the monitoring.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `f66ec50`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`src/idq/calibration.py` first, because calibration is what makes the output meaningful,
then `src/idq/features.py` for what the classifier actually sees.

A good probe: run on data containing hardware injections and confirm the pipeline does
**not** flag them. **That is the safety test**, and it is the one that matters most,
because failing it means the tool removes the signals it exists to protect.
