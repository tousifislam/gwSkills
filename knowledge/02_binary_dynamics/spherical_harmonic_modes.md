---
id: spherical-harmonic-modes
title: The h_lm modes, their conventions, and the parity rule
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["183", "184", "185", "186", "187", "188", "489", "490"]
requires: [inclination-and-polarization-amplitudes, gw-polarizations]
used_by: [gw-polarizations-and-modes]
checks: scripts/check_spherical_modes.py
---

## Purpose

Fix the convention chain that turns a waveform into `(l, m)` modes, which is the
interface between post-Newtonian theory, numerical relativity and every waveform
model in use. Nearly every step of it carries a sign or normalization that is
conventional.

## The convention chain

**1. Polarizations from a triad.** With `(N, P, Q)` an oriented orthonormal triad
and `N` the propagation direction,

```
h+ = (1/2) (P_i P_j - Q_i Q_j) h^TT_ij                       [B Eq. (183a)]
hx = (1/2) (P_i Q_j + P_j Q_i) h^TT_ij                       [B Eq. (183b)]
```

`B` fixes `P` and `Q` along the major and minor axes of the orbit projected onto
the sky, with **`P` oriented toward the ascending node**, the point where the
bodies cross the sky plane moving toward the observer. The ascending node for body
1 is the origin of the phase. The inclination `i` is between the line of sight and
the **orbital angular momentum**, with `0 <= i <= pi`. [`B` footnote 90]

**2. Spin-weighted harmonics of weight `-2`:**

```
Y^lm_-2 = sqrt((2l+1)/(4 pi)) d^lm(theta) e^(i m phi)        [B Eq. (184a)]
```

with `d^lm` the finite sum of `B` Eqs. (184b), (184c). **[verified]** against the
standard closed forms and for orthonormality.

**3. The decomposition:**

```
h+ - i hx = SUM_{l=2}^inf SUM_{m=-l}^{l}  h^lm  Y^lm_-2(theta, phi)  [B Eq. (185)]

h^lm = INT dOmega ( h+ - i hx ) conj(Y^lm_-2)                [B Eq. (186)]
```

**It is `h+ - i hx`, with weight `-2` harmonics.** The opposite pairing,
`h+ + i hx` with weight `+2`, is also in use and **conjugates every mode**. See
`gw-conventions-crosswalk` axis 9.

**4. Relation to the radiative moments:**

```
h^lm = -(G / (sqrt(2) R c^(l+2))) ( U_lm - (i/c) V_lm )       [B Eq. (187)]
```

with `U_lm`, `V_lm` the radiative **mass** and **current** moments in non-STF form,
related to the STF moments by `B` Eqs. (188a), (188b).

**5. The normalization used for comparisons:**

```
h^lm = (2 G mu x / (R c^2)) sqrt(16 pi / 5)  H^lm  e^(-i m psi)   [B Eq. (490)]
```

with `psi` the gravitational-wave **half** phase, and `H^22` conventionally
starting at **1** at Newtonian order.

**[verified]**: with `H^22 = 1`, summing the `(2, +-2)` modes reproduces the
inclination formulas of [[inclination-and-polarization-amplitudes]] exactly, at
every inclination. That is a full loop from Blanchet's conventions back to the
quadrupole result of layer 01.

`H^lm` is **complex beyond leading order**. `H^22` carries imaginary terms from
2.5PN onward, so the modes receive both amplitude and phase corrections, and
`|H^lm|` is not the whole story.

## The parity rule

For **planar** binaries:

```
h^lm = -(G / (sqrt(2) R c^(l+2))) U_lm      when l + m is EVEN   [B Eq. (489a)]
h^lm = +(G / (sqrt(2) R c^(l+3))) i V_lm    when l + m is ODD    [B Eq. (489b)]
```

**A mode with `l + m` even is sourced entirely by the mass multipole; a mode with
`l + m` odd entirely by the current multipole.** [`B` Sec. 3.4.5, proof attributed
to Faye et al. 2012]

**The validity condition is planarity, not circularity.** `B` is explicit: the rule
holds "regardless of the orbit being quasi-circular or elliptical", and the only
requirement is that the motion stays in a fixed plane. That is satisfied by
non-spinning bodies, and equally by **spins aligned or anti-aligned** with the
orbital angular momentum, since there is then no orbital precession.

**It fails for precessing binaries.** That is the one case that matters and the one
people forget.

## The rule people confuse it with

**`l + m` parity and `m` parity are different statements.**

For an **equal-mass non-spinning** binary, all **odd-`m`** modes vanish, because the
current moments are odd under exchanging the bodies and so carry a factor of the
mass difference. Measured with `IMRPhenomTHM`: **[verified]**

| Mode | `m` | `l+m` | Equal mass | `q = 3` |
|---|---|---|---|---|
| `(2,2)` | even | even | `1` | `1` |
| `(2,1)` | odd | odd | **`0`** | `0.158` |
| `(3,3)` | odd | **even** | **`0`** | `0.214` |
| `(4,4)` | even | even | `0.054` | `0.079` |
| `(5,5)` | odd | odd | **`0`** | `0.035` |

**`(3,3)` has `l + m = 6`, which is even, so by the parity rule it is
mass-sourced. It still vanishes for equal masses, because `m` is odd.** The two
rules answer different questions: parity says *which moment sources the mode*,
`m` parity says *which modes survive the equal-mass symmetry*.

Note also that at `q = 3` the `(3,3)` mode is **21 percent** of `(2,2)`. Higher
modes are not a small correction away from equal mass.

## The reflection symmetry

For non-precessing systems,

```
h^(l,-m) = (-1)^l  conj( h^lm )
```

**[verified]** to machine precision for every mode of a `q = 3` non-spinning
binary. This is why codes store only `m > 0` and why a code that stores all modes
and gets this wrong doubles its error rather than cancelling it.

## Failure modes

1. **Mixing the `h+ - i hx` and `h+ + i hx` conventions**, equivalently weight
   `-2` and `+2`. Every mode is conjugated. `gw-conventions-crosswalk` axis 9.
2. **Applying the `l + m` parity rule to a precessing binary.** It requires planar
   motion.
3. **Assuming the parity rule fails for eccentric orbits.** It does not; only
   planarity matters.
4. **Confusing `l + m` parity with `m` parity.** `(3,3)` is mass-sourced and still
   vanishes for equal masses.
5. **Neglecting higher modes away from equal mass.** At `q = 3`, `(3,3)` is 21
   percent of `(2,2)`.
6. **Treating `H^lm` as real.** It is complex from 2.5PN.
7. **Quoting an inclination without saying it is measured from the orbital angular
   momentum**, or a phase origin without saying it is the ascending node.
8. **Dropping the `sqrt(16 pi/5)` or the factor of `2` in `B` Eq. (490).** The
   normalization is a convention and does not transfer between papers; check it
   against the leading-order amplitude, which is what
   [[inclination-and-polarization-amplitudes]] provides.

## Boundary of this source

`B` Sec. 3.4.5 gives `H^22` to 4PN and the other modes to lower order. This file
carries the conventions and the structural rules, not the series. The numerical
relativity mode conventions, which differ between catalogues, and the mapping
between them, remain open; see `gw-conventions-crosswalk`, which lists NR catalog
conventions as unsettled.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Secs. 2.4.1 and 3.4.5,
Eqs. (183)-(188), (489), (490) and footnote 90. The decomposition convention is
attributed there to Buonanno et al. (2007) and Kidder (2008), and the parity rule
to Faye et al. (2012).
