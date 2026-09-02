---
id: quasi-keplerian-eccentricities
title: The three eccentricities, and which quantities are gauge invariant
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["532", "538", "541", "542", "548a"]
requires: [eccentricity-evolution, pn-order-counting]
used_by: []
checks: scripts/check_pn_structure.py
---

## Purpose

Settle what "the eccentricity" means beyond Newtonian order. It means three
different numbers, none of which is gauge invariant, and the ambiguity is a named
open item in `gw-conventions-crosswalk`.

## The quasi-Keplerian parametrization

A post-Newtonian eccentric orbit is **doubly periodic**: the radial and angular
motions have different periods, so the orbit precesses. [`B` Sec. 3.5.1] Capturing
that requires more parameters than a Kepler ellipse, and the standard scheme is the
quasi-Keplerian parametrization, which at 3PN carries the orbital elements

```
a_r, e_r, e_t, e_phi, f_t, g_t, i_t, h_t, f_phi, g_phi, i_phi, h_phi
                                                              [B Secs. 3.5.1, 3.5.2]
```

**Three separate eccentricities appear**, and they are not equal beyond Newtonian
order:

| Symbol | Appears in |
|---|---|
| `e_r` | the **radial** motion |
| `e_t` | the **time** or Kepler equation |
| `e_phi` | the **angular** motion |

At Newtonian order all three reduce to the single Kepler eccentricity `e` of
[[eccentricity-evolution]]. **The splitting is a post-Newtonian effect, not a
choice.**

## What is gauge invariant and what is not

`B` is explicit, and this is the operative sentence:

> Besides the very useful gauge-invariant quantities `n`, `K` and `x`, the other
> orbital elements `a_r, e_r, e_t, e_phi, f_t, g_t, i_t, h_t, f_phi, g_phi, i_phi,
> h_phi` parametrizing Eqs. (532) and (538) **are not gauge invariant**; their
> expressions in terms of `epsilon` and `j` depend on the coordinate system in use.

[`B` Sec. 3.5.2]

| Gauge invariant | Gauge dependent |
|---|---|
| `n`, the radial frequency | `a_r` and all three eccentricities |
| `K`, the periastron advance | every remaining orbital element |
| `x = (G m Omega / c^3)^(2/3)` | |

**So a quoted eccentricity is meaningless without its coordinate system.** `B`
gives `e_t` explicitly in **modified harmonic (MH)** coordinates [`B` Eq. (542)]
and refers to Memmesheimer et al. and Arun et al. for the full expressions in both
MH and **ADM** coordinates. The two differ.

`B` repeats the warning where it matters most, noting that results are expressed
in terms of a gauge-invariant variable "and the time eccentricity `e_t` which
however is gauge dependent". [`B` Sec. 3.5.3]

## Which one the flux is written in

The eccentric energy flux of `B` Eq. (547), whose Newtonian coefficient `I_0` is
the Peters and Mathews enhancement factor of
[[peters-mathews-enhancement]], is written in terms of **`e_t` in MH
coordinates**:

```
I_0 = ( 1 + (73/24) e_t^2 + (37/96) e_t^4 ) / (1 - e_t^2)^(7/2)   [B Eq. (548a)]
```

At Newtonian order the distinction is invisible, which is exactly why it is easy to
carry an MH `e_t` into an expression that wanted an ADM one, or a numerical-relativity
eccentricity, and see nothing wrong until the PN corrections matter.

## Failure modes

1. **Quoting an eccentricity without its definition and coordinate system.** There
   are at least three definitions and at least two coordinate systems in common
   use.
2. **Assuming `e_r = e_t = e_phi` beyond Newtonian order.** They differ at 1PN.
3. **Feeding an ADM `e_t` into an MH expression**, or either into a
   numerical-relativity eccentricity estimator, which uses yet another definition.
4. **Treating the eccentricity as a measured, physical quantity.** It is gauge
   dependent. The invariants are `n`, `K` and `x`.
5. **Assuming the Newtonian Peters results of [[eccentricity-evolution]] carry a
   well-defined `e` at PN order.** They define `e` only at Newtonian order, which
   is where they are valid.
6. **Ignoring periastron advance.** The orbit is doubly periodic; a single period
   does not describe it, and `K` is the invariant that measures the difference.

## Boundary of this source

`B` Sec. 3.5 gives the parametrization to 3PN and the averaged fluxes. It refers
elsewhere for the full orbital elements in both coordinate systems. Eccentric
waveform models, the mapping between PN and numerical-relativity eccentricity
definitions, and eccentricity estimators used in data analysis are outside this
paper and remain, as far as this repository is concerned, unsettled.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Secs. 3.5.1, 3.5.2,
3.5.3, Eqs. (532), (538), (541), (542), (548a). Full orbital elements attributed
there to Memmesheimer et al. (2004) and Arun et al. (2008a).
