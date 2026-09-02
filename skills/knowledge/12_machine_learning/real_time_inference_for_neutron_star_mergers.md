---
id: real-time-inference-for-neutron-star-mergers
title: A thirty percent smaller sky map is thirty percent fewer galaxies, and minutes of warning is a different thing entirely
layer: 12_machine_learning
version: 0.1.0
maturity: provisional
primary_source: Dax et al. (2025), arXiv:2407.09602
source_equations: []
requires:
  - neural-posterior-estimation-in-practice
  - counterpart-searches-and-the-galaxy-count
used_by: []
checks:
  - scripts/check_dingo.py
---

## Purpose

`skills/knowledge/12_machine_learning/the_mlgwsc_benchmark.md` records that the low-latency case
motivating machine learning most strongly, binaries containing neutron stars, was never
benchmarked. **`DINGO-BNS` is the model that addresses it**, and its results land
directly on the arithmetic of
`skills/knowledge/11_multimessenger/counterpart_searches_and_the_galaxy_count.md`. This file
connects the two, and separates the gain that is incremental from the one that is not.

## What was hard about it

Binary neutron star signals are long. `skills/knowledge/12_machine_learning/signal_duration_and_the_analysis_window.md`
gives GW170817 as `165 s` in band at `20 Hz` and derives `f_low^(-8/3)` scaling. A
network must ingest all of it, and the parameter space grows to `17` with tidal
deformabilities.

`DGG` solve it with **prior-conditioning**, constructing networks adaptable at inference
time to subsets of the prior volume, and report the result as making "no (practically
relevant) approximation". That is the same conditioning move catalogued in
[[conditioning-on-the-noise-and-the-analysis-settings]], applied to the prior rather than
the noise.

## The two results, which are not the same kind of thing

**One second for all 17 parameters.** Against `O(day)` for nested sampling this is a
factor of about `86000` **[verified]**. It is an extension of the speed ladder in
[[neural-posterior-estimation-in-practice]] and is impressive rather than qualitative.

**A median `30 %` reduction in the `90 %` credible sky area, against BAYESTAR.** This is
the one that changes an observing strategy, and its value is computable.
`counterpart_searches_and_the_galaxy_count.md` establishes that the candidate host count
scales as `area x distance^3`, so at fixed distance a `30 %` area cut is a `30 %` cut in
candidate hosts **[verified]**:

| map before | after | candidate hosts |
|---|---|---|
| `28 deg^2` | `20` | `-30 %` |
| `200 deg^2` | `140` | `-30 %` |
| `1000 deg^2` | `700` | `-30 %` |

**It is worth being clear about how much that is and is not.** The same file computes
that GW170817's advantage over a typical O3 candidate was a factor of `1363` in
searchable volume, and that the Virgo null alone was worth `7`. **A `30 %` cut is a
factor of `1.4`.** It is real, it is free, and it is small next to the factors that
decide whether a counterpart is found.

## The result that is qualitative

`DGG` can infer all `17` parameters **minutes before the merger**, from inspiral-only
data, updating continuously as more arrives.

**Nothing else in this repository can do that.** Every latency figure elsewhere,
including BAYESTAR's, is measured from the merger. A pre-merger alert is not a faster
version of a post-merger one; it is the only way to observe the merger itself, and
`skills/knowledge/11_multimessenger/what_emits_light_and_what_does_not.md` records that the
prompt gamma-ray emission is what carries the timing information behind the
`4.1e-16` speed-of-gravity bound, and that it arrives `1.7 s` after merger.

**So the observational target of pre-merger alerts is a class of signal nobody has
observed**: precursor emission, and the prompt emission caught from the beginning rather
than reconstructed afterwards. `DGG` name precursor and prompt counterparts explicitly.

The honest qualification is that the gravitational-wave side being ready is necessary and
not sufficient. `skills/knowledge/11_multimessenger/counterpart_searches_and_the_galaxy_count.md`
records that the optical searches for GW170817 began `10` hours late because the sun had
to set in Chile, and a pre-merger alert does not move a telescope.

## Inputs and output

Input: strain from an ongoing inspiral, and a prior-volume specification. Output: a
`17`-parameter posterior and a sky map. **The pre-merger posterior is conditioned on data
that stops before merger**, so its tidal and mass-ratio content is weak; the sky
localization, which comes from timing and amplitude across detectors, is what it is for.

## Assumptions and domain of validity

The `30 %` comparison is against BAYESTAR, which is a rapid localization algorithm and not
a full parameter-estimation code; the relevant comparison for accuracy is against offline
inference, which `DGG` also make. The pre-merger capability depends on the signal being in
band long enough, so it is a low-mass phenomenon and the reach scales as `f_low^(-8/3)`.
The `17` parameters assume a binary neutron star; a neutron-star black-hole system has
different tidal content and
`skills/knowledge/11_multimessenger/what_emits_light_and_what_does_not.md` shows most such
systems are dark anyway.

## Conventions

Sky areas are `90 %` credible regions. Latency is measured from merger unless stated as
pre-merger. `DGG` denotes Dax, Green, Gair et al.

## Failure modes

1. **Reading the `30 %` area gain as decisive for follow-up.** It is a factor of `1.4`
   against factors of hundreds that decide the outcome.
2. **Comparing the `1 s` figure to BAYESTAR's latency.** BAYESTAR produces a sky map;
   this produces a `17`-parameter posterior.
3. **Treating a pre-merger alert as an early version of a post-merger one.** It targets
   emission nobody has observed, and its parameter content is different.
4. **Assuming a pre-merger alert reaches a telescope in time.** Sunlight, weather and
   slew time are unchanged, and GW170817's optical campaign started `10` hours late for
   reasons no algorithm addresses.
5. **Expecting pre-merger inference at high mass.** The signal must be in band before
   merger, which is a low-mass condition.
6. **Using the pre-merger tidal posterior.** Tidal information is almost all at the top
   of the band, which is after the point the alert was issued;
   `skills/knowledge/03_waveform_modelling/tidal_phase_and_the_love_number.md` gives the
   `f^(5/3)` accumulation.
7. **Assuming "no practically relevant approximation" means none.** The phrase is the
   authors' and is qualified; the waveform model remains frozen at training.

## Boundary of this source

`DGG` build the model and report the speed, the sky-area comparison and the pre-merger
capability. **They do not translate the sky-area gain into a candidate-host count, and
they do not place it against the factors that actually decided GW170817**; both are done
here using layer 11. The paper does not treat the telescope-side latency, which is the
binding constraint on acting within seconds, nor the electromagnetic modelling of the
precursor emission it targets.

## Source

Dax, M., Green, S. R., Gair, J., Gupte, N., Pürrer, M., Raymond, V., Wildberger, J.,
Macke, J. H., Buonanno, A. and Schölkopf, B. (2025). "Real-time gravitational-wave
inference for binary neutron stars using machine learning." *Nature*. arXiv:2407.09602v2.
**Open access.** See `references/sources.md`.
