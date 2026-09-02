---
id: search-pipeline-architecture
title: Matched filtering is one line of algebra; the pipeline is everything else
layer: 07_detection_and_inference
version: 0.1.0
maturity: provisional
primary_source: arXiv:1902.10341
source_equations: []
requires:
  - matched-filtering-optimality
  - detection-thresholds-and-coincidence
  - higher-mode-searches
used_by: []
checks:
  - scripts/check_pipelines.py
---

## Purpose

`matched_filtering_optimality.md` derives the optimal filter and stops. **A search
pipeline is everything after that**, and the everything-after is where sensitivity is
won and lost, and why independent groups analysing the same public data publish
different event lists. This file records the shared stage structure, the four stages
where pipelines genuinely differ, and what a machine-learning search trades away.

## The stages

`IAS` lays them out, and the structure is common to template-based searches:

1. **Template bank construction**
2. **Single-detector analysis**: preprocessing, iterative whitening, glitch detection
   and excision, **PSD drift correction**, matched filtering, trigger collection
3. **Coincidence** between detectors
4. **Refinement** on a finer parameter grid
5. **Signal-quality vetoes**
6. **Background estimation** from unphysical time delays
7. **Coherent ranking** and a `p_astro`

**Stages 2, 5, 6 and 7 are where pipelines differ.** Stage 1 and the filtering itself
are nearly interchangeable.

## Banks are split by chirp mass, and the reason is the trials factor

`IAS` Table I, five banks split at chirp masses `{5, 10, 20, 40} M_sun`:

| Bank | `M_chirp` | templates |
|---|---|---|
| BBH 0 | `< 5` | 6465 |
| BBH 1 | 5-10 | 7919 |
| BBH 2 | 10-20 | 5855 |
| BBH 3 | 20-40 | 594 |
| BBH 4 | `> 40` | 57 |
| **total** | | **20890** |

**[verified]** to sum exactly, with the low-mass bank holding **`113x`** more
templates than the high-mass one, because low-mass signals have more cycles and need
finer coverage.

**A single combined search would impose the low-mass look-elsewhere penalty on the
high-mass search.** Applying the trials-factor result of
`detection_thresholds_and_coincidence.md` **[verified]**: separating BBH 4 lowers its
threshold by **`0.77 sigma`**, while the dense bank barely notices, since it dominates
the combined count anyway. **Splitting is nearly free for the banks that lose and
worth most to the banks that would otherwise be swamped.**

## PSD drift: buying back stationarity

`IAS` corrects for **PSD drift** explicitly, warning that untreated it "systematically
pollutes the connection between the matched-filtering scores and probability."

**That is the point: without the correction a given signal-to-noise does not
correspond to a fixed false-alarm probability**, so the ranking statistic stops being
monotonic in significance. Everything in `matched_filtering_optimality.md` assumes
stationarity; this stage is what supplies it.

## Glitches, vetoes and background

**Glitches** are excised, and `IAS` conditions surrounding data to insulate good data
rather than discarding whole segments. `WP`'s **band eraser** in
`higher_mode_searches.md` goes further, excising narrow time-varying bands in
time-frequency space instead of whole time chunks. **Discarded time is lost
sensitivity, so the trend is toward surgical excision.**

**Background** comes from **time slides**: triggers combined at unphysical delays,
where no astrophysical signal can be coincident. **[verified]**: the number of
independent slides and the livetime both grow with observation time, so the smallest
measurable false-alarm rate falls as **`T^-2`**, not `T^-1`.

## Incoherent then coherent

`IAS` collects coincidences on a combined **incoherent** score, then computes a
**coherent** score adding "the phase, amplitude, relative sensitivity and arrival time
differences between the detectors."

**The two stages are a cost decision**: the incoherent score is cheap triage, the
coherent one expensive and applied only to survivors. **A coherent statistic uses
strictly more information** - **[verified]** as the `2N - 1` versus `N` observable
count, which is the same counting that appears in
`detection_thresholds_and_coincidence.md`.

## What GstLAL optimizes instead

`GST` is the LVK production framework, driven by **streaming and low latency** for
electromagnetic follow-up: Gstreamer buffers `<~ 1 s`, `O(1000)` fault-tolerant
microservices, and **`~2 million` templates**.

**[verified]**: `96x` more templates than `IAS`, costing only **`0.55 sigma`** in
threshold. **A hundred-fold larger bank is affordable; its cost is compute, not
significance.** The difference in target space, not efficiency, explains the count:
neutron-star masses need the fine spacing that the table above shows.

**Latency and sensitivity are different objectives**, and a pipeline optimized for one
should not be judged by the other.

## What a machine-learning search trades

`ARES` is a ResNet-based deep search reporting new candidate events in O3 data and
exceeding traditional pipelines in event count **within its training range**.

**That qualifier is the content.** Its effective range is component masses
`7-50 M_sun` and chirp masses `10-40 M_sun`, and **[verified]** these are two
independent constraints, not nested: a system can satisfy one and violate the other,
so both must be checked. **Outside the training distribution there is no guarantee at
all**, whereas a matched-filter bank's coverage is a computable effectualness.

`ARES` estimates significance by **injections into real O3 data** rather than a
Gaussian tail, and reports false-alarm rates as low as one per month. **[verified]**
that a monthly rate is a weaker bar than the one-per-year threshold of
`detection_thresholds_and_coincidence.md`, which is why such events are reported as
candidates.

**The trade: speed and in-distribution sensitivity, against an undefined
out-of-distribution response.**

## Why independent pipelines matter

`IAS` reported **GW151216** from public O1 data that collaboration pipelines had not.
Its astrophysical significance has been debated in the literature and nothing here
depends on resolving that. **The point is that independent implementation choices at
every stage produce different candidate lists from identical data**, which is the
sampler-comparison lesson of `posterior_sampling_and_calibration.md` one level up:
**a single pipeline's null result is not a non-detection.**

## Conventions

Template counts are quoted for the target parameter spaces of the respective papers
and are not comparable across pipelines without them. Thresholds are computed at a
fixed 1 kHz sampling rate and one-year observation, as in
`detection_thresholds_and_coincidence.md`.

## What the machine-learning alternatives measure against

The first mock data challenge put learned searches beside `PyCBC` on the same data.
**On Gaussian noise they reached `95 %` of its sensitive distance; on real O3 noise
`PyCBC` led by a factor of `1.4`, which is a factor of `2.7` in detectable volume.**
The gap is not the ranking statistic, which a converged classifier reproduces exactly,
but everything in this file that surrounds it. See
`skills/knowledge/12_machine_learning/the_mlgwsc_benchmark.md`.

## Failure modes

1. **Treating one pipeline's event list as the event list.** Independent pipelines
   disagree on marginal candidates by construction.
2. **Comparing false-alarm rates across pipelines as the same quantity.** They come
   from different backgrounds and different ranking statistics.
3. **Quoting a machine-learning pipeline's sensitivity outside its training range.**
4. **Assuming a fixed signal-to-noise threshold means fixed significance.** PSD drift
   breaks that mapping unless corrected.
5. **Comparing template counts without target spaces.** `2e6` and `20890` cover
   different regions.
6. **Reading a time-slide background as unlimited.** The slide count bounds the
   smallest measurable false-alarm rate.
7. **Judging a low-latency pipeline by offline sensitivity.**
8. **Assuming coincidence alone establishes significance.** Vetoes and the coherent
   score do substantial work afterwards.

## Boundary of this source

`IAS` is explicitly "a bird's eye view"; its derivations live in companion papers not
used here. **No comparative sensitivity numbers appear in this file**: that would
require matched injection sets, consistent significance definitions and the same data,
none of which is reproduced. Also outside: signal-consistency statistics, `p_astro`
construction and its assumed rate, injection campaigns and sensitive volumes, PyCBC
and MBTA, and low-latency alert infrastructure beyond `GST`'s architectural summary.

## Source

`IAS`: Venumadhav, T., Zackay, B., Roulet, J., Dai, L. and Zaldarriaga, M. (2019).
*Phys. Rev. D* **100**, 023011. arXiv:1902.10341v2. **Open access.**

`GST`: Cannon, K., Caudill, S., Chan, C., Cousins, B., Creighton, J. D. E. *et al.*
(2021). "GstLAL: A software framework for gravitational wave discovery."
*SoftwareX* **14**, 100680. arXiv:2010.05082v1. **Open access.**

`ARES`: Koloniari, A. E., Koursoumpa, E. C., Nousi, P., Lampropoulos, P., Passalis, N.
*et al.* (2025). "New Gravitational Wave Discoveries Enabled by Machine Learning."
*Mach. Learn.: Sci. Technol.* arXiv:2407.07820v1. **Open access.**
