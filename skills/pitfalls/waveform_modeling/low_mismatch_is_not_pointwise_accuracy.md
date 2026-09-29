---
id: low-mismatch-is-not-pointwise-accuracy
title: An rms dephasing read off a mismatch understates a localized error
domain: waveform_modeling
version: 0.1.0
severity: high
tempting_inference: The mismatch is 2.1e-3, so sqrt(2 x mismatch) = 0.064 rad, therefore the model is accurate to about a twentieth of a radian everywhere.
requires: [mismatch-in-practice, waveform-accuracy-requirements, lisa-waveform-accuracy-gap]
software: [pycbc, lalsuite]
sources: [derived]
checks: scripts/check_waveform_pitfalls.py
---

## Tempting inference

```
premise      mismatch is quadratic in the phase error, 1 - M ~ (1/2)<dphi^2>
premise      the measured mismatch is 2.1e-3
conclusion   therefore the phase error is about sqrt(2 x 2.1e-3) = 0.064 rad
conclusion   therefore the model is good to a twentieth of a radian
                                            ^ everywhere?  no
```

The relation and the inversion are correct. "Everywhere" does not follow, because the
recovered quantity is a signal-weighted root-mean-square, not a maximum.

## Why it is wrong

`1 - M ~ (1/2)<dphi^2>` averages `dphi` over the band with the signal power and the noise
curve as weights. An error confined to a small fraction of the signal is averaged over the
whole, so the recovered rms is smaller than the local error by roughly the square root of
the fraction of the signal the error occupies. The average is correct; reading it as a
bound is the mistake.

## The demonstration

The same construction as [[mismatch-depends-on-mass-and-psd]]: a phase error tapered over
the last two gravitational-wave cycles of an equal-mass `20 + 20` solar mass
`IMRPhenomD` waveform, matched with the `aLIGOZeroDetHighPower` curve.

| maximum pointwise error | mismatch | `sqrt(2 x mismatch)` | understated by |
|---|---|---|---|
| `0.5` rad | `2.07e-3` | `0.064` rad | `7.8` |
| `1.0` rad | `7.36e-3` | `0.121` rad | `8.2` |

The inferred rms is about eight times smaller than the peak error. The factor is set by
the fraction of the signal the error occupies, not by its size, so it barely moves when
the error doubles.

Checked in `scripts/check_waveform_pitfalls.py`: `check_the_rms_read_off_a_mismatch_understates_a_local_error`.

The converse also holds. A phase difference that looks alarming on a plot may be
unobservable: an error accumulated slowly across the whole inspiral is partly degenerate
with a shift in coalescence time and phase, which the match maximises over, so it is
removed before the mismatch is computed. A large `dphi(t)` curve and a small mismatch are
not in conflict, and neither is the reverse.

## Symptoms

- An accuracy claim of the form "accurate to `X` radians" with no statement of where.
- A model whose mismatch is excellent and whose remnant properties or ringdown parameters
  are wrong, which indicates a localized error.
- Two models agreeing in mismatch and disagreeing visibly on a phase-difference plot.
- A mismatch that improves when the error is spread out rather than reduced.

## Correct practice

- **Report the pointwise phase difference as a function of time or frequency**, not only
  an integrated number.
- When the application is sensitive to a specific epoch, such as ringdown parameter
  extraction or remnant recoil, weight the comparison to that epoch rather than over the
  band.
- Treat `sqrt(2(1-M))` as a lower bound on the peak error, never as an estimate of it.
- Check whether a phase difference survives maximisation over time and phase before
  quoting it as a disagreement.

## Related

[[lisa-waveform-accuracy-gap]] converts mismatch requirements into rms dephasings and is
explicit that they are rms; this pitfall arises when that qualifier is dropped.
The remnant case is
`skills/knowledge/03_waveform_modelling/equatorial_asymmetry_and_the_recoil.md`, where a
model accurate to a percent in mismatch had a `70 %` median recoil error.

## Sources

Derived here, reproduced by `scripts/check_waveform_pitfalls.py`.
