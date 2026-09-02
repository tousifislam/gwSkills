---
id: the-mlgwsc-benchmark
title: A factor of 1.4 in distance is a factor of 2.7 in events, and it is entirely the real-noise term
layer: 13_machine_learning
version: 0.1.0
maturity: provisional
primary_source: Cuoco, Cavaglia, Heng, Keitel & Messenger (2024), arXiv:2412.15046
source_equations: []
requires:
  - learned-classifiers-and-the-likelihood-ratio
used_by:
  - signal-duration-and-the-analysis-window
checks:
  - scripts/check_benchmarks.py
---

## Purpose

`learned_classifiers_and_the_likelihood_ratio.md` shows that a converged classifier and
a matched filter are the same detector in Gaussian noise. The first Machine Learning
Gravitational-Wave Search Mock Data Challenge measured how far real implementations
fall from that, and the answer changes character depending on whether the noise is
simulated or real. **This file converts the challenge's reported numbers into the
quantity a scientist actually cares about, which is events, and separates the loss into
its two causes.**

## What was measured

Four data sets of increasing difficulty. Sets 1 to 3 used Gaussian noise with a known
power spectral density; **set 4 used real O3 LIGO noise** and extended the component
masses down to `7 Msun` with spin. Six teams entered, two of them non-machine-learning
baselines (`PyCBC` and coherent WaveBurst). The metric was **sensitive distance** as a
function of false alarm rate.

## Core conversion: distance is a cube root of events

Sensitive distance `D` and the number of detectable sources are related by the volume
of a Euclidean sphere, so at fixed source density

```
N  proportional to  D^3
```

Applying that to the two headline results of `CCHKM` Sec. 7.1:

| Data set | Reported | Volume ratio, ML to PyCBC | Sources lost |
|---|---|---|---|
| 1 to 3, Gaussian noise | ML reaches `0.95` of PyCBC distance | `0.857` | `14 %` |
| 4, real O3 noise | PyCBC exceeds best ML by a factor `1.4` | `0.364` | `64 %` |

**[verified]**: `0.95^3 = 0.8574` and `1.4^-3 = 0.3644`.

**A factor of 1.4 sounds modest and is not.** It removes nearly two thirds of the
detectable population. This is the same cube that makes a `25 Mpc` range improvement
worth `11 %` of the volume in `detector_characterization_and_noise_subtraction.md`, run
in the unfavourable direction.

## The whole gap is the noise, not the method

The two rows can be divided, because the same class of algorithm produced both:

```
volume(real) / volume(Gaussian)  =  0.3644 / 0.8574  =  0.425
```

**[verified]**. Moving from simulated to real noise costs the machine-learning entries a
further factor of `2.4` in volume, on top of everything else, *relative to a baseline
that pays no such penalty*. `PyCBC` is the reference in both rows, so the ratio has
already divided out the intrinsic difficulty of set 4.

**This is the exact opposite of the theoretical expectation.** The argument in
`learned_classifiers_and_the_likelihood_ratio.md` says that Gaussian noise is where a
network can at best tie, and non-Gaussian noise is the one place it has room to win,
because the matched filter's optimality proof lapses there. The measurement says the
network ties where it should tie and loses badly where it should win. **The chi-squared
signal-consistency tests and data-quality vetoes that traditional pipelines accumulated
over two decades are doing real work**, and they were not learned from the training set.

## The compute trade, quantified

`CCHKM` records that the pre-trained machine-learning entries ran at `O(1000)` times
real time on 16 CPU cores, against `O(10)` times real time for `PyCBC` in the same
challenge. So

```
speed advantage  =  100
volume penalty   =  1 / 2.744
volume per unit compute  =  100 / 2.744  =  36
```

**[verified]**. **Which method is ahead depends on what is scarce.** With a fixed
archive of data and unlimited time, matched filtering finds `2.7` times more sources.
With a fixed compute budget and unlimited data, or a hard latency deadline, the network
delivers `36` times more sources per core-hour. Low-latency alerts and early-warning
searches sit in the second regime; archival catalogue production sits in the first.

## Inputs and output

Input: a search algorithm and a labelled data set. Output: sensitive distance as a
function of false alarm rate. Note that the false alarm rate floor in the challenge was
`1 per month`, **set by the amount of background available**, not by the algorithms. No
statement at `1 per century`, the regime real detection claims live in, is available
from this challenge.

## Assumptions and domain of validity

The cube law assumes a source population uniform in Euclidean volume, which is a good
approximation at the redshifts current detectors reach for these masses and is the
assumption the sensitive-distance metric is built on. The `0.425` split assumes the
`0.95` and `1.4` figures refer to comparable algorithm families, which `CCHKM` states
in both cases and which is the review's own framing. Two entries were improved after
publication and one now exceeds `PyCBC` at rates of one per month and above; the table
above is the challenge as published.

## Conventions

`D` is sensitive distance, a chirp-mass-weighted approximation to detection range, not
a horizon distance and not a luminosity distance to any particular source. `MLGWSC`
denotes the challenge, `CCHKM` the review.

## Failure modes

1. **Quoting the distance ratio as if it were the sensitivity ratio.** A `5 %` distance
   shortfall is a `14 %` event shortfall; a `29 %` shortfall is a `64 %` event
   shortfall. Always cube before comparing to an event count.
2. **Extrapolating the ranking to `1 per century`.** The challenge floor was `1 per
   month`. A method that ranks well at high false alarm rate can have a heavier tail,
   and the tail is what sets a detection claim. This is the objection `CCHKM` Sec. 7.1
   records against using networks for significance.
3. **Reading the Gaussian-noise result as the headline.** Sets 1 to 3 measure
   agreement with a theorem, not capability. The only set that resembles an observing
   run is set 4.
4. **Comparing the speed figures without the hardware.** `O(1000)` times real time is
   quoted for 16 CPU cores after training. Training cost is excluded, and `CCHKM`
   flags training cost, GPU scarcity and climate impact as open problems in Sec. 11.
5. **Assuming the gap is the analysis window.** A `1 s` training window is often blamed.
   It accounts for at most a factor of `2` in volume and only for the lightest systems
   in set 4; see `signal_duration_and_the_analysis_window.md`.
6. **Treating the published ranking as current.** Two entries were updated after the
   challenge. A benchmark is a snapshot of implementations, not of methods.
7. **Assuming sensitive distance captures everything.** It says nothing about parameter
   estimation quality, latency of the alert, or robustness to a glitch coincident with
   the signal.

## Boundary of this source

`CCHKM` reports the challenge outcome in summary form and states plainly that a
detailed quantitative comparison with traditional methods is outside its scope. **It
does not convert distance to volume, does not separate the real-noise penalty, and does
not normalize by compute.** All three are derived here. The challenge itself did not
probe false alarm rates below one per month, did not include precessing or eccentric
signals, and did not include binaries containing neutron stars.

## Source

Cuoco, E., Cavaglia, M., Heng, I. S., Keitel, D. and Messenger, C. (2024).
"Applications of machine learning in gravitational wave research with current
interferometric detectors." arXiv:2412.15046v1. Sec. 7.1, reporting Schaefer et al.
(2023), arXiv:2209.11146. **Open access.** See `references/sources.md`.
