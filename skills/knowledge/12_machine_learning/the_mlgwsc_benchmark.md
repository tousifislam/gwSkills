---
id: the-mlgwsc-benchmark
title: A factor of 1.4 in distance is a factor of 2.7 in events, and it is entirely the real-noise term
layer: 12_machine_learning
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
a matched filter are the same detector in Gaussian noise. In the first Machine Learning
Gravitational-Wave Search Mock Data Challenge, the best machine-learning entries lose
`14 %` of detectable sources to `PyCBC` in Gaussian noise and `64 %` in real O3 noise;
the real-noise term alone is a factor `0.425` in volume.

## What was measured

Four data sets of increasing difficulty. Sets 1 to 3 used Gaussian noise with a known
power spectral density; set 4 used real O3 LIGO noise and extended the component
masses down to `7 Msun` with spin. Six teams entered, two of them non-machine-learning
baselines (`PyCBC` and coherent WaveBurst). The metric was sensitive distance as a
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

Here `0.95^3 = 0.8574` and `1.4^-3 = 0.3644`. A factor of 1.4 in distance removes nearly
two thirds of the detectable population. The same cube makes a `25 Mpc` range
improvement worth `11 %` of the volume in
`detector_characterization_and_noise_subtraction.md`.

Checked in `scripts/check_benchmarks.py`: `check_the_cube_is_the_whole_conversion`, `check_a_distance_ratio_alone_understates_the_gap`.

## The real-noise penalty

The two rows can be divided, because the same class of algorithm produced both:

```
volume(real) / volume(Gaussian)  =  0.3644 / 0.8574  =  0.425
```

Moving from simulated to real noise costs the machine-learning entries a further factor
of `2.4` in volume, relative to a baseline that pays no such penalty. `PyCBC` is the
reference in both rows, so the ratio has already divided out the intrinsic difficulty
of set 4.

This is opposite to the theoretical expectation. By
`learned_classifiers_and_the_likelihood_ratio.md`, Gaussian noise is where a network can
at best tie, and non-Gaussian noise is where it has room to win, because the matched
filter's optimality proof lapses there. The measurement shows the network ties where it
should tie and loses where it should win. The chi-squared signal-consistency tests and
data-quality vetoes that traditional pipelines accumulated over two decades carry that
difference, and they were not learned from the training set.

Checked in `scripts/check_benchmarks.py`: `check_the_real_noise_term_is_the_dominant_one`.

## The compute trade

`CCHKM` records that the pre-trained machine-learning entries ran at `O(1000)` times
real time on 16 CPU cores, against `O(10)` times real time for `PyCBC` in the same
challenge. So

```
speed advantage  =  100
volume penalty   =  1 / 2.744
volume per unit compute  =  100 / 2.744  =  36
```

With a fixed archive of data and unlimited time, matched filtering finds `2.7` times more
sources. With a fixed compute budget and unlimited data, or a hard latency deadline, the
network delivers `36` times more sources per core-hour. Low-latency alerts and
early-warning searches sit in the second regime; archival catalogue production sits in
the first.

Checked in `scripts/check_benchmarks.py`: `check_which_method_wins_depends_on_what_is_scarce`.

## Inputs and output

Input: a search algorithm and a labelled data set. Output: sensitive distance as a
function of false alarm rate. The false alarm rate floor in the challenge was
`1 per month`, set by the amount of background available, not by the algorithms. The
challenge makes no statement at `1 per century`, where real detection claims live.

Checked in `scripts/check_benchmarks.py`: `check_the_challenge_floor_is_far_from_a_detection_claim`.

## Assumptions and domain of validity

The cube law assumes a source population uniform in Euclidean volume, a good
approximation at the redshifts current detectors reach for these masses and the
assumption the sensitive-distance metric is built on. The `0.425` split assumes the
`0.95` and `1.4` figures refer to comparable algorithm families, which `CCHKM` states
in both cases. Two entries were improved after publication and one now exceeds `PyCBC`
at rates of one per month and above; the table above is the challenge as published.

## Conventions

`D` is sensitive distance, a chirp-mass-weighted approximation to detection range, not
a horizon distance and not a luminosity distance to any particular source. `MLGWSC`
denotes the challenge, `CCHKM` the review.

## Failure modes

1. **Quoting the distance ratio as if it were the sensitivity ratio.** A `5 %` distance shortfall is a `14 %` event shortfall and a `29 %` shortfall is a `64 %` event shortfall; cube before comparing to an event count.
2. **Extrapolating the ranking to `1 per century`.** The challenge floor was `1 per month`, and a method that ranks well at high false alarm rate can have a heavier tail, which sets a detection claim; `CCHKM` Sec. 7.1 records this objection to using networks for significance.
3. **Reading the Gaussian-noise result as the headline.** Sets 1 to 3 measure agreement with a theorem, not capability; only set 4 resembles an observing run.
4. **Comparing the speed figures without the hardware.** `O(1000)` times real time is for 16 CPU cores after training, which is excluded; `CCHKM` flags training cost, GPU scarcity and climate impact as open problems in Sec. 11.
5. **Assuming the gap is the analysis window.** A `1 s` training window accounts for at most a factor of `2` in volume, only for the lightest systems in set 4; see `signal_duration_and_the_analysis_window.md`.
6. **Treating the published ranking as current.** Two entries were updated after the challenge; a benchmark is a snapshot of implementations, not of methods.
7. **Assuming sensitive distance captures everything.** It says nothing about parameter estimation quality, alert latency, or robustness to a glitch coincident with the signal.

## Boundary of this source

`CCHKM` reports the challenge outcome in summary form and states that a detailed
quantitative comparison with traditional methods is outside its scope. It does not
convert distance to volume, does not separate the real-noise penalty, and does not
normalize by compute; all three are derived here. The challenge did not probe false
alarm rates below one per month, did not include precessing or eccentric signals, and
did not include binaries containing neutron stars.

## Source

Cuoco, E., Cavaglia, M., Heng, I. S., Keitel, D. and Messenger, C. (2024).
"Applications of machine learning in gravitational wave research with current
interferometric detectors." arXiv:2412.15046v1. Sec. 7.1, reporting Schaefer et al.
(2023), arXiv:2209.11146. Open access. See `references/sources.md`.
