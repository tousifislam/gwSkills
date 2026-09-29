---
id: mismatch-in-practice
title: A mismatch below a thousandth is usually measuring the time grid
layer: 07_detection_and_inference
version: 0.1.0
maturity: validated
primary_source: numerical experiment against PyCBC and LALSuite 7.26
source_equations: []
requires:
  - matched-filtering-optimality
used_by: []
checks:
  - scripts/check_mismatch_practice.py
---

## Purpose

`matched_filtering_optimality.md` derives the noise-weighted inner product and the
optimal signal-to-noise ratio; mismatch is how they are used in practice. With PyCBC
defaults, the discrete time grid sets a mismatch floor of about `1.7e-3`, the choice
of `f_low` moves a mismatch by `23x`, and a PSD cut above the match's `f_low` returns
`nan`. Every result here is established by numerical experiment.

## Core relations

For a signal recovered with a mismatched template:

```
recovered SNR / optimal SNR   =  match
fractional SNR loss           =  1 - match  =  mismatch
fractional event rate loss    =  1 - match^3
```

as an identity across template offsets from `0.1` to `2.0 M_sun`. The
cube is because detection volume goes as the cube of signal-to-noise.

This fixes the conventional thresholds:

- **Match `>= 0.97`** gives `1 - 0.97^3 = 8.7%` rate loss, the usual ten percent
  budget.
- **Mismatch `< 1/(2 rho^2)`** is the standard indistinguishability criterion, which
  at `rho = 25` is `8e-4`, below the floor described next.

Checked in `scripts/check_mismatch_practice.py`: `check_rate_loss_identity`.

## The discrete time-grid floor

`match` maximizes over time shift by inverse-FFTing the correlation, so by default it
samples only offsets on the discrete sample grid. A waveform offset by a fraction
of a sample cannot be aligned, and the residual appears as mismatch unrelated to the
waveform.

Shifting a waveform by a known amount at `dt = 2.44e-4 s`:

| shift | default | `subsample_interpolation=True` |
|---|---|---|
| exactly `53 dt` | 0.0 | 0.0 |
| `53.2 dt` | `2.8e-4` | `4.7e-6` |
| `53.5 dt`, worst case | `1.7e-3` | `2.3e-5` |

The default floor is about `1.7e-3` at half-sample offset, and sub-sample
interpolation improves it by roughly `75x`.

Any mismatch quoted below about `1e-3` at default settings is therefore measuring the
time grid. A median mismatch at the `1e-4` level means either interpolation was on, or
the sample rate was high enough to push the floor down, or the number is an artefact.

The floor is largest at half-sample offset and zero on-grid, so across a parameter
sweep it varies erratically and looks like scatter rather than bias, which is why
it survives review.

Checked in `scripts/check_mismatch_practice.py`: `check_discrete_time_grid_floor`.

## The lower cutoff usually dominates

Mismatch between two `IMRPhenomD` waveforms differing by `0.5 M_sun` in `m1`, same
PSD, varying only the lower cutoff:

| `f_low` | mismatch |
|---|---|
| 20 Hz | `2.32e-2` |
| 30 Hz | `6.18e-3` |
| 50 Hz | `2.11e-3` |
| 80 Hz | `9.86e-4` |

This is a factor of 23 across a routine range of choices, because the inspiral carries
most of the distinguishing phase and lowering `f_low` adds cycles.

The upper cutoff usually does not matter provided it sits above merger: for a
`30 + 20 M_sun` system the mismatch is stable to five digits from 400 Hz to 2048 Hz.
For lighter systems, or models differing in the ringdown, it will.

A mismatch must be quoted with its `f_low`, `f_high` and PSD.

Checked in `scripts/check_mismatch_practice.py`: `check_flow_dominates`, `check_fhigh_insensitive_above_merger`.

## PSD construction

The PSD's own low-frequency cutoff must be at or below the match's `f_low`.
Building `aLIGOZeroDetHighPower(flen, df, 20.0)` and calling `match` with
`low_frequency_cutoff=15.0` returns `nan`, because the PSD is exactly zero below
20 Hz and the inner product divides by it; building the same PSD at `f_low = 10`
gives a finite `4.03e-2`. A `nan` mismatch is almost always this, not a waveform
problem.

The PSD, both waveforms and the frequency grid must share `delta_f`. PyCBC raises an
error rather than interpolating.

Checked in `scripts/check_mismatch_practice.py`: `check_psd_cutoff_above_match_cutoff_gives_nan`.

## Inputs and output

**Input**: two frequency-domain waveforms resized to a common length, a PSD on the
same grid, and the band `(f_low, f_high)`.
**Output**: a match in `[0,1]` and the index of the maximizing time shift.

```python
flen = int(f_nyquist / df) + 1
psd = aLIGOZeroDetHighPower(flen, df, psd_flow)      # psd_flow <= f_low
m, index = match(h1, h2, psd=psd,
                 low_frequency_cutoff=f_low,
                 high_frequency_cutoff=f_high,
                 subsample_interpolation=True)
```

## Conventions

`sigmasq` uses `norm = 4.0 * delta_f` over non-negative frequencies and takes the real
part, consistent with the one-sided PSD convention of
`matched_filtering_optimality.md`, checked against LALSuite 7.26.

`match` maximizes over time and phase; `overlap` does neither. A two-waveform
match is not a fitting factor, which is a maximization over a whole bank.

Checked in `scripts/check_mismatch_practice.py`: `check_self_match_and_amplitude_invariance`, `check_overlap_versus_match`, `check_sigma_scales_as_inverse_distance`.

## Align before you compare, and compare the complex waveform

A waveform mode carries no absolute phase and no absolute time origin. Both are
conventions of whoever produced it: a numerical-relativity run, a surrogate and a
post-Newtonian expression will disagree on each even when they describe the same
binary. Before any time-domain comparison, residual plot or phase-difference figure,
the standard practice is therefore to fix that freedom at a reference epoch, by
choosing the time shift and constant rotation that align the two waveforms either

- **over an early window**, typically a few hundred `M` of inspiral, where the
  frequency evolves slowly and the alignment is robust, or
- **at merger**, setting `t = 0` at the amplitude peak and `phi(t_peak)` equal for
  both.

The chosen epoch changes what a residual plot shows, so it belongs in the caption.

In the frequency domain `match` does this alignment, but only on the complex
waveform. Rotating a complex frequency-domain waveform by a constant
phase and matching it against the original returns exactly `1`: the maximization
absorbs the rotation completely.

Comparing only the real parts does not absorb it. Feeding `Re h` and
`Re(h e^{i psi})` into `match` as two real time series leaves a residue, because the
real part mixes the positive and negative frequency content and the two no longer
differ by a single overall phase. For a `30 + 20 M_sun` `IMRPhenomTHM` waveform,
20 to 1024 Hz, aLIGO ZeroDetHighPower:

| comparison | mismatch |
|---|---|
| complex, any rotation | `0` exactly |
| real parts, `psi = 0` | `~1e-16` |
| real parts, mean over `psi` | `4.7e-4` |
| real parts, worst case at `psi = pi/2` | `9.5e-4` |

A pipeline that scores `Re h` against `Re h_ref` is therefore partly scoring the
absolute phase, at the `1e-3` level, the same order as the time-grid floor above.
If the model being tested cannot predict that absolute phase, as when it is a function
of intrinsic parameters alone, this contribution is irreducible for that model and sets
a floor on any accuracy claim. Quote the phase-aligned number alongside the raw one, or
compare the complex waveforms and let `match` maximize over phase.

Checked in `scripts/check_mismatch_practice.py`: `check_real_part_comparison_leaks_constant_phase`.

## Failure modes

1. **Quoting a mismatch below `1e-3` without sub-sample interpolation.** It is measuring the time grid.
2. **Quoting a mismatch without its `f_low`.** It can move the answer by `23x`.
3. **Using `overlap` where `match` was intended**, producing phase-dependent noise.
4. **Calling a two-waveform match a fitting factor.**
5. **Reading a low mismatch as amplitude accuracy.** Match is amplitude-blind by construction, since it normalizes both waveforms.
6. **Debugging a `nan` mismatch as a waveform problem** when the PSD's `f_low` exceeds the match's.
7. **Comparing against a published mismatch computed with a different PSD or band.**
8. **Claiming indistinguishability at `mismatch < 1/(2 rho^2)` for high `rho`** while sitting on the default time-grid floor. At `rho = 25` the criterion is `8e-4` and the floor is `1.7e-3`.
9. **Measuring against a numerical-relativity waveform at default settings.** SXS quotes a truncation mismatch of `~1e-4`, 17 times below this floor, so the default settings cannot resolve the reference's own error. See `skills/knowledge/10_numerical_relativity/catalogue_error_budgets.md`.

## Boundary of this source

These are properties of the tools, established by experiment against one version of
PyCBC and LALSuite 7.26, and they can change between releases. The inner product and
the optimality of matched filtering are derived in
`matched_filtering_optimality.md`. Template bank placement, effectualness over a
bank, and the relation between mismatch and parameter bias are not covered.

## Source

Numerical experiment against PyCBC and LALSuite 7.26, reproduced in
`scripts/check_mismatch_practice.py`. The theory this rests on is derived from open
sources in `matched_filtering_optimality.md`. Closed-source textbook treatments of
matched filtering are not used.
