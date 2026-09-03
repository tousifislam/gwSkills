---
id: calibration-uncertainty-and-what-it-biases
title: A five percent amplitude calibration is a five percent distance, and it overtakes statistics at SNR twenty
layer: 13_detector_characterization
version: 0.1.0
maturity: provisional
primary_source: arXiv:2107.03294
secondary_sources: ["arXiv:1602.03845", "arXiv:2508.08423"]
source_equations: []
requires:
  - the-noise-budget-and-where-sensitivity-comes-from
used_by: []
checks:
  - scripts/check_calibration.py
---

## Purpose

Calibration turns a control-loop readout into a strain. **Its uncertainty is usually
quoted and rarely propagated.** This file works out which astrophysical parameter each
component of that uncertainty lands on, and when it stops being negligible.

## The published budgets

| | amplitude | phase | timing | band |
|---|---|---|---|---|
| **LIGO, GW150914** (`CAL15`) | `< 10%` | `< 10 deg` | | `20 Hz` to `1 kHz` |
| **Virgo, O3** (`CALV`) | `5%` | `35 mrad` | `10 us` | `20` to `2000 Hz` |

**[verified]** the phase figures are not in the same units: `35 mrad = 2.01 deg`, and
`10 deg = 175 mrad`. **Virgo's O3 phase calibration is roughly five times tighter than
LIGO's O1 figure**, and comparing the two numbers without converting gives the opposite
impression.

`CALV` also states the Virgo uncertainties are **frequency independent** across the band,
with the exception of larger values near `50 Hz`, and that the **photon calibrator** was
used as the reference for the first time, cross-calibrating Virgo against LIGO.

## Amplitude is distance, one to one

A gravitational-wave amplitude falls as `1/d`. **So a fractional amplitude calibration
error is a fractional distance error of the same size**, with no dilution.

**[verified]**:

| amplitude uncertainty | distance | volume |
|---|---|---|
| `5%` | `5%` | `15.8%` |
| `10%` | `10%` | `33.1%` |

**The volume figure is the one that reaches a rate.** A `10%` amplitude calibration is a
third of the merger rate, which is comparable to the statistical uncertainty on rates from
small catalogues.

## When calibration overtakes statistics

The statistical distance uncertainty for a loud signal scales roughly as `1/SNR`. Setting
the two equal **[verified]**:

```
5%  amplitude  ->  dominates above  SNR  20
10% amplitude  ->  dominates above  SNR  10
```

**Above those signal-to-noise ratios the distance error is an instrument systematic, not a
measurement uncertainty**, and it does not improve with a better waveform, a longer chain
or a better sampler. `skills/knowledge/03_waveform_modelling/waveform_accuracy_requirements.md`
sets the analogous threshold for waveform systematics; this is the detector-side
counterpart, and **for the loudest events in a catalogue both are already binding.**

## Timing is sky position

**[verified]** against the LIGO baseline. Hanford and Livingston are about `3002 km`
apart, a light travel time of `10.01 ms`. A timing uncertainty `dt` limits the direction
cosine along that baseline by `dt / tau`:

```
10 us / 10.01 ms  =  1.0e-3      ->  0.057 deg  =  3.4 arcmin
```

**That is far below the sky areas any real event achieves**, which are degrees to hundreds
of square degrees. **So timing calibration is not what limits localisation**, and an
observer chasing a counterpart is limited by signal-to-noise and network geometry instead.
See `skills/knowledge/11_multimessenger/counterpart_searches_and_the_galaxy_count.md`.

**Phase calibration lands on the coalescence phase and, through it, weakly on the
inclination.** `35 mrad` is small against the widths those parameters have.

## Latency is a third axis, and it is recent

`CALLL` describes the O4 work: the calibrated strain is produced **at lower latency and
more reliably**, with a tool for monitoring calibration in real time. **Low-latency
calibration and offline calibration are different data products**, and the frame type
records which; `skills/software/gwdatafind/` maps that trap, where `C00` is the online
calibration and later versions are offline recalibrations.

**An analysis reproduced on a different frame type is running on differently calibrated
strain**, which is exactly the systematic this file quantifies.

## Assumptions and domain of validity

1. **`CALV`'s figures are Virgo O3; `CAL15`'s are LIGO around GW150914.** Neither
   transfers to another instrument or run.
2. **The `1/SNR` statistical scaling is an order-of-magnitude statement.** Distance is
   degenerate with inclination, so the real statistical uncertainty is larger and the
   crossover SNR correspondingly higher.
3. **Amplitude, phase and timing are quoted as independent**, and correlated calibration
   errors across detectors behave differently, which is why cross-calibration through the
   photon calibrator matters.
4. **The timing calculation uses the LIGO-LIGO baseline** at optimal orientation. Other
   pairs and other sky positions give larger angles.
5. **Frequency independence is a Virgo O3 statement** with a stated exception near `50 Hz`.
6. **Nothing here covers the calibration method itself**, only its uncertainty.

## Failure modes

1. **Comparing a phase uncertainty in degrees to one in milliradians.** A factor of `57`.
2. **Treating calibration uncertainty as negligible for loud events.** It is exactly there
   that it dominates.
3. **Quoting a rate without folding amplitude calibration into the volume.** A `10%`
   amplitude is `33%` of the volume.
4. **Assuming a better waveform reduces the distance error above the crossover.** It does
   not; the error is instrumental.
5. **Blaming localisation on timing calibration.** It contributes arcminutes.
6. **Mixing frame types across an analysis**, so that different segments carry different
   calibrations.
7. **Assuming the low-latency and offline calibrations agree** to within the offline
   uncertainty.
8. **Carrying a single-detector calibration uncertainty into a network result** without
   considering correlation between sites.

## Boundary of this source

This file takes the Virgo O3 uncertainty budget and the photon-calibrator reference from
`CALV`, the GW150914 budget from `CAL15`, and the latency and monitoring work from
`CALLL`. Not used: the modelling of the detector's opto-mechanical response, the
control-loop treatment, the time-domain filter design, and the systematic-error estimation
methodology in any of the three.

## Source

`CALV`: Virgo Collaboration (2022). "Calibration of Advanced Virgo and reconstruction of
detector strain h(t) during the Observing Run O3." *Classical and Quantum Gravity* **39**,
045006. arXiv:2107.03294v3. **Open access preprint.**

`CAL15`: The LIGO Scientific Collaboration (2017). "Calibration of the Advanced LIGO
detectors for the discovery of the binary black-hole merger GW150914." *Physical Review D*
**95**, 062003. arXiv:1602.03845v2. **Open access preprint.**

`CALLL`: Wade, M., Betzwieser, J., Bhattacharjee, D. *et al.* (2025). "Toward
Low-Latency, High-Fidelity Calibration of the LIGO Detectors with Enhanced Monitoring
Tools." arXiv:2508.08423v2. **Open access preprint.**

Software: `skills/software/gwdatafind/` maps the frame-type trap that decides which
calibration an analysis reads.
