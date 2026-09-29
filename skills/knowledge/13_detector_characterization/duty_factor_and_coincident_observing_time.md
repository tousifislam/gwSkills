---
id: duty-factor-and-coincident-observing-time
title: Two detectors at three quarters uptime observe together barely more than half the time
layer: 13_detector_characterization
version: 0.1.0
maturity: provisional
primary_source: arXiv:2008.01301
source_equations: []
requires:
  - data-quality-vetoes-and-the-marginal-event
used_by: []
checks:
  - scripts/check_duty_factor.py
---

## Purpose

Coincident observing time is the product of per-detector duty factors, assuming
independent downtime. For O3 Hanford and Livingston this gives `57.4%`, and a
five-detector network at `75%` each is fully on `23.7%` of the time.

## The published numbers

`O3P` reports, for the third observing run:

| detector | BNS range | duty factor |
|---|---|---|
| LIGO Hanford | `111` Mpc | `74.6%` |
| LIGO Livingston | `134` Mpc | `77.0%` |

## The coincidence cost

Treating the two as independent:

```
0.746 x 0.770  =  0.574
```

Two detectors each observing about three quarters of the time observe together `57.4%`
of it, `17.2` percentage points below the worse of the two.

For a network at `75%` each:

| detectors | all observing |
|---|---|
| 2 | `56.3%` |
| 3 | `42.2%` |
| 4 | `31.6%` |
| 5 | `23.7%` |

Network analyses therefore handle whichever subset is observing rather than requiring all
of them, and sky localisation quality varies widely across a run:
`skills/knowledge/11_multimessenger/sky_localization_and_the_informative_non_detection.md`
records that a non-detection is informative, which requires knowing which detectors were
observing.

Checked in `scripts/check_duty_factor.py`: `check_hanford_livingston_coincident_fraction`, `check_full_network_fraction_compounds_fast`.

## Independence of downtime

The product assumes downtime is uncorrelated between sites. Teleseismic events, large
storms and scheduled maintenance can affect both, and correlated downtime makes the
coincident fraction lower than the product.

The sites are `3000` km apart with independent local environments, so most
short-timescale drop-outs, from local seismic activity, wind and anthropogenic noise, are
independent. `57.4%` is a good estimate, not a bound.

Checked in `scripts/check_duty_factor.py`: `check_the_independent_product_is_an_estimate_not_a_bound`.

## Vetoes come after coincidence

`data_quality_vetoes_and_the_marginal_event.md` records that data-quality vetoes remove
further stretches from the analysis. The exposure a rate is computed against is the
coincident time minus vetoed time, substantially smaller than any single detector's duty
factor. Quoting a search's sensitivity against the run's calendar duration overstates it
twice.

## Range asymmetry

The `111` and `134` Mpc figures differ by a factor of `1.21` in range and therefore
`1.76` in volume. The network's reach is set by the pair, not by the better detector: a
coincidence requirement means the less sensitive instrument gates what the more sensitive
one can confirm.

Range is angle-averaged, which
`skills/knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md`
covers: a single number for an antenna pattern that varies over the sky.

Checked in `scripts/check_duty_factor.py`: `check_range_difference_cubes_into_volume_difference`.

## Assumptions and domain of validity

1. O3 figures. Duty factors and ranges change between runs and within them.
2. Independence of downtime, discussed above.
3. The `75%` table is illustrative, chosen near the observed values, not measured.
4. BNS range is a standard fiducial, angle-averaged for a `1.4 + 1.4` solar mass binary at a fixed signal-to-noise threshold. It is not the range for any real source.
5. Duty factor counts observing-mode time, which is not the same as time that survives data quality.
6. `O3P` is a performance paper; its purpose is explaining what limits each detector, and the duty factors are reported alongside rather than derived.

## Failure modes

1. **Multiplying a run's calendar length by a single detector's duty factor to get exposure.** Coincidence and vetoes both cut it.
2. **Assuming a larger network means more coincident time.** For full coincidence it means less.
3. **Quoting the better detector's range as the network's reach.** The pair sets the reach.
4. **Treating BNS range as a distance limit for a real source.** It is an angle-averaged fiducial.
5. **Assuming downtime is independent when the cause is global.** A teleseism affects both sites.
6. **Comparing duty factors between runs without noting commissioning breaks.**
7. **Reading a low duty factor as poor engineering.** Sensitivity and uptime trade against each other, and `O3P` is largely about that trade.

## Boundary of this source

The O3 duty factors and BNS ranges come from `O3P`. Not used: the noise budget itself,
the upgrade list, the squeezing implementation, and the per-detector limiting noise
discussion, which are in `the_noise_budget_and_where_sensitivity_comes_from.md`.

## Source

`O3P`: Buikema, A., Cahillane, C., Mansell, G. L. *et al.* (LIGO Instrument Science)
(2020). "Sensitivity and Performance of the Advanced LIGO Detectors in the Third
Observing Run." *Physical Review D* **102**, 062003. arXiv:2008.01301v2. Open access
preprint.

Software: `skills/software/gwosc/`'s `timeline.py` answers which detectors were observing
at a given time, and `skills/software/gwpy/` reads the segment lists.
