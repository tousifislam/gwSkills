---
id: data-quality-vetoes-and-the-marginal-event
title: Vetoes moved GW151226 by a factor of 242 in false alarm rate and did nothing for GW150914
layer: 13_detector_characterization
version: 0.1.0
maturity: provisional
primary_source: arXiv:1710.02185
source_equations: []
requires: []
used_by: []
checks:
  - scripts/check_vetoes.py
---

## Purpose

Data-quality vetoes remove stretches of data from a search. **That sounds like
housekeeping and it is not.** This file fixes what vetoes are worth, using the one place
the collaboration published the before-and-after numbers for the same event.

## The measurement

`DQV` re-ran the `PyCBC` compact-binary search over Advanced LIGO's first observing run,
with and without data-quality vetoes, and reported the false alarm rate of the two
detections.

| event | FAR before vetoes | FAR after vetoes |
|---|---|---|
| **GW151226** | 1 in `770` years | better than 1 in `186000` years |
| **GW150914** | already extreme | **unchanged** |

**[verified]** the ratio:

```
186000 / 770  =  241.6      =  2.38 decades
```

which is the paper's "more than two orders of magnitude", and **[verified]** that it
exceeds `100`.

## The asymmetry is the result

**Vetoes did nothing for GW150914 and everything for GW151226**, and the reason is
structural rather than accidental.

A false alarm rate is set by **how often the background produces something as loud as the
candidate**. GW150914 was loud enough that essentially nothing in the background reached
it, so removing noisy data removed background that was already below it. **Cleaning data
cannot improve a significance that is already limited by the amount of data searched
rather than by the noise in it.**

GW151226 sat where the background was populated. **Removing the noisiest data removed
precisely the events it was competing with**, and its rank against the background moved by
two orders of magnitude.

**So the value of a veto is a function of the candidate, not of the data.** A veto campaign
evaluated on loud events will conclude vetoes do not matter. The same campaign evaluated at
threshold decides whether a detection is claimed.

## What this implies for reading a catalogue

**A published false alarm rate is conditional on a veto configuration**, and the
configuration is search-specific: `DQV` states the vetoes are produced per search.
**Two pipelines quoting different FARs for the same candidate may differ in their vetoes
rather than in their statistics**, and
`skills/knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md`
records that comparing FARs across pipelines is already not comparing like with like.

**The effective observing time is not the observing time.** Vetoed stretches are removed
from the analysis, so the exposure a rate is computed against is smaller than the duty
cycle suggests. See `duty_factor_and_coincident_observing_time.md`, where a second and
larger reduction happens first.

## Assumptions and domain of validity

1. **One observing run, one pipeline.** `DQV` uses `PyCBC` output as its metric in O1.
   Later runs and other pipelines are not covered by these numbers.
2. **The `186000` figure is a bound**, "less than 1 in 186000 years", set by the amount of
   background available. **The true FAR after vetoes is unmeasured and smaller**, so `242`
   is a lower bound on the improvement.
3. **Vetoes are search-specific by construction**, so the improvement does not transfer to
   a burst or continuous-wave search.
4. **The comparison holds the signal fixed and varies the background.** It says nothing
   about whether vetoes remove real signals, which is a separate question the paper
   addresses through the fraction of time removed.
5. **Removing data costs exposure**, so a veto is a trade rather than a free improvement.

## Failure modes

1. **Reading "vetoes did not change GW150914" as "vetoes do not matter".** It is the
   loudest event in the run, and the least informative test.
2. **Quoting a FAR without the veto configuration it was computed under.**
3. **Treating `242` as the improvement.** It is a lower bound, because the post-veto figure
   is itself a bound.
4. **Comparing FARs between pipelines with different vetoes.**
5. **Assuming the exposure is the observing time.** Vetoes and coincidence both reduce it.
6. **Applying one search's vetoes to another search.** They are produced per search.
7. **Reading a large improvement as evidence the detector was badly behaved.** It is
   evidence the candidate was marginal.

## Boundary of this source

This file takes the before-and-after false alarm rates and the search-specific nature of
vetoes from `DQV`. Not used: the individual data-quality flags and their instrumental
causes, the hierarchy of veto categories, the treatment of hardware injections, and the
detailed accounting of time removed.

## Source

`DQV`: The LIGO Scientific Collaboration and the Virgo Collaboration (2018). "Effects of
Data Quality Vetoes on a Search for Compact Binary Coalescences in Advanced LIGO's First
Observing Run." *Classical and Quantum Gravity* **35**, 065010. arXiv:1710.02185v4.
**Open access preprint.**

Software: `skills/software/iDQ/` produces a data-quality statistic from auxiliary
channels, and `skills/software/gwcelery/`'s `detchar.py` applies data-quality state in low
latency.
