---
id: coherent-and-semicoherent-searches
title: A coherent search gains as the square root of time and costs the fifth power of it, which is why no all-sky search is coherent
layer: 07_detection_and_inference
version: 0.1.0
maturity: provisional
primary_source: riles-2206.06447
source_equations: []
requires:
  - matched-filtering-optimality
  - continuous-waves-and-the-spindown-limit
  - stochastic-background-detection
  - detection-thresholds-and-coincidence
  - search-pipeline-architecture
used_by: []
checks: scripts/check_continuous_waves.py
---

## Purpose

For a signal that lasts longer than the observation, sensitivity depends on **how** the
data are combined, not only on how much there is. This file establishes the trade that
governs every long-duration search, and shows that the two ways of combining data differ
by an exponent rather than by a constant.

## Two ways to add up a year of data

**Coherently.** Track the signal's phase across the whole observation and matched filter
against it ([[matched-filtering-optimality]]). Signal power accumulates as `T` and noise
as `sqrt(T)`, so

```
h_min  ~  sqrt( S_n / T )                coherent
```

**Semi-coherently.** Cut the data into `N` segments of length `T_seg`, filter each
coherently, and add the resulting **powers** without phase information. The summed signal
grows as `N` and the noise fluctuation as `sqrt(N)`, so

```
h_min  ~  S_n^(1/2) T_seg^(-1/2) N^(-1/4)   =   S_n^(1/2) T^(-1/4) T_seg^(-1/4)
```

**The exponent changes from `1/2` to `1/4`.** **[verified]** In practice:

| observing time | coherent gain | semi-coherent gain |
|---|---|---|
| `2` years vs `1` | `1.41` | `1.19` |
| `4` years | `2.00` | `1.41` |
| `10` years | `3.16` | `1.78` |

**To match a coherent search you need the square of the observing time.** A coherent
search of two years equals a semi-coherent one of four; a coherent four years equals
sixteen **[verified]**. Stated that way the incoherent penalty stops sounding like a
detail.

**And this is the same `T^(1/4)` that governs a stochastic background search.**
[[stochastic-background-detection]] establishes that sensitivity there grows as the fourth
root of observing time, for exactly this reason: cross-correlating without a phase model
is incoherent power summing. **Two searches that look unrelated share a statistics and
therefore share an exponent.**

## So why is any search semi-coherent

**Because the coherent one cannot be run.** Tracking the phase over `T` requires resolving
the signal in every parameter that affects it, and each resolution sharpens with `T`:

| parameter | resolution | templates |
|---|---|---|
| frequency | `1/T` | `~ T` |
| spindown `fdot` | `1/T^2` | `~ T^2` |
| sky position, from Doppler modulation | `~ c/(v f T)` per axis | `~ T^2` |

so the template count scales as

```
N_templates  ~  T^5
```

**[verified]** as the product. **Doubling the observing time multiplies the cost by `32`
and the sensitivity by `1.41`.** Going from one day to one year multiplies the template
count by `365^5 = 6.5e12` **[verified]**.

**That is the whole argument.** A fully coherent all-sky search over a year is not
expensive, it is impossible, and the semi-coherent `T^(1/4)` is not a compromise chosen
for convenience but the best available given that `T^5`. The segment length `T_seg` is the
knob: long segments are more sensitive and cost more, and every all-sky pipeline is a
choice of where to sit on that curve.

## What this implies for reading a null result

**A targeted search and an all-sky search are not comparable.** A targeted search knows
the sky position and the phase evolution from radio timing, so its template count is one
and it can be fully coherent; an all-sky search pays the `T^5` and must be semi-coherent.
**Their upper limits differ by more than their titles suggest**, and quoting an all-sky
limit against a targeted one, or vice versa, compares two different experiments.

This is the continuous-wave instance of the general point in
[[search-pipeline-architecture]]: a search's sensitivity is a property of the pipeline as
much as of the detector, so an event list or an upper limit is only meaningful with the
search attached.

## Inputs and output

Input: a total observing time, a segment length, and the parameter space to be covered.
Output: a sensitivity scaling and a template count. **Both are computable before any data
exist**, which makes this a design calculation rather than a diagnostic.

## Assumptions and domain of validity

The noise is stationary and Gaussian over the observation, which for a year-long search is
an idealisation rather than an approximation; real pipelines carry vetoes and line
removal that this scaling does not describe. The `T^5` counts three parameter families and
assumes a fixed metric on the parameter space; adding a second spindown parameter or
binary orbital parameters raises the exponent further, which is why searches for
continuous waves from accreting binaries are harder again.

## Conventions

`T` is total observing time and `T_seg` the coherent segment length, with `N = T/T_seg`.
`h_min` is the smallest detectable amplitude at fixed false-alarm and detection
probability; the constants absorbed into the scalings depend on those choices and cancel
in every ratio quoted here.

## Failure modes

1. **Expecting a semi-coherent search to improve as fast as a coherent one.** It gains
   `1.19` per doubling against `1.41`, and the gap compounds.
2. **Comparing all-sky and targeted upper limits.** Different template counts, different
   coherence, different experiments.
3. **Assuming more observing time is always the answer.** For an all-sky search the cost
   grows as `T^5` while the sensitivity grows as `T^(1/4)`, so at fixed computing budget
   the achievable sensitivity can **fall** as the observation lengthens.
4. **Treating the segment length as a free parameter.** It is set by the computing budget
   through the `T_seg^5` cost of each segment's coherent stage.
5. **Carrying the `T^5` to a targeted search.** With the sky position and phase known from
   timing, the count is one and the search is coherent.
6. **Reading `T^(1/4)` as specific to continuous waves.** It is the exponent of incoherent
   power summing and it governs stochastic background searches identically.

## Boundary of this source

`Riles` describes the pipelines and their results. **It does not derive the optimal segment
length for a given computing budget**, which is a search-design question, and it does not
treat the hierarchical multi-stage searches that follow up candidates at increasing
coherence, where the effective scaling is neither `T^(1/2)` nor `T^(1/4)`. The `T^5`
counting here is a scaling argument, not a template-bank construction; a real bank depends
on the parameter-space metric and on the chosen mismatch.

## Source

Riles, K. (2023). *Searches for Continuous-Wave Gravitational Radiation*.
*Living Reviews in Relativity* **26**, 3. arXiv:2206.06447v2.
DOI 10.1007/s41114-023-00044-3. **Open access.**

The scalings are derived here from the statistics of coherent and incoherent accumulation
and from the parameter resolutions, and are checked in
`scripts/check_continuous_waves.py`.
