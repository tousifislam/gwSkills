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

Detector characterization is the part of gravitational-wave analysis with no
counterpart in the physics literature and no home in the other layers of this
repository. It is also, by a wide margin, where machine learning is *already* used in
production rather than proposed. **This file establishes the two numbers that explain
why: how badly noise artefacts outnumber signals, and how much a small sensitivity
gain is worth.**

## Glitches outnumber signals by four orders of magnitude

`CCHKM` Sec. 6.3 records that blip glitches alone occur at approximately **one per
minute**. Over one observing year at a `70 %` duty cycle, one detector produces

```
1 / min  x  525960 min/yr  x  0.70  =  3.7e5  blips
```

**[verified]**. Against roughly `90` confident detections in the entire GWTC catalogue
through O3, that is a ratio of about **4000 to 1**, for one glitch class in one
detector.

**This is the quantitative statement of why detection is hard**, and it reframes the
problem. A search is not a signal-versus-noise discrimination at a few sigma. It is a
rare-event problem in which the contaminant is four orders of magnitude more common
than the target, and the contaminant is not Gaussian, so its rate cannot be calculated,
only measured. Every downstream design choice follows: chi-squared signal-consistency
tests, coincidence between separated detectors, time slides for background estimation,
and the data-quality vetoes that
`skills/knowledge/07_detection_and_inference/search_pipeline_architecture.md` describes.

It is also why the machine-learning results in
`the_mlgwsc_benchmark.md` come out the way they do. **The gap between simulated and real
noise is this ratio**, and a network trained on a class-balanced set has seen nothing
like it.

## Twenty-five megaparsecs is worth eleven percent, and that fixes the baseline

`CCHKM` Sec. 5.4.1 reports that subtracting the `60 Hz` power line and its sidebands
with `NonSENS` during the first six months of O3 extended the high-mass binary black
hole range by `25 Mpc` and increased the observable volume by `11 %`. **Those are two
statements of one fact, and requiring them to be consistent determines the baseline
range**, which the review does not give:

```
( (R + 25) / R )^3  =  1.11
R  =  25 / ( 1.11^(1/3) - 1 )  =  706 Mpc
```

**[verified]** to `1e-15`. A `706 Mpc` range is the right order for high-mass binary
black holes in O3, so the two numbers are mutually consistent and refer to the source
class the review says they do. **The check is worth doing because the same `25 Mpc`
would be worth `95 %` at a range of `100 Mpc` and `7.7 %` at `1000 Mpc`** **[verified]**:
a range improvement quoted without its baseline carries no information about scientific
value.

## Where machine learning is used in production, and where it is not

`CCHKM` Sec. 11 is explicit about the distinction, and it is the most useful sentence in
the review:

| Status | Application |
|---|---|
| **production tool in the LVK today** | noise subtraction (`DeepClean`, `NonSENS`), low-latency source classification of alerts (`k`-nearest-neighbour and random forest) |
| gearing up for production | search pipelines, parameter estimation |
| research | almost everything else, including all persistent-signal work |

**Two things follow.** The production uses are not the glamorous ones: they are
regression onto auxiliary channels and tabular classification, not deep networks
replacing matched filtering. And the reason they reached production is that both are
**subtractive or advisory**: `DeepClean` produces a noise estimate that is filtered out
and can be validated by whether the sensitivity improves, and the alert classifier
annotates a candidate that a matched filter already found. Neither is on the critical
path of a detection claim, which is where the significance-estimation objection in
`the_mlgwsc_benchmark.md` bites.

## Inputs and output

Input for subtraction: the strain channel plus witness channels that monitor a noise
source. Output: an estimate of the coupled noise in the strain, to be subtracted.
**A witness channel must be verified safe**, meaning it cannot contain the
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

1. **Quoting a range improvement without the baseline.** Meaningless: the same `25 Mpc`
   is worth anywhere from `8 %` to `95 %` of the volume depending on where you started.
2. **Confusing range with horizon distance.** They differ by a factor of about `2.26`,
   and a volume computed from the wrong one is off by a factor of `11.5`.
3. **Subtracting with an unsafe witness channel.** If the channel senses the strain, the
   subtraction removes signal along with noise, and the loss is invisible because the
   sensitivity curve improves.
4. **Retraining a subtraction network on a segment containing a loud signal.** The same
   problem, arriving through the training set rather than the channel list.
5. **Assuming a glitch classifier trained on one run transfers to the next.** Glitch
   populations change with commissioning. `Gravity Spy` is retrained as new classes are
   found by its volunteers, and treats "none of the above" as a class for exactly this
   reason.
6. **Treating classification accuracy as sufficient.** A `99 %` classifier applied at
   `3.7e5` glitches per year misclassifies `3700`, which is forty times the entire
   detection catalogue. Accuracy is the wrong metric when the classes are this
   imbalanced; the false alarm rate at fixed efficiency is the right one.
7. **Assuming excising a glitch is free.** It costs duty cycle or frequency coverage,
   which is why subtraction and reconstruction are pursued at all. GW170817 required
   glitch subtraction before its parameters could be measured.

## Boundary of this source

`CCHKM` reviews detector characterization and denoising in Secs. 5 and 6.3 and gives the
rates and the sensitivity gain quoted here. **It does not give the baseline range that
makes its own two numbers consistent, does not compare the glitch rate to the signal
rate, and does not discuss the accuracy metric under class imbalance.** Those are derived
here. The review does not cover the physical coupling mechanisms of any glitch class,
the calibration of the strain channel, or Newtonian noise beyond a forward reference to
third-generation detectors.

## Source

Cuoco, E., Cavaglia, M., Heng, I. S., Keitel, D. and Messenger, C. (2024).
"Applications of machine learning in gravitational wave research with current
interferometric detectors." arXiv:2412.15046v1. Secs. 5.1, 5.2, 5.4.1, 6.3, 8.1, 11,
reporting Vajente et al. (2020), Ormiston et al. (2020), Lopez et al. (2022) and Zevin
et al. (2017). **Open access.** See `references/sources.md`.
