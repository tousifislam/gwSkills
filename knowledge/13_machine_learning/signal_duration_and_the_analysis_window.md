---
id: signal-duration-and-the-analysis-window
title: A one-second window on a ten-second chirp keeps 64 percent of the signal-to-noise, not 9
layer: 13_machine_learning
version: 0.1.0
maturity: provisional
primary_source: Cuoco, Cavaglia, Heng, Keitel & Messenger (2024), arXiv:2412.15046
source_equations: []
requires:
  - the-mlgwsc-benchmark
used_by: []
checks:
  - scripts/check_noise_and_duration.py
---

## Purpose

Machine-learning searches take a fixed-length window of strain, while the signal has
whatever duration the physics gives it. `CCHKM` Sec. 7.1 flags the mismatch, noting that
entrants trained on `1 s` inputs faced signals up to `12 s` long. **Read naively that is
a loss of eleven twelfths of the signal, and it is not.** This file computes what a
short window actually costs, and then shows why the same argument turns catastrophic
for third-generation detectors, where the review's own "roughly one day" is derivable
rather than quoted.

## Core equation: the Newtonian chirp time

The time from a frequency `f` to coalescence, for chirp mass `Mc`:

```
tau  =  (5 / 256)  ( G Mc / c^3 )^(-5/3)  ( pi f )^(-8/3)
```

The exponent is what matters. **Duration scales as `f^(-8/3)`**, so a factor of ten
lower in the starting frequency is a factor of `464` longer in band **[verified]**.

## What a one-second window costs

Signal-to-noise accumulates as `rho^2 = 4 Int |htilde|^2 / S_n df`, and for a chirp
`|htilde|^2` falls as `f^(-7/3)` while `S_n` rises steeply at low frequency. Both push
the accumulation towards merger. Computing the fraction of `rho^2` lying in the last
second, at `f_low = 20 Hz` with an analytic aLIGO zero-detuned high-power spectrum:

| `m1 = m2` | `Mc` | duration | fraction of `rho^2` | fraction of `rho` | fraction of volume |
|---|---|---|---|---|---|
| `7 Msun` | `6.09` | `10.8 s` | `0.64` | `0.80` | `0.51` |
| `10 Msun` | `8.71` | `6.0 s` | `0.77` | `0.88` | `0.68` |
| `20 Msun` | `17.4` | `1.9 s` | `0.94` | `0.97` | `0.92` |
| `35 Msun` | `30.5` | `0.7 s` | `1.00` | `1.00` | `1.00` |

**[verified]** with a self-contained analytic calculation, and cross-checked against
`IMRPhenomD` with `pycbc`'s `aLIGOZeroDetHighPower`, agreeing to `0.5 %` at the light
end and `1.3 %` at `20 Msun`.

**The naive reading is wrong by a factor of seven.** For the `7 Msun` case a one-second
window is `9.3 %` of the duration but keeps `64 %` of `rho^2`. The duration fraction and
the signal-to-noise fraction are simply different quantities, and only the second one
has consequences.

**This resolves the challenge result.** Sets 1 to 3 used masses from `10` to `50 Msun`,
where a `1 s` window keeps `77 %` to `100 %` of `rho^2`, so the window costs little and
the entries reached `95 %` of `PyCBC`'s distance. Set 4 extended down to `7 Msun`, where
the window costs up to half the volume for the lightest systems. **But the observed
deficit on set 4 was a factor of `2.74` in volume across the whole mass range**, and the
window can account for at most a factor of `2` at one edge of it. The window is a real
effect and a secondary one; the dominant term is real noise, as
`the_mlgwsc_benchmark.md` shows by a different route.

## Where the argument does turn catastrophic

Applying the same scaling to the low-frequency limit of future detectors, with
GW170817's `Mc = 1.188 Msun`:

| `f_low` | time in band |
|---|---|
| `20 Hz` | `165 s` |
| `10 Hz` | `1046 s` |
| `5 Hz` | `1.8 h` |
| `2 Hz` | `0.88 d` |
| `1 Hz` | `5.6 d` |

**[verified]**. `CCHKM` Sec. 7.1 states that GW170817 spent `O(100) s` in band and that
at Einstein Telescope's `2 Hz` a binary neutron star signal "could last for `~1 day`".
**Both numbers come out of the one formula above**, `165 s` and `0.88 d`, so the review's
day is derivable and not an estimate to be taken on trust.

The window problem is therefore not a fixed engineering annoyance but one that grows as
`f_low^(-8/3)` while the useful window length does not. **A network is not a filter that
integrates for as long as the signal lasts**, and the low-frequency sensitivity that
third-generation detectors are being built for is exactly what makes fixed-window
architectures inadequate.

## The same wall in the continuous-wave regime

`CCHKM` Sec. 7.4 records that the deepest all-sky continuous-wave searches would need
over `1e18` templates. At one microsecond per template that is `3.2e4` CPU-years
**[verified]**, so

**every wide-parameter-space continuous-wave search in existence is knowingly
suboptimal.** This is the review's own framing and it is a different situation from the
compact-binary case: there, machine learning competes against a method that is already
optimal, and can at best tie. Here there is a real and large gap between practice and
the fully coherent optimum, and any method that improves the sensitivity-per-operation
trade opens detection space. The trials factor is the other half: `1e18` templates at a
`1e-3` false alarm probability requires a per-template threshold of `9.5 sigma`, against
`6.0 sigma` for a compact-binary bank of `1e6` **[verified]**.

## Inputs and output

Input: a chirp mass, a low-frequency cutoff, and a noise curve. Output: a duration and a
distribution of `rho^2` over that duration. **The window length that matters is the one
at inference, not at training**, though the two are usually tied by the architecture.

## Assumptions and domain of validity

The chirp time is Newtonian and underestimates the true duration; post-Newtonian
corrections lengthen it, more so for higher masses and aligned spins, so the durations
above are lower bounds. The `rho^2` calculation uses the leading-order amplitude
`f^(-7/6)` and a single analytic noise curve; it is a scaling statement, not a
prediction for any particular detector configuration. Precession and higher modes
redistribute power and are ignored.

## Conventions

`f_low` is the analysis starting frequency, not the detector's calibration limit.
Duration is measured from `f_low` to coalescence. Volume fraction is the cube of the
`rho` fraction, valid at fixed detection threshold.

## Failure modes

1. **Quoting the duration fraction as the information fraction.** Wrong by a factor of
   seven in the case the review itself raises.
2. **Assuming the concentration is generic.** It follows from `|htilde|^2 ~ f^(-7/3)`
   *and* a steeply rising low-frequency noise curve. With a flat spectrum the same
   window keeps only `30 %` of `rho^2` **[verified]**, so the concentration is roughly
   twice as strong as the waveform alone would give. It is a property of the detector as
   much as of the signal.
3. **Applying these fractions to a binary neutron star.** They are computed for binary
   black hole masses. At `Mc = 1.188 Msun` a one-second window is hopeless, which is the
   whole content of the third-generation argument above.
4. **Using the Newtonian chirp time as a duration budget.** It is a lower bound. Sizing a
   buffer by it will truncate real signals.
5. **Assuming a longer window is strictly better.** It increases the input dimension and
   the number of noise realizations the network must learn to reject, so at fixed
   training data the sensitivity can fall.
6. **Extrapolating the continuous-wave template count to a compact-binary conclusion.**
   The two regimes differ in whether the optimum is reachable, which inverts where
   machine learning has room to help.
7. **Ignoring the trials factor when moving to a larger search space.** Going from `1e6`
   to `1e18` templates moves the required per-template threshold from `6.0` to
   `9.5 sigma`, which costs far more sensitivity than any algorithmic improvement is
   likely to return.

## Boundary of this source

`CCHKM` states the `1 s` against `12 s` mismatch, the `O(100) s` and `~1 day` durations,
and the `1e18` template count. **It computes none of them, gives no signal-to-noise
accounting for a truncated window, and does not note that its own two duration figures
follow from a single formula.** All of that is derived here. The review does not treat
architectures with explicit long-range structure, nor the memory cost of a long input,
and its coverage stops at works released by summer 2024.

## Source

Cuoco, E., Cavaglia, M., Heng, I. S., Keitel, D. and Messenger, C. (2024).
"Applications of machine learning in gravitational wave research with current
interferometric detectors." arXiv:2412.15046v1. Secs. 7.1, 7.4, 10, reporting Schaefer
et al. (2023) and Steltner et al. (2023). **Open access.** See `references/sources.md`.
