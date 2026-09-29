---
id: detector-characterization-and-noise-subtraction
title: Glitches outnumber signals four thousand to one, and 25 Mpc of range is worth 11 percent of the sky
layer: 12_machine_learning
version: 0.1.0
maturity: provisional
primary_source: Cuoco, Cavaglia, Heng, Keitel & Messenger (2024), arXiv:2412.15046
source_equations: []
requires: []
used_by:
  - the-mlgwsc-benchmark
checks:
  - scripts/check_noise_and_duration.py
---

## Purpose

Blip glitches alone outnumber confident detections by about `4000` to 1 in one
detector, and requiring the reported `25 Mpc` range gain and `11 %` volume gain to agree
fixes a baseline range of `706 Mpc`. Detector characterization is also where machine
learning is already used in production rather than proposed.

## Glitches outnumber signals by four orders of magnitude

`CCHKM` Sec. 6.3 records that blip glitches alone occur at approximately one per
minute. Over one observing year at a `70 %` duty cycle, one detector produces

```
1 / min  x  525960 min/yr  x  0.70  =  3.7e5  blips
```

Against roughly `90` confident detections in the entire GWTC catalogue through O3, that
is a ratio of about 4000 to 1, for one glitch class in one detector.

A search is therefore a rare-event problem in which the contaminant is four orders of
magnitude more common than the target, and the contaminant is non-Gaussian, so its rate
can only be measured. This drives chi-squared signal-consistency tests, coincidence
between separated detectors, time slides for background estimation, and the
data-quality vetoes that
`skills/knowledge/07_detection_and_inference/search_pipeline_architecture.md` describes.

The same ratio is the gap between simulated and real noise in
`the_mlgwsc_benchmark.md`; a network trained on a class-balanced set has seen nothing
like it.

Checked in `scripts/check_noise_and_duration.py`: `check_the_glitch_rate_dwarfs_the_detection_rate`.

## Range gain and volume gain fix the baseline

`CCHKM` Sec. 5.4.1 reports that subtracting the `60 Hz` power line and its sidebands
with `NonSENS` during the first six months of O3 extended the high-mass binary black
hole range by `25 Mpc` and increased the observable volume by `11 %`. Requiring the two
to agree determines the baseline range, which the review does not give:

```
( (R + 25) / R )^3  =  1.11
R  =  25 / ( 1.11^(1/3) - 1 )  =  706 Mpc
```

The identity holds to `1e-15`. A `706 Mpc` range is the right order for high-mass binary black holes in O3,
so the two numbers are consistent and refer to the stated source class. The same
`25 Mpc` would be worth `95 %` at a range of `100 Mpc` and `7.7 %` at `1000 Mpc`: a range
improvement quoted without its baseline says nothing about scientific value.

Checked in `scripts/check_noise_and_duration.py`: `check_the_range_and_volume_gain_fix_the_baseline`.

## Where machine learning is used in production, and where it is not

`CCHKM` Sec. 11 separates the cases:

| Status | Application |
|---|---|
| production tool in the LVK today | noise subtraction (`DeepClean`, `NonSENS`), low-latency source classification of alerts (`k`-nearest-neighbour and random forest) |
| gearing up for production | search pipelines, parameter estimation |
| research | almost everything else, including all persistent-signal work |

The production uses are regression onto auxiliary channels and tabular classification,
not deep networks replacing matched filtering. Both are subtractive or advisory:
`DeepClean` produces a noise estimate that is filtered out and validated by whether the
sensitivity improves, and the alert classifier annotates a candidate a matched filter
already found. Neither is on the critical path of a detection claim, where the
significance-estimation objection in `the_mlgwsc_benchmark.md` applies.

## Inputs and output

Input for subtraction: the strain channel plus witness channels that monitor a noise
source. Output: an estimate of the coupled noise in the strain, to be subtracted.
A witness channel must be verified safe, meaning it cannot contain the
gravitational-wave signal itself, or the subtraction removes the signal.

## Assumptions and domain of validity

The volume cube assumes a Euclidean, uniformly populated universe, appropriate at the
distances in question and the convention in which "range" and "observable volume" are
quoted. The glitch-rate arithmetic uses the review's approximate rate for one class in
one detector; the total artefact rate across classes and detectors is higher. Duty cycle
is taken as `70 %`, representative of O3.

## Conventions

Range here is the sensitive or detection range, a volume-averaged quantity, not the
horizon distance, which is larger by about `2.26` for an optimally oriented source.
`CCHKM` denotes the review.

## Failure modes

1. **Quoting a range improvement without the baseline.** The same `25 Mpc` is worth anywhere from `8 %` to `95 %` of the volume depending on the starting range.
2. **Confusing range with horizon distance.** They differ by a factor of about `2.26`, and a volume computed from the wrong one is off by a factor of `11.5`.
3. **Subtracting with an unsafe witness channel.** If the channel senses the strain, the subtraction removes signal with the noise, and the loss is hidden because the sensitivity curve improves.
4. **Retraining a subtraction network on a segment containing a loud signal.** The same problem, arriving through the training set rather than the channel list.
5. **Assuming a glitch classifier trained on one run transfers to the next.** Glitch populations change with commissioning; `Gravity Spy` is retrained as its volunteers find new classes, and keeps "none of the above" as a class for this reason.
6. **Treating classification accuracy as sufficient.** A `99 %` classifier applied at `3.7e5` glitches per year misclassifies `3700`, forty times the detection catalogue; under this imbalance the right metric is the false alarm rate at fixed efficiency.
7. **Assuming excising a glitch is free.** It costs duty cycle or frequency coverage, which is why subtraction and reconstruction are pursued; GW170817 required glitch subtraction before its parameters could be measured.

## Boundary of this source

`CCHKM` reviews detector characterization and denoising in Secs. 5 and 6.3 and gives the
rates and the sensitivity gain quoted here. It does not give the baseline range that
makes its two numbers consistent, does not compare the glitch rate to the signal rate,
and does not discuss the accuracy metric under class imbalance; those are derived here.
It does not cover the physical coupling mechanisms of any glitch class, the calibration
of the strain channel, or Newtonian noise beyond a forward reference to third-generation
detectors.

## Source

Cuoco, E., Cavaglia, M., Heng, I. S., Keitel, D. and Messenger, C. (2024).
"Applications of machine learning in gravitational wave research with current
interferometric detectors." arXiv:2412.15046v1. Secs. 5.1, 5.2, 5.4.1, 6.3, 8.1, 11,
reporting Vajente et al. (2020), Ormiston et al. (2020), Lopez et al. (2022) and Zevin
et al. (2017). Open access. See `references/sources.md`.
