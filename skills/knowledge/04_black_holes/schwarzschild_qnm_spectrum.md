---
id: schwarzschild-qnm-spectrum
title: The Schwarzschild quasinormal spectrum
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: berti-cardoso-starinets-2009
source_equations: ["83", "84", "85", "167"]
requires: [quasinormal-mode-definition]
used_by: [kerr-qnm-spectrum, black-hole-spectroscopy]
checks: scripts/check_quasinormal_modes.py
---

## Purpose

The fundamental gravitational mode of a non-rotating black hole,
`M omega = 0.3737 - 0.0890 i`, sets every ringdown estimate:
`f = 1.207 kHz (10 M_sun / M)` and `tau = 0.5537 ms (M / 10 M_sun)`.

## The fundamental mode

```
M omega = 0.3737 - 0.0890 i          s = 2, l = 2, n = 0
```

This agrees to four decimal places with an independent continued-fraction solver.
In physical units [`BCS` Eqs. (84), (85)]:

```
f    = omega_R / (2 pi) = 1.207 kHz  (10 M_sun / M)
tau  = 1 / |omega_I|    = 0.5537 ms  (M / 10 M_sun)
```

`scripts/check_quasinormal_modes.py` reproduces both. The rounded `omega_I = 0.0890` above
gives `0.5534 ms`; the unrounded `0.08896` gives `0.5537 ms`.

The frequency scales as `1/M` and the damping time as `M`, with no other mass scale
in the problem. A `60 M_sun` remnant rings at about `200 Hz` with `tau ~ 3.3 ms`,
so stellar-mass ringdowns sit in the ground-based band and supermassive ones in the
LISA band.

Other fundamental `l = |s|` modes [`BCS` Sec. 5.1]:

| Field | `s` | `l` | `M omega` |
|---|---|---|---|
| scalar | 0 | 0 | `0.1105 - 0.1049 i` |
| electromagnetic | 1 | 1 | `0.2483 - 0.0925 i` |
| gravitational | 2 | 2 | `0.3737 - 0.0890 i` |

The quality factor rises with spin-weight: gravitational modes are the longest
lived of the three.

Checked in `scripts/check_quasinormal_modes.py`: `check_schwarzschild_fundamental_modes`, `check_gravitational_mode_is_least_damped`, `check_frequency_and_damping_scalings`.

## Two branches and the algebraically special mode

The gravitational spectrum divides in two, separated by a nearly purely imaginary
mode located at

```
M omega_l ~ +- i (l-1) l (l+1) (l+2) / 12                     [BCS Eq. (83)]
```

which gives `2i` for `l = 2`, `10i` for `l = 3`, `30i` for `l = 4`.

This is the **algebraically special mode**, and it marks roughly the onset of the
highly damped regime. Its overtone index grows fast: `n = 9` at `l = 2`, `n = 41`
at `l = 3`, and larger still beyond, so the asymptotic regime becomes very hard to
probe numerically as `l` grows.

`BCS` notes that an almost purely imaginary QNM is unique to gravitational
perturbations; for scalar and electromagnetic fields the approach to the
asymptotic regime is monotonic. `BCS` then defines, "somewhat arbitrarily", weakly
damped as `n <~ 10` and highly damped as `n >> 10`.

Checked in `scripts/check_quasinormal_modes.py`: `check_algebraically_special_mode`.

## The highly damped limit

```
M omega -> 0.0437123 - i (2n + 1) / 8                         [BCS Eq. (167)]
```

For the imaginary part, the `n = 20` overtone matches `-(2n+1)/8` to 0.8 percent and
`n = 10` to 2.4 percent: convergence is real but slow.

The real part is asymptotically `l`-independent, and Hod noticed that
`0.0437123 ~ ln 3 / (8 pi)`; indeed `ln 3/(8 pi) = 0.0437124`. That numerical
coincidence launched a long line of work on black hole area quantization
[`BCS` Sec. 10.1], but it has never become a result: `BCS` records that the
conjecture "stumbled before the charged and rotating four-dimensional geometries".

The highly damped modes are irrelevant to observed ringdowns, which the fundamental
dominates.

Checked in `scripts/check_quasinormal_modes.py`: `check_highly_damped_imaginary_part`, `check_log_three_coincidence`.

## Failure modes

1. **Using `M omega` without converting.** `M` is in geometric units;
   `M_sun = 4.92549e-6 s`. See `skills/knowledge/01_fundamentals/conventions_and_units.md`.
2. **Quoting `f = 1.207 kHz` without its mass scaling.** It is for `10 M_sun`.
3. **Assuming the damping time shortens for heavier black holes.** It is
   proportional to `M`, so heavier means longer.
4. **Using the highly damped asymptotic for anything observable.** The fundamental
   dominates observed ringdowns.
5. **Assuming the `l = 2` spectrum is a single smooth branch.** It has two, split
   by the algebraically special mode.
6. **Extrapolating the `ln 3` coincidence to Kerr.** It does not carry over.
7. **Confusing `l = |s|` fundamentals across fields.** The gravitational `l = 2`
   value differs from the scalar one.

## Boundary of this source

`BCS` gives the full tables online and covers Reissner-Nordström, Kerr-Newman,
higher-dimensional and anti-de Sitter cases. Only the astrophysically relevant
asymptotically flat gravitational spectrum is carried here. Excitation amplitudes
are not part of the spectrum and are not covered.

## Source

Berti, Cardoso & Starinets (2009), arXiv:0905.2975, Sec. 5.1, Eqs. (83)-(85),
(167). Numerical values cross-checked against the `qnm` package (Leaver's method)
and LALSimulation.
