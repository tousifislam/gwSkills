---
id: mismatch-depends-on-mass-and-psd
title: A mismatch is not a property of a waveform pair
domain: waveform_modeling
version: 0.1.0
severity: high
tempting_inference: The mismatch between model A and model B is 4e-4, therefore A and B are interchangeable.
requires: [mismatch-in-practice, waveform-accuracy-requirements, matched-filtering-optimality, surrogates-and-the-numerical-relativity-error-floor]
software: [pycbc, lalsuite]
sources: [derived]
checks: scripts/check_waveform_pitfalls.py
---

## Tempting inference

```
premise      the mismatch between these two waveform models is 4e-4
premise      4e-4 is below the accuracy requirement for this analysis
conclusion   therefore the two models are interchangeable for this analysis
                                                       ^ does not follow
```

The conclusion is missing two arguments that the premise fixed implicitly: the total mass
and the noise curve.

## Why it is wrong

A mismatch is an inner product weighted by `1/S_n(f)`, so it measures the waveform
difference where the detector is sensitive and the signal has power. Both move with total
mass: a light binary spends thousands of cycles in band and its signal-to-noise ratio is
dominated by the inspiral, while a heavy one is in band for a fraction of a second and its
signal-to-noise ratio is dominated by the merger. The same modelling error lands in a
well-measured part of the signal for one system and an unmeasured part for another, and the
mismatch reports the difference rather than the error.

## The demonstration

One error, held fixed: a phase perturbation of `0.5` radians, tapered with a Hann window
over the last two gravitational-wave cycles before peak amplitude. Applied to
`IMRPhenomD` at equal mass, matched against the unperturbed model with the
`aLIGOZeroDetHighPower` noise curve above `20` Hz:

| total mass | mismatch |
|---|---|
| `10` solar masses | `6.7e-4` |
| `20` | `2.1e-3` |
| `40` | `5.6e-3` |
| `80` | `1.25e-2` |
| `160` | `1.25e-2` |

A factor of `18.6` in mismatch from a factor of `1` in the error, rising monotonically
with mass and flattening above `80` solar masses once the merger dominates the band.

At low mass the merger error is nearly invisible, because the signal-to-noise ratio lives
in the long inspiral; at high mass the merger is essentially the whole signal and the same
error is exposed. Merger errors therefore hide in an integrated overlap only at low mass,
and are amplified at high mass.

The noise curve matters independently: reweighting the same pair under different spectral
tilts moves the mismatch by a factor of a few, because the tilt decides which cycles are
compared.

Checked in `scripts/check_waveform_pitfalls.py`: `check_one_error_spans_thirty_times_in_mismatch`,
`check_the_error_hides_at_low_mass_and_is_exposed_at_high_mass`.

## Symptoms

- An accuracy claim quoted without a mass range or a noise curve.
- A model validated at one total mass and deployed across a catalogue spanning decades.
- A mismatch that changes when someone else recomputes it, with no error on either side.
- Agreement between two models at high mass and disagreement at low mass, or the reverse,
  read as a bug rather than as the expected behaviour.

## Correct practice

- **Quote the mass range and the noise curve with every mismatch.** They are part of the
  number.
- Compute the mismatch across the mass range the model will be used over, and report the
  worst value, not the typical one.
- When comparing against a published figure, reproduce its mass and its PSD before
  concluding anything from a difference.
- For a requirement stated as a single number, check which mass it was derived at.
  [[waveform-accuracy-requirements]] gives `1 - M < 1/rho^2`, and `rho` itself depends on
  the mass.

## Related

The measurement floor of the tool is in [[mismatch-in-practice]], which establishes a
discrete-grid floor near `1.7e-3` at default settings. The lightest row sits below that
floor, so the case where the error is best hidden is also the case a default `match` call
cannot resolve. Checked by `check_most_of_the_table_is_below_the_default_tool_floor`.

## Sources

Derived here. Waveforms from `LALSuite` through `pycbc.waveform.get_td_waveform`,
matches from `pycbc.filter.match`, noise curve `aLIGOZeroDetHighPower`. Reproduced by
`scripts/check_waveform_pitfalls.py`.
