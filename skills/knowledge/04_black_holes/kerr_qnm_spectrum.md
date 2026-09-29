---
id: kerr-qnm-spectrum
title: The Kerr spectrum, Zeeman splitting, and the mirror-mode trap
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: berti-cardoso-starinets-2009
source_equations: ["94", "95"]
requires: [schwarzschild-qnm-spectrum, quasinormal-mode-definition]
used_by: [black-hole-spectroscopy]
checks: scripts/check_quasinormal_modes.py
---

## Purpose

Rotation splits the Kerr QNM spectrum by `m`, non-linearly at high spin, and every
mode has a mirror partner at `-conj(omega)`, the convention `BCS` calls
"a source of some confusion".

## Rotation splits the spectrum

Rotation acts like a magnetic field on atomic energy levels, causing a Zeeman-like
splitting of the QNM frequencies by `m` [`BCS` Sec. 5.3]. At `a = 0` all `m` are
degenerate; as `a/M` grows, `m > 0` (co-rotating) modes move up in frequency and
`m < 0` (counter-rotating) modes move down.

Measured for the fundamental `l = 2` gravitational mode, `M omega_R`:

| `a/M` | `m=-2` | `m=-1` | `m=0` | `m=+1` | `m=+2` |
|---|---|---|---|---|---|
| 0.00 | 0.374 | 0.374 | 0.374 | 0.374 | 0.374 |
| 0.30 | 0.341 | 0.358 | 0.377 | 0.397 | 0.420 |
| 0.60 | 0.317 | 0.349 | 0.388 | 0.436 | 0.494 |
| 0.90 | 0.297 | 0.344 | 0.412 | 0.516 | 0.672 |
| 0.99 | 0.292 | 0.344 | 0.424 | 0.573 | 0.871 |

For low overtones and small `a/M` the splitting is roughly proportional to `m`, as
`BCS` notes intuition suggests. At high spin it is strongly non-linear: from
`a = 0` to `a = 0.99` the `m = +2` frequency more than doubles while `m = -2`
barely moves. This asymmetry makes the fundamental mode a sensitive spin
measurement.

Checked in `scripts/check_quasinormal_modes.py`: `check_zeeman_splitting`.

## The mirror-mode trap

The angular problem is the spin-weighted spheroidal harmonic equation, and for
`a omega != 0` there is no closed form for the separation constant or the
harmonics. The eigenvalues obey symmetries [`BCS` Sec. 5.3]:

```
(i)   sA_lm    = conj(sA_l,-m)
(ii)  -sA_lm   = sA_lm + 2s
(iii) if (omega, sA_lm) solves (s,l,m), then so does
      m -> -m,  omega -> -conj(omega),  sA_lm -> conj(sA_l,-m)
```

`BCS` writes that "these symmetries are usually a source of some confusion", and
gives a worked numerical example at `a = 0.6 M`, `s = -2`:

```
M omega_22  = +0.49404 - 0.08376 i    M omega_2,-2 = -0.49404 - 0.08376 i   [Eq. (94)]
M omega_22  = -0.31678 - 0.08889 i    M omega_2,-2 = +0.31678 - 0.08889 i   [Eq. (95)]
```

Every mode comes in a pair, at `omega` and at `-conj(omega)`, and which member a
code reports is a convention. The `qnm` package returns `+0.49404 - 0.08376 i` for
`m = +2` and `+0.31678 - 0.08889 i` for `m = -2`: it always returns the
positive-real-part branch. `BCS` Eq. (95)'s "`omega_22`" is the mirror of that,
`-conj` of the `m = -2` value, to `2e-5`.

`BCS` explains the practice: "it is customary to plot only the positive-frequency
part of the spectrum", since the symmetries supply the rest.

A `m = -2` frequency from one source and a `m = +2` frequency from another may
therefore differ by a conjugation and a sign, and both are correct. Before combining
frequencies from two codes, check which branch each returns. This is the layer 04
analogue of the polarization-angle problem in layer 01.

Checked in `scripts/check_quasinormal_modes.py`: `check_mirror_mode_relation`.

## Independent codes agree

LALSimulation's `SimIMREOBGenerateQNMFreqV2fromFinal` and the `qnm` package agree
on the `(2,2,0)` frequency and damping time to better than `1e-6` relative, across
`a/M = 0` to `0.9`, for a `60 M_sun` remnant:

| `a/M` | `f` (Hz) | `tau` (ms) |
|---|---|---|
| 0.0 | 201.24 | 3.322 |
| 0.3 | 225.93 | 3.369 |
| 0.6 | 266.06 | 3.528 |
| 0.9 | 361.69 | 4.556 |

The two use different methods, a fitting formula and Leaver's continued fraction,
and agree to six digits, so either code can be used for the fundamental mode.

Checked in `scripts/check_quasinormal_modes.py`: `check_two_codes_agree`.

## Failure modes

1. **Combining frequencies from two codes without checking the branch.** They may
   differ by `omega -> -conj(omega)`.
2. **Assuming the splitting is linear in `m`.** It is only for small `a/M` and low
   overtone.
3. **Using `a` as dimensionless.** `BCS` defines `a = J/M` in `[0, M]`, which
   carries units of mass; the dimensionless spin is `a/M` or `chi`.
4. **Expecting closed-form spheroidal harmonics.** There are none for
   `a omega != 0`; the angular and radial problems are coupled and must be solved
   together.
5. **Assuming spherical harmonics diagonalise the Kerr problem.** Spheroidal
   harmonics do, and the two differ at nonzero spin, so a spherical-harmonic mode
   decomposition of a Kerr ringdown mixes spheroidal modes.
6. **Reading `m` as the azimuthal index of a spherical harmonic mode of the
   waveform.** They coincide only at `a = 0`.

## Boundary of this source

`BCS` also covers the exceptional overtone `n = 6` that fails to approach the
superradiant critical frequency, the highly damped Kerr regime, and Kerr-Newman.
The mapping between spheroidal QNMs and the spherical-harmonic modes a waveform
model reports, which is where mode mixing enters, is not covered here.

## Source

Berti, Cardoso & Starinets (2009), arXiv:0905.2975, Sec. 5.3, Eqs. (94), (95).
Numerical values from the `qnm` package and LALSimulation.
