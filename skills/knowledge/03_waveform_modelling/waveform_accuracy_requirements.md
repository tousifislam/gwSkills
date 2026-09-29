---
id: waveform-accuracy-requirements
title: How accurate a waveform model has to be
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: lisa-wg-2311.01300
source_equations: ["1", "2"]
requires: []
used_by: [fitting-factor-and-detection-rate, modelling-approach-domains]
  - the-parametric-fit-is-the-remaining-free-choice
  - eccentric-inspiral-matched-to-a-circular-merger
  - surrogates-for-exotic-compact-objects
checks: scripts/check_accuracy_requirements.py
---

## Purpose

The LISA waveform white paper turns "the model should be accurate enough" into the
criterion `1 - M <~ 1 / SNR^2` for one source and `1 / ( N_s SNR^2 )` for a population,
giving `1.0e-7` for massive black hole binaries.

## The three ways model error hurts

`LWG` Sec. 3.2 separates them, and they have different remedies:

1. **Detection and identification.** A model that does not resemble the true
   signal loses signal-to-noise ratio, shrinking the range. See
   [[fitting-factor-and-detection-rate]].
2. **Parameter estimation.** Model error biases inferred parameters, and can
   masquerade as a beyond-GR effect. The criteria below address this channel.
3. **Contamination.** A loud source that is not perfectly subtracted leaves a
   residual that pollutes the search for everything else.

Channel 3 is specific to a signal-dominated instrument and has no analogue in
current ground-based analysis. See [[lisa-analysis-regime]].

## The criteria

```
SNR = sqrt( <h|h> )                                           [LWG Eq. (1)]

<h1|h2> = 4 Re INT  h1~*(f) h2~(f) / S_n(f)  df               [LWG Eq. (2)]
```

The `4 Re` prefactor goes with a one-sided `S_n(f)`. Pairing it with a
two-sided PSD is a factor-of-2 error.

The mismatch `1 - M`, with `M` the match maximized over coalescence time and
phase, must satisfy

```
single source        1 - M  <~  1 / SNR^2
population of N_s    1 - M  <~  1 / ( N_s SNR^2 )
```

[`LWG` Sec. 3.2.2] The first keeps systematic bias below the statistical error for
one source. The second is the conservative extension to hierarchical population
inference, where biases can stack across sources rather than averaging out.

## The numbers this produces

| Source | SNR | `N_s` | Single-source target | Population target |
|---|---|---|---|---|
| Typical EMRI or SOBHB | 20 | | `2.5e-3` | |
| Loud source | 100 | | `1.0e-4` | |
| MBHB | 1000 | 10 | `1.0e-6` | `1.0e-7` |

The MBHB figure is the one `LWG` quotes: `O(10)` detections at `O(1000)` SNR gives
a mismatch target of order `1e-7`. [`LWG` Sec. 3.2.2]

Checked in `scripts/check_accuracy_requirements.py`: `check_mbhb_threshold_reproduces_the_paper`, `check_thresholds_span_four_orders_of_magnitude`, `check_population_threshold_is_stricter`.

## The thresholds are conservative

`LWG` state that these thresholds "are likely to be much too
conservative for many applications", and that

> because the impact of systematic biases depends strongly on the nature and scale
> of the bias relative to astrophysical features, general conclusions about
> systematic bias cannot be drawn

so requirements must be assessed per science goal by performing
hierarchical population inference. [`LWG` Sec. 3.2.2]

The two worked examples in the paper bracket the range:

- `1e-7` is needed for applications requiring joint inference across all
  MBHBs, tests of general relativity among them, but can be relaxed substantially
  for astrophysical interpretation of the same population.
- 2PN-accurate waveforms already suffice, without bias, for 90 percent of
  LISA-relevant stellar-origin black hole binaries, because those sit in wide,
  slowly evolving orbits in the LISA band. [`LWG` Sec. 3.2.2]

There is no single accuracy number for "LISA waveforms"; `1e-7` and `1e-3` are both
wrong as general requirements.

## The MBHB target is below the match floor

The MBHB target is below what a standard match calculation can measure. Combining
the criterion above with the discrete time-grid floor established in
`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md` section 3:

```
pycbc.filter.match, default settings   floor ~ 1.7e-3
with sub-sample interpolation          floor ~ 2.3e-5
LISA MBHB population requirement            1.0e-7
```

The requirement is 17,000 times below the default floor and still 227 times below
the sub-sample-interpolated floor. A claim to have met the MBHB requirement using a
default `match` call measures the time grid, not the waveform. Meeting it requires a
mismatch estimator built for the purpose.

Checked in `scripts/check_accuracy_requirements.py`: `check_mbhb_requirement_is_below_the_measurable_floor`.

## Assumptions and domain of validity

1. The criteria assume Gaussian, stationary noise and the linearized-signal
   (Fisher) picture of parameter estimation. `LWG` notes stationarity "will be
   dubious at best" for LISA's long-duration signals. See
   [[lisa-analysis-regime]].
2. They approximate the LISA global fit as independent inference per source,
   which it is not.
3. `1/SNR^2` is a scaling for when systematic and statistical error are
   comparable. It is not a proof that smaller mismatch means smaller bias in any
   given parameter: bias depends on the direction of the model error in
   parameter space, not only its magnitude.
4. `N_s` is the typical number of sources contributing to a population inference,
   not the total catalogue size.

## What the target is measured against

Accuracy requirements here are stated against numerical relativity, whose own error
budget is in
`skills/knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md`.
Only one of its four error sources is a convergence error, so a numerical-relativity
uncertainty quoted from a resolution study alone is understated, and a model whose
mismatch against it approaches that floor is limited by the reference rather than by
itself.

## Failure modes

1. **Quoting one accuracy number for all LISA sources.** The spread between SOBHB
   and MBHB requirements is four orders of magnitude.
2. **Treating `1e-7` as established rather than conservative.** `LWG` flag it as
   likely too strict for most uses.
3. **Verifying a `1e-7` mismatch with a default `match` call.** The default floor is
   `1.7e-3`.
4. **Assuming small mismatch implies small parameter bias.** It bounds it; the
   direction of the error decides which parameter moves.
5. **Applying the single-source criterion to a population.** The `N_s` factor is
   there because biases stack.
6. **Pairing `LWG` Eq. (2)'s `4 Re` with a two-sided PSD.**
7. **Forgetting that model error can imitate a beyond-GR signature.** In `LWG` this
   is why the tests-of-GR use case carries the strictest requirement.

## Boundary of this source

`LWG` state the criteria and decline to set final requirements, saying repeatedly
that further study is needed and that norms "need to be established". It gives no
per-source requirement table, and none should be inferred from it.

## Source

LISA Consortium Waveform Working Group, "Waveform Modelling for the Laser
Interferometer Space Antenna", arXiv:2311.01300**v3**, Sec. 3.2, Eqs. (1) and (2).
