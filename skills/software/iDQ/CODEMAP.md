# iDQ: code map

**Provenance.** Mapped against iDQ at commit `f66ec50`, dated 2026-04-21, cloned from
git.ligo.org, read 2026-09-02; paths are relative to the repository root. Where the
installed code disagrees with this map, the code wins; see the `Falling back to exploration`
section of `SKILL.md`.

## Directory structure

```
src/idq/
├── __init__.py
├── classifiers/       # the learned models, swappable
├── features.py        # build classifier inputs from auxiliary channels
├── calibration.py     # scores into calibrated probabilities: THE product
├── series.py          # the output time series
├── stream.py          # low-latency streaming mode
├── batch.py           # offline mode
├── synthetic.py       # synthetic data for validation
├── factories.py       # construction from configuration
├── configparser.py    # the ini handling
├── condor.py          # cluster submission
├── names.py           # channel and product naming conventions
├── io/                # readers and writers
├── reports.py, plots.py, cli.py, utils.py, exceptions.py
└── tests/
bin/, etc/, doc/
environment.yml
```

## Module guide

### `calibration.py`: read this first
Maps a classifier's raw score onto a calibrated probability that the strain is
contaminated. Only a calibrated number can be multiplied into a likelihood.

### `features.py`
Constructs the classifier's inputs from auxiliary channel data, typically from triggers
produced by [`../pyomicron/SKILL.md`](../pyomicron/SKILL.md). This defines what the
classifier can see, so a missing feature limits the method, not the learning.

### `classifiers/`
Several swappable learned models. Because the classifier is an interchangeable component,
comparing classifiers is a diagnostic.

### `series.py`
Produces the continuous output. The product is a time series, not a veto; thresholding
is a downstream decision with dead-time and efficiency consequences.

### `stream.py` and `batch.py`
Low-latency and offline modes. The streaming constraint, that the future is unavailable,
shapes what methods are admissible.

### `synthetic.py`
Synthetic data with known contamination, for validating calibration: the analogue of an
injection campaign.

### `names.py`
Channel and product naming conventions. A data-quality product is identified by name
across many systems, and a naming mismatch is a common operational failure.

### `reports.py` and `plots.py`
Monitoring output, since this runs as a continuous service.

## Dependencies

`numpy`, `scipy`, `scikit-learn` and related learning libraries, `gwpy`, `htcondor`,
`dqsegdb2`. The repository ships an `environment.yml`.

## Where it sits

The detector-characterisation chain: [`../pyomicron/SKILL.md`](../pyomicron/SKILL.md)
produces triggers, `iDQ` turns them into a calibrated statement about the strain, and
[`../bayeswave/SKILL.md`](../bayeswave/SKILL.md) reconstructs and subtracts individual
glitches.
