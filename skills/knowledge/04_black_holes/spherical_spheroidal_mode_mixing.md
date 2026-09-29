---
id: spherical-spheroidal-mode-mixing
title: Spherical-spheroidal mode mixing
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: berti-klein-2014
source_equations: ["4"]
requires: [kerr-qnm-spectrum, spherical-harmonic-modes]
used_by: [black-hole-spectroscopy]
checks: scripts/check_mode_mixing.py
---

## Purpose

Kerr perturbations separate in spheroidal harmonics, while waveform models and
numerical relativity report spherical harmonic modes; the two coincide only at zero
spin. At `a/M = 0.70` the `(2,2,0)` mode leaks `0.07103` of its amplitude into the
spherical `l = 3` harmonic, which dominates a weakly excited `(3,2)` mode.

## Why there are two bases

Kerr perturbations separate into a radial and an angular equation, and the angular
one is the **spin-weighted spheroidal** harmonic equation, whose solutions
`sS_lmn` depend on `c_lmn = a omega_lmn`. Since the frequency appears in the
angular equation, the basis depends on the mode being solved for, and on the spin.

At `a = 0` the spheroidal equation reduces to the spherical one and
`sS_lm -> sY_lm`. Everywhere else they differ.

Numerical relativity and every waveform model decompose the strain in
spin-weighted spherical harmonics, a fixed, spin-independent, orthonormal basis; see
`skills/knowledge/02_binary_dynamics/spherical_harmonic_modes.md`. The natural basis
for the source and the reporting basis for the waveform therefore differ.

## The mixing

To leading order in perturbation theory [Press and Teukolsky, `BK` Eq. (4)]:

```
sS_lm = sY_lm + SUM_{l' != l}  [ <s l' m| h_1 |s l m> / (l(l+1) - l'(l'+1)) ] sY_l'm
        + ...
```

A spheroidal harmonic is a superposition of spherical harmonics with the same `m`
but different `l`. Mixing is between different `l` at fixed `m`, never between
different `m`.

`BK` writes the exact coefficients as `mu^m_{l l' n'}`, the **spherical-spheroidal
mixing coefficients**, computed numerically for all `l <= 7` and `n' <= 7`. In the
Schwarzschild limit `mu = 1` for `l = l'` and `0` otherwise.

The leading-order formula is not accurate enough for practical use. `BK` reports
that its relative deviations for `m > 0` and `l != l'` are usually larger than 10
percent, and specifically 27 to 29 percent for `mu^2_{2 3 n'}`. Use the tabulated
coefficients, not Eq. (4) [`BK` footnote 1].

## How large it is

The fundamental `(l=2, m=2)` spheroidal mode expanded in spherical harmonics,
`|C_l'|`:

| `a/M` | `l'=2` | `l'=3` | `l'=4` |
|---|---|---|---|
| 0.00 | 1.00000 | 0.00000 | 0.00000 |
| 0.50 | 0.99901 | 0.04448 | 0.00154 |
| 0.70 | 0.99747 | 0.07103 | 0.00391 |
| 0.90 | 0.99346 | 0.11378 | 0.00999 |
| 0.99 | 0.98697 | 0.15969 | 0.01968 |

The expansion is diagonal at `a = 0` and the off-diagonal terms grow monotonically.
At realistic remnant spins the loudest mode leaks 7 to 11 percent of its amplitude
into the spherical `l = 3` harmonic.

Checked in `scripts/check_mode_mixing.py`: `check_mixing_vanishes_in_the_schwarzschild_limit`, `check_mixing_grows_monotonically_with_spin`, `check_normalisation_is_preserved`, `check_mixing_is_only_between_different_ell`.

## The (3,2) mode

`BK`'s stated motivation: using spherical harmonics rather than spheroidal ones
"induces significant mode mixing in numerical relativity simulations of black-hole
binary mergers", and

> This mixing is particularly evident in the `(l = 3, m = 2)` spin-weighted
> spherical harmonic mode, where the ringdown radiation is a superposition of the
> `omega_320` and `omega_220` modes.

`BK` records this was first noticed in numerical simulations, confirmed by several
groups, and then "proved beyond any reasonable doubt" to arise from spherical
harmonics containing a superposition of spheroidal ones.

The spherical `(3,2)` mode receives the intrinsic `(3,2,0)` spheroidal mode plus a
leak from the much louder `(2,2,0)`. At `a = 0.7` the leak coefficient is `0.071`,
so relative to an intrinsic `(3,2)` of amplitude `A_32 / A_22`:

| `A_32 / A_22` | leaked | intrinsic | leak / intrinsic |
|---|---|---|---|
| 0.05 | 0.0710 | 0.0495 | 1.44 |
| 0.10 | 0.0710 | 0.0989 | 0.72 |
| 0.20 | 0.0710 | 0.1979 | 0.36 |

For a weakly excited `(3,2)` the contamination is larger than the signal.

Checked in `scripts/check_mode_mixing.py`: `check_leak_can_exceed_the_intrinsic_signal`.

## The beating, and why it was subtle

Two modes at different frequencies in one channel beat. For a `60 M_sun` remnant:

| `a/M` | beat `Delta f` | beat period | `tau_220` | periods per damping time |
|---|---|---|---|---|
| 0.30 | 123.0 Hz | 8.13 ms | 3.37 ms | 0.41 |
| 0.70 | 122.0 Hz | 8.20 ms | 3.66 ms | 0.45 |
| 0.90 | 110.2 Hz | 9.08 ms | 4.56 ms | 0.50 |

By direct superposition, the measured envelope beat period is `8.19 ms` against a
predicted `8.20 ms`.

Less than half a beat cycle fits inside one damping time. The modulation is
predicted exactly, but the signal dies before a full beat completes, so in early
simulations the effect looked like a puzzle rather than an obvious two-tone
superposition.

Checked in `scripts/check_mode_mixing.py`: `check_beat_period_matches_the_frequency_difference`, `check_signal_dies_before_a_full_beat`.

## Consequences

1. **A "mode" in a waveform catalogue is a spherical mode**, and for a spinning
   remnant it is not a single quasinormal mode.
2. **Fitting the spherical `(3,2)` with one damped sinusoid fails**, and the
   failure looks like a bad fit or a spurious overtone rather than mixing.
3. **Spectroscopy is affected.** `black_hole_spectroscopy.md` notes the second mode
   used for no-hair tests is usually `l = m = 3`. Mixing at fixed `m` does not
   contaminate `m = 3` from `m = 2`, so the `(3,3)` channel is comparatively safe;
   the `(3,2)` channel is not.
4. **Mixing grows with spin**, so it is worst for the high-spin remnants that
   comparable-mass mergers produce.

## Assumptions and domain of validity

1. Linear perturbation theory on a stationary Kerr background; see
   [[quasinormal-mode-definition]].
2. `BK`'s tables cover `l <= 7`, `-l <= m <= l`, `0 <= n' <= 7`, and `j` up to
   `0.999`. Behaviour very close to extremality needs special treatment.
3. The coefficients depend on `n'`, so each overtone mixes differently. Values here
   are for `n' = 0`.
4. Mixing is a property of the **basis**, not of the excitation. It says how a
   spheroidal mode appears in a spherical decomposition, not how strongly it is
   excited.

## Failure modes

1. **Assuming a spherical `(l, m)` waveform mode is a single quasinormal mode.**
   For `a != 0` it is a superposition.
2. **Using the Press-Teukolsky leading-order formula for real coefficients.** `BK`
   measures 27 to 29 percent errors.
3. **Expecting mixing between different `m`.** It occurs only at fixed `m`.
4. **Fitting the spherical `(3,2)` with one damped sinusoid.** It contains the
   leaked `(2,2,0)` as well.
5. **Ignoring mixing at low spin because it is small.** It is zero only at
   `a = 0`, and merger remnants are not slowly spinning.
6. **Assuming mixing is the same for every overtone.** The coefficients carry
   `n'`.
7. **Treating a leaked mode as evidence of a physical higher harmonic.** The leak
   is a basis artefact.

## Boundary of this source

`BK` also computes the **spheroidal-spheroidal** mixing coefficients
`alpha^m_{l l' n n'}` and gives power-law fits in the spin for both sets. Neither
is reproduced here. The excitation amplitudes, which decide `A_32/A_22` for a real
merger, are a separate problem and are not in `BK`.

## Source

Berti, E. and Klein, A. (2014). "Mixing of spherical and spheroidal modes in
perturbed Kerr black holes." *Phys. Rev. D* **90**, 064012. arXiv:1408.1860. Open
access. Sec. II, Eq. (4), Sec. III A and footnote 1.

Mixing coefficients computed with the `qnm` package, which returns the
spherical-spheroidal decomposition alongside each frequency.
