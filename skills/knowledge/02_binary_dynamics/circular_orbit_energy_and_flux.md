---
id: circular-orbit-energy-and-flux
title: The circular-orbit energy and flux series
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["377", "483"]
requires: [circular-binary-flux, pn-order-counting, tails-and-hereditary-integrals]
used_by: [taylor-approximants, taylor-approximants]
checks: scripts/check_energy_and_flux.py
---

## Purpose

The two series that generate everything else. Every Taylor approximant of
[[taylor-approximants]], and the TaylorF2 phase of [[taylor-approximants]], is
produced by combining these two through energy balance.

## The energy

With `x = (G m Omega / c^3)^(2/3)` and `nu = mu/m`, the centre-of-mass energy for
circular orbits is known to **4PN** [`B` Eq. (377)]:

```
E = -(mu c^2 x / 2) {
      1
    + ( -3/4 - nu/12 ) x
    + ( -27/8 + 19 nu/8 - nu^2/24 ) x^2
    + ( -675/64 + (34445/576 - 205 pi^2/96) nu - 155 nu^2/96 - 35 nu^3/5184 ) x^3
    + ( -3969/128
        + ( -123671/5760 + 9037 pi^2/1536 + 896 gamma_E/15 + 448/15 ln(16x) ) nu
        + ( -498449/3456 + 3157 pi^2/576 ) nu^2 + 301 nu^3/1728 + 77 nu^4/31104 ) x^4
    + O(1/c^10) }
```

**The `ln(16x)` at 4PN is the non-local tail term** entering the conservative
dynamics, exactly as [[pn-order-counting]] records. It is the first place a
hereditary effect appears in the energy rather than the flux.

`B` notes that the gauge constant `r_0'`, which is present in the intermediate
coordinate-dependent expressions, **cancels out** in this frequency-parametrised
form. That cancellation is the reason `x` is the right variable.

### The test-mass limit is exact

Setting `nu = 0` must reproduce the exact Schwarzschild circular-orbit energy,

```
E / (mu c^2) = (1 - 2x) / sqrt(1 - 3x) - 1
```

**[verified]** term by term through `x^5`: the coefficients `-1/2`, `3/8`, `27/16`,
`675/128`, `3969/256` agree exactly. This is the strongest single check available
on the transcription and on the series itself, and it is why the test-mass limit is
the first thing to try on any new PN result.

## The flux

The energy flux for circular orbits is known to **4.5PN** [`B` Eq. (483)]:

```
F = (32 c^5 / 5G) nu^2 x^5 {
      1
    + ( -1247/336 - 35 nu/12 ) x
    + 4 pi x^(3/2)
    + ( -44711/9072 + 9271 nu/504 + 65 nu^2/18 ) x^2
    + ( -8191/672 - 583 nu/24 ) pi x^(5/2)
    + [ 6643739519/69854400 + 16 pi^2/3 - 1712 gamma_E/105 - 856/105 ln(16x)
        + ( -134543/7776 + 41 pi^2/48 ) nu - 94403 nu^2/3024 - 775 nu^3/324 ] x^3
    + ( -16285/504 + 214745 nu/1728 + 193385 nu^2/3024 ) pi x^(7/2)
    + [ ... ] x^4
    + [ ... ] pi x^(9/2)
    + O(1/c^10) }
```

The leading term is the result of [[circular-binary-flux]], `F = (32/5)(c^5/G) nu^2
x^5`. **[verified]**

### Every half-integer order is a tail

**[verified]**: the coefficients at `x^(3/2)`, `x^(5/2)`, `x^(7/2)` and `x^(9/2)`
all carry an overall factor of `pi`, and the integer orders below 3PN do not.

That is not a coincidence. **The half-integer powers in the flux are the hereditary
contributions** of [[tails-and-hereditary-integrals]]:

| Order | Term | Origin |
|---|---|---|
| 1.5PN | `4 pi x^(3/2)` | **the leading tail** |
| 2.5PN | `-(8191/672 + 583nu/24) pi x^(5/2)` | higher-order tail |
| 3PN | `gamma_E` and `ln(16x)` in `x^3` | **tails of tails**, the first cubic process |
| 3.5PN, 4.5PN | `pi x^(7/2)`, `pi x^(9/2)` | further tails |

**The leading tail coefficient `4 pi` is independent of the mass ratio.** It is
pure propagation: the wave scattering off the total mass `M` of the system, so it
cannot depend on how that mass is divided. That is a useful sanity check on any
implementation.

## How they combine

Energy balance `dE/dt = -F` with these two series gives the frequency evolution.
Which way you combine, re-expand, invert or integrate them is the choice that
generates TaylorT1, T2, T3, T4 and F2. See [[taylor-approximants]], where the
consequences are measured.

## Assumptions and domain of validity

1. **Quasi-circular orbits, non-spinning.** Spin contributions are separate
   additive series; see [[spin-supplementary-conditions]].
2. **Adiabatic inspiral.** See [[circular-orbital-decay]].
3. **Point masses.** Tidal terms enter at 5PN with a large coefficient; see
   [[effacement-and-tidal-effects]].
4. `E` and `F` are known to **different orders**, 4PN and 4.5PN. Combining them
   consistently requires deciding where to truncate, and that decision is part of
   the approximant.
5. `B` expresses both in terms of the **same** `x`, the orbital frequency far from
   the source, which it notes agrees with the measurable GW frequency.

## Failure modes

1. **Truncating `E` and `F` at different effective orders without noticing.** They
   are known to 4PN and 4.5PN respectively.
2. **Dropping the `ln(16x)` terms.** They are physical, from tails, not
   regularization residue.
3. **Expecting the gauge constant `r_0'` in the frequency form.** It cancels; if
   it survives, the re-expansion was done wrong.
4. **Assuming the flux's half-integer terms are radiation reaction.** They are
   propagation tails.
5. **Expecting a mass-ratio dependence in the leading `4 pi` tail.** There is
   none.
6. **Testing a new PN result without checking the `nu -> 0` limit** against the
   exact Schwarzschild energy.
7. **Reading `x` as a coordinate separation.** It is a frequency variable, and
   that is what makes the result gauge invariant.

## Boundary of this source

`B` gives these for non-spinning quasi-circular orbits. The spin, eccentric and
tidal series are separate; the mode amplitudes are
[[spherical-harmonic-modes]]. The full 4PN and 4.5PN coefficients are printed in
`B`; only the structure and the low orders are reproduced here, since this file is
about how to read the series, not a substitute for it.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Eqs. (377) and (483),
Secs. 3.2.5 and 3.4.3. The energy is attributed there to a long list of
independent derivations; the 4.5PN flux to Blanchet et al. (2023).
