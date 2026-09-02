---
id: resummation-and-the-logarithm-trap
title: Freezing a logarithm before you Pade it costs a factor of three in waveform accuracy
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Nagar et al. (2025), arXiv:2407.04762
source_equations: ["6", "7"]
requires:
  - effective-one-body-foundations
used_by:
  - seobnrv5-construction
checks:
  - scripts/check_resummation.py
---

## Purpose

An EOB model is a set of truncated post-Newtonian series that have been resummed, and
the resummation is where the accuracy actually comes from. **Those series contain
logarithms, and the standard way of handling them turns out to be wrong in a way that
is invisible at the order the series was built from and wrong at the first order
beyond it.** This file derives the mechanism, which is a general trap and not an EOB
one, and gives what fixing it was worth.

## The structure

The EOB radial potentials are polynomials in `u = 1/r` with logarithmic terms entering
at high post-Newtonian order. `NCG` Eqs. (6) and (7) write the 5PN forms as

```
A_5PN  =  A_poly(u)  +  A_log(u) log u
D_5PN  =  D_poly(u)  +  D_log(u) log u
```

with `A_log` and `D_log` polynomials starting at `u^5` and `u^4`. **Every coefficient
in the true series is linear in `log u`**, because that is the structure the
post-Newtonian expansion produces at these orders.

## The trap

The standard procedure, used throughout the earlier literature, is: **treat `log u` as
a constant, build a Pade approximant in `u`, then substitute `log u` back in.**

That produces a function whose `u` coefficients are **rational in `log u`**, not linear.
Building the `(3,3)` Pade of a series with the structure above and re-expanding
**[verified]** symbolically:

| order | coefficient is a polynomial in `log u`? |
|---|---|
| `u^2` | yes |
| `u^5` | yes |
| **`u^7`** | **no, it is a rational function** |

Expanding that `u^7` coefficient in powers of `log u` gives powers
`0, 1, 2, 3, 4, ...` **[verified]**. **Powers of two and above are spurious**: the true
6PN coefficient is linear in `log u`, and the resummation has invented `log^2 u`,
`log^3 u` and an infinite tail beyond.

**The two procedures agree exactly through the order they were built from.** Both
reproduce the input series through `u^6` with zero residual **[verified]**. They differ
starting at `u^7`, **which is precisely the regime the resummation exists to supply**.
A resummation is a device for extrapolating a truncated series into the strong field;
if its first predicted order has the wrong analytic structure, the extrapolation is
compromised where it is being relied on and nowhere else.

## The fix

Split first, resum separately:

```
A  ->  Pade[A_poly](u)  +  Pade[A_log](u) log u
```

Every `u` coefficient is then linear in `log u` at every order **[verified]**, matching
the true structure, and the input series is still reproduced exactly.

## What it was worth

`NCG` re-derive `TEOBResumS-Dali` with consistent resummations of `A`, `D` and the
residual amplitude corrections `rho_lm` to `l = 8`, informed by `50` numerical-relativity
simulations with the same two flexibility parameters as before. Against `530`
spin-aligned SXS waveforms, `M = 10` to `200 M_sun` with Advanced LIGO noise:

| | median maximum unfaithfulness |
|---|---|
| previous resummation | `1.06e-3` |
| **consistent resummation** | **`3.09e-4`** |

**A factor of `3.4`** **[verified]**, from a bookkeeping change with no new physical
information, no new calibration parameters, and no new numerical-relativity input.

Applying the single-source criterion of [[waveform-accuracy-requirements]],
`1 - M <~ 1/rho^2`: the improvement moves the usable signal-to-noise from `31` to `57`
**[verified]**, so **the same model becomes trustworthy over a volume `6.4` times
larger**.

The worst case is `6.80e-3`, an equal-mass equal-spin configuration at `chi ~ 0.998`,
and only five of the `530` exceed `5e-3`, four of them equal-mass with spins above
`0.98`. **The residual difficulty is concentrated at near-extremal aligned spin**, which
is where the horizon is closest to the light ring and the resummation is working
hardest.

## Inputs and output

Input: a truncated series in `u` whose coefficients contain logarithms, and a choice of
Pade order. Output: a resummed function. **The split is not unique**: `A_log` must
itself be resummed, and `NCG` choose a Pade for it too, so the procedure removes a
definite error rather than removing all arbitrariness.

## Assumptions and domain of validity

The demonstration here uses a toy series with the same log structure as the 5PN
potentials, not the potentials themselves, so it establishes the mechanism and not the
size of the effect in `TEOBResumS`. The size is `NCG`'s measurement. The argument
assumes the true series has coefficients linear in `log u` at the orders concerned,
which holds at 5PN and fails at high enough order where `log^2` terms genuinely appear;
above that order the split must be generalized.

## Conventions

`u = 1/r` in EOB rescaled coordinates, `u_c` the centrifugal version used for spinning
systems. Pade orders are `(numerator, denominator)`. `NCG` denotes Nagar, Chiaramello,
Gamba et al.

## Failure modes

1. **Padeing a series with frozen logarithms.** The trap this file is about. It is
   silent at the input order and wrong beyond it.
2. **Testing a resummation by re-expanding to the input order.** Both procedures pass
   that test identically **[verified]**. The test that distinguishes them is the
   analytic structure of the first order *beyond* the input.
3. **Assuming the problem is confined to EOB.** Any Pade, Chebyshev or continued-fraction
   resummation of a series containing logarithms has it. The fix is always to separate
   by log power before resumming.
4. **Treating this as a small correction.** A factor of `3.4` in mismatch is a factor of
   `1.85` in usable signal-to-noise and `6` in volume.
5. **Expecting the fix to help uniformly.** The gain is in the median. The worst cases,
   at near-extremal spin, remain near `7e-3`.
6. **Comparing the `3.09e-4` median against another model's quoted number.** It is a
   median of maxima over a mass range, against a specific catalogue and noise curve.
   [[eob-waveform-models]] records why those quantities are not interchangeable.
7. **Assuming more Pade order is better.** A higher-order Pade of a frozen-log series
   has more spurious log powers, not fewer.

## Boundary of this source

`NCG` identify the problem, implement the split for `A`, `D` and `rho_lm`, and measure
what it buys. **They do not exhibit the spurious powers**, which is done here
symbolically, and they do not treat the orders at which genuine `log^2` terms appear.
The paper covers spin-aligned and eccentric planar binaries and scattering; precession
is outside it, and so is any statement about whether the same fix helps `SEOBNR`, which
uses different resummations.

## Source

Nagar, A., Chiaramello, D., Gamba, R., Albanesi, S., Bernuzzi, S., Fantini, V.,
Panzeri, M. and Rettegno, P. (2025). "Effective-one-body waveform model for
noncircularized, planar, coalescing black hole binaries II: high accuracy by improving
logarithmic terms in resummations." arXiv:2407.04762v2. Secs. II A, Eqs. (6), (7).
**Open access.** See `references/sources.md`.
