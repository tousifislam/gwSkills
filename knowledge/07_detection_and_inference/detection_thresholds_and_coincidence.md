---
id: detection-thresholds-and-coincidence
title: Where 7.5 sigma comes from, and why a thousand templates cost almost nothing
layer: 07_detection_and_inference
version: 0.1.0
maturity: provisional
primary_source: arXiv:0903.0338
source_equations: ["71", "72"]
requires:
  - matched-filtering-optimality
used_by: []
checks:
  - scripts/check_thresholds.py
---

## Purpose

`matched_filtering_optimality.md` records that `rho > 8` "is a convention standing in
for a false-alarm probability" and leaves it there. `references/sources.md` lists the
**trials factor** as still needed. This file supplies it: where a threshold actually
comes from, how it scales, and why a network changes the answer more than a bigger
bank does.

## The counting

`SS` makes the estimate concrete. Sample at 1 kHz, filter through `~1e3` templates,
observe for a year:

```
trials  =  1e3 Hz  x  1e3 templates  x  1 yr  =  3.16e13
```

**[verified]**. Demanding no more than one noise-generated false alarm per year sets
`P(x >= eta) = 1/trials` for Gaussian filtered noise, `SS` Eqs. (71), (72). Solving,

```
eta  =  7.50 sigma
```

**[verified]** to three digits against the paper's `~7.5`. **So the familiar
single-detector threshold is not a statistical convention at all: it is a
false-alarm rate divided by a trials factor.** Change the observing time, the
sampling rate or the bank size and the threshold moves.

## The threshold grows only logarithmically

This is the part worth internalizing, and it is not obvious:

| templates | threshold |
|---|---|
| 1 | `6.54 sigma` |
| `1e3` | `7.50 sigma` |
| `1e6` | `8.36 sigma` |

**[verified]**. **A million-fold increase in the template bank costs under two
sigma.** The Gaussian tail falls so fast that `eta` scales roughly as
`sqrt(2 ln(trials))`, so the trials factor enters under a logarithm and a square
root.

**Consequence: enlarging a template bank is nearly free in threshold and expensive
only in compute.** The instinct that a big bank is statistically ruinous is wrong;
the real cost of coverage is CPU time, which is why the bottleneck in
`posterior_sampling_and_calibration.md` is waveform generation.

## Coincidence is worth far more than bank size

False alarms in separate detectors are independent, being produced by local
environmental and instrumental sources; a real signal is not. So the coincident
false-alarm probability is the **product**. **[verified]**:

```
two coincident 5 sigma events  are rarer than  one 7.38 sigma event
```

**Coincidence between two detectors buys about 2.4 sigma**, more than the entire
penalty of going from one template to a million. **A second detector is the cheapest
significance available**, and this is the quantitative reason gravitational-wave
detection was never attempted with a single instrument.

`SS` also notes what coincidence does *not* fix: real noise is neither Gaussian nor
stationary, so the tail above is a model, and glitches are the reason real searches
add signal-consistency tests rather than raising `eta`.

## Why four detectors, not three

Each event has **five kinematic observables**: the source location `(D, theta, phi)`
and the two polarization amplitudes. A network of `N` detectors measures `N`
amplitudes plus `N - 1` independent time delays, so

```
observables  =  2N - 1
```

**[verified]** as a counting argument:

| `N` | `2N - 1` | status |
|---|---|---|
| 2 | 3 | underdetermined |
| 3 | 5 | **exactly determined, no redundancy** |
| 4 | 7 | two redundant combinations |

**Three detectors can reconstruct the source but cannot check itself.** Consistency
tests, the ones that veto a coincident glitch, need **`N >= 4`**, because only then
are there more observables than unknowns. **That is the argument for a fourth
detector, and it is about veto power rather than sensitivity.**

## Assumptions and domain of validity

1. **Gaussian, stationary filtered noise.** `SS` says plainly that real noise is
   neither, and that vetoing non-Gaussian false alarms is "one of the most
   challenging problems".
2. **Independent templates.** A real bank is highly correlated, so the effective
   trials factor is smaller than the template count, and `7.5 sigma` is conservative.
3. **Independent detectors.** Correlated environmental noise breaks the product rule,
   which is exactly the problem for co-located instruments; see
   `stochastic_background_detection.md`.
4. **One year of observation** and the quoted rates. Everything scales.
5. **The observable counting assumes each detector contributes one amplitude**, valid
   in the long-wavelength limit with a single polarization-insensitive response.
6. `SS` is from 2009; the rate expectations are dated, the statistics are not.

## Failure modes

1. **Quoting `rho > 8` as a fixed threshold.** It depends on trials and observing
   time; the same data with a bigger bank needs a higher bar.
2. **Assuming a larger bank is statistically costly.** It enters logarithmically.
3. **Applying the Gaussian tail to real data.** The tail is where non-Gaussianity
   lives, and it is precisely where the threshold sits.
4. **Multiplying false-alarm probabilities for co-located detectors.** Their
   environmental noise is correlated and the product rule fails.
5. **Expecting three detectors to provide consistency checks.** They provide exactly
   enough observables to solve, and none to spare.
6. **Confusing a false-alarm probability with a detection probability.** The
   threshold controls the former; the latter depends on the source.
7. **Reporting significance without stating the trials factor.** The number is
   meaningless without it.

## Boundary of this source

`SS` gives the counting estimate and the network argument. It does not treat the
effective trials factor of a correlated bank, empirical background estimation by time
slides, the chi-squared and other signal-consistency statistics, ranking statistics,
or the modern false-alarm-rate machinery that replaced fixed sigma thresholds. It
names non-Gaussianity and nonstationarity as open in 2009.

## Source

Sathyaprakash, B. S. and Schutz, B. F. (2009). "Physics, Astrophysics and Cosmology
with Gravitational Waves." *Living Reviews in Relativity* **12**, 2. arXiv:0903.0338.
**Open access.** Sec. 4.8, Eqs. (71), (72).
