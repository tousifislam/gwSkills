---
id: overtone-start-time-dependence
title: Fitting later does not make the fit cleaner, it makes it worse conditioned
domain: ringdown
version: 0.1.0
severity: high
tempting_inference: Starting the fit later avoids the messy nonlinear merger, therefore a later start gives a more trustworthy ringdown measurement.
requires: [inverse-problems-and-non-uniqueness, excitation-factors, kerr-qnm-spectrum, quasinormal-mode-definition]
software: [qnm, qnmfits]
sources: [derived]
checks: scripts/check_ringdown_pitfalls.py
---

## Tempting inference

```
premise      the data near the peak contain nonlinear merger physics the model omits
premise      starting the fit later avoids that contamination
conclusion   therefore a later start time gives a cleaner measurement
                                                 ^ cleaner data, worse determined amplitudes
```

The premise is right: later data are cleaner in the sense intended. The conclusion fails
because contamination is not what limits an overtone measurement.

## Why it is wrong

The overtone damps faster than the fundamental, so starting later removes more of the
overtone than of the mode it must be separated from. The two-mode fit becomes nearly
degenerate: the design matrix loses rank as the start time advances, and the recovered
amplitudes become the ratio of two small numbers.

## The demonstration

Condition number of the linear amplitude fit at remnant spin `a = 0.69`, over a `50 M`
window beginning at `t_0`:

| `t_0` | `(2,2,0)+(2,2,1)` | `(2,2,0)+(3,3,0)` |
|---|---|---|
| `0` | `4.35` | `1.67` |
| `10 M` | `17.9` | `1.67` |
| `20 M` | `91.8` | `1.67` |
| `30 M` | `474` | `1.68` |

Between the peak and `t_0 = 20 M` the overtone fit degrades by a factor `21`; the
harmonic fit degrades by `1.00`, meaning not at all.

The cause is a damping time. The overtone's is `4.07 M` against the fundamental's
`12.32 M`, so by `t_0 = 20 M` the overtone has decayed through five of its own damping
times, and the fit still returns an amplitude.

Checked in `scripts/check_ringdown_pitfalls.py`: `check_starting_later_makes_the_overtone_fit_worse_conditioned`,
`check_the_cause_is_a_damping_time`.

This bears on the usual remedy. Varying the start time and checking stability is correct
practice, but instability is a symptom both of contamination early and of a well-posed
problem becoming ill-posed late. Amplitudes that drift as the start time advances may
reflect the conditioning rather than the physics.

## Symptoms

- Overtone amplitude falling steeply and smoothly with start time.
- Amplitude uncertainties growing much faster than the signal decays.
- Results that depend on the fit window length as well as its start.
- Stable answers for a higher harmonic and unstable ones for an overtone, in the same fit,
  which indicates conditioning rather than contamination.

## Correct practice

- **Compute the condition number of the fit** at the start time chosen. It needs no data,
  only the mode frequencies and the window.
- Report amplitudes as a function of start time, with the conditioning alongside, so a
  reader can see which regime a number came from.
- Prefer a well-separated harmonic where the source permits it, since its conditioning is
  flat in start time. However, [[black-hole-spectroscopy-programme]] derives the `(3,3)`
  amplitude vanishing at equal mass, so this route is unavailable where the overtone route
  is forced.
- Do not read start-time stability as sufficient evidence: a badly conditioned fit can be
  stably wrong.

## Related

[[excitation-factors]] establishes that fitted amplitudes depend on start time.
[[inverse-problems-and-non-uniqueness]] gives the mechanism.

## Sources

Derived here, mode frequencies from `qnm` 0.4.4 at `a = 0.69`. Reproduced by
`scripts/check_ringdown_pitfalls.py`.
