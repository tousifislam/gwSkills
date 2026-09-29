---
id: peters-mathews-enhancement
title: The Peters and Mathews eccentricity enhancement factor
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["12", "548a"]
requires: [quadrupole-luminosity, circular-binary-flux]
used_by: [eccentricity-evolution]
checks: scripts/check_eccentric_orbits.py
---

## Purpose

The orbit-averaged power of an eccentric binary is the circular result times
`f(e) = ( 1 + (73/24) e^2 + (37/96) e^4 ) / ( 1 - e^2 )^(7/2)`, which is 11.9 at the
Hulse-Taylor `e = 0.6171`.

## Core equation

```
<F> = (32/5) (G^4/c^5) mu^2 M^3 / a^5  ×  f(e)

f(e) = ( 1 + (73/24) e^2 + (37/96) e^4 ) / ( 1 - e^2 )^(7/2)
```

This is derived, and reproduced to `2e-12`, by evaluating [`B` Eq. (5)] on a Keplerian
ellipse and averaging over one orbital period, using exact closed-form third
derivatives of the quadrupole and Gauss-Legendre quadrature in eccentric anomaly.

`f(e)` is `B` Eq. (548a), the Newtonian coefficient `I_0` of the eccentric flux,
and it is the factor that appears in `B` Eq. (12) for the orbital-period decay.

`f(0) = 1`, recovering [[circular-binary-flux]].

The `(1-e^2)^(-7/2)` denominator also contributes `7/2` to the `e^2` coefficient, so

```
f(e) = 1 + (157/24) e^2 + (605/32) e^4 + O(e^6)
```

The numerator's `73/24` is therefore not the `e^2` expansion coefficient. Reading
`73/24 = 3.04` off the numerator understates the small-eccentricity
sensitivity by more than a factor of two; the correct coefficient is
`157/24 = 6.54`.

Checked in `scripts/check_eccentric_orbits.py`: `check_enhancement_factor`,
`check_enhancement_is_one_at_zero_eccentricity`.

## How large it gets

| `e` | `f(e)` | Interpretation |
|---|---|---|
| 0 | 1.00 | circular |
| 0.1 | 1.07 | negligible |
| 0.3 | 1.78 | |
| 0.5 | 4.88 | |
| 0.6171 | 11.9 | Hulse-Taylor B1913+16 |
| 0.9 | 1243 | |
| 0.99 | 1.4e6 | |

The divergence as `e -> 1` is `(1-e^2)^(-7/2)` and is physical: a nearly radial
orbit passes through a very deep, very fast periastron where almost all the
radiation is emitted. Checked in `scripts/check_eccentric_orbits.py`:
`check_enhancement_magnitudes`.

## Why the orbital average is essential

The instantaneous power varies strongly around an eccentric orbit. `f(e)` is the
period average, and only the average is meaningful for secular evolution. For a
highly eccentric binary the emission is a train of bursts at periastron rather than
a continuous wave, and the frequency content is spread over many harmonics of the
orbital frequency rather than concentrated at twice it. `f(e)` captures the total
power correctly and says nothing about that spectral structure.

## The Hulse-Taylor test

The orbital-period decay follows from `<F>` and Kepler's law [`B` Eq. (12)]:

```
<dP/dt> = -(192 pi / 5 c^5) ( 2 pi G / P )^(5/3)
          × m1 m2 / (m1 + m2)^(1/3) × f(e)
```

For B1913+16 with `m1 = 1.4414`, `m2 = 1.3867` solar masses, `P = 27906.98 s`,
`e = 0.6171`:

```
<dP/dt> = -2.40e-12                                            **[verified]**
```

matching the value `B` quotes and the observation that earned the 1993 Nobel Prize
(`check_hulse_taylor_period_decay`). This is the best numerical check in layer 02:
it connects the leading-order quadrupole
formula of layer 01 to a measured number with no free parameters. Without
`f(e) = 11.9` the prediction would be wrong by an order of magnitude.

## Inputs and output

Input: `m1`, `m2`, `a` (or `P`), `e`. Output: `<F>`, the orbit-averaged power.

## Assumptions and domain of validity

1. Everything from [[quadrupole-luminosity]]: Newtonian, leading PN order.
2. Keplerian orbit, held fixed over the averaging period. Consistent only while
   the decay per orbit is small.
3. The average is over exactly one orbital period.
4. `e` here is the Newtonian eccentricity of a Keplerian ellipse. At PN orders
   the eccentricity becomes gauge dependent and splits into `e_t`, `e_r`, `e_phi`;
   `B` Eq. (548a) is written with `e_t` in modified harmonic coordinates.

## Failure modes

1. **Ignoring `f(e)` for a system with modest eccentricity.** At `e = 0.3` it is already 1.78; eccentricity enters as `e^2`, so small `e` is negligible and moderate `e` is not.
2. **Using the circular formula for a periastron-dominated system.** At `e = 0.9` the error is a factor of 1243.
3. **Treating `e` as unambiguous beyond Newtonian order.** It splits into `e_t`, `e_r`, `e_phi`; see above.
4. **Inferring the spectrum from `f(e)`.** It gives total power only; an eccentric binary radiates into many harmonics.
5. **Applying the orbit average when the orbit decays appreciably in one period.** Near merger it does.
6. **Using `f(e)` with a mean anomaly average rather than a time average.** They differ; the correct weight is `dt`, which is `(r/a)` per unit eccentric anomaly.

## Boundary of this source

Newtonian order. `B` Eqs. (547), (548b)-(548d) carry the eccentric flux to 3PN with
`I_1`, `I_2`, `I_3`, attributed to Arun et al. (2008). The harmonic decomposition of
the power, which is in Peters & Mathews (1963) but not needed here, is not covered.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Eqs. (12) and (548a).
Originally Peters, P. C. and Mathews, J. (1963), *Phys. Rev.* **131**, 435. The
result is derived here rather than transcribed; see
`references/sources.md`.
