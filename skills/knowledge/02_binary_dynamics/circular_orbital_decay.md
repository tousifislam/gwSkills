---
id: circular-orbital-decay
title: Orbital decay, the chirp, and the coalescence time
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["11a", "12"]
requires: [circular-binary-flux, chirp-mass]
used_by: [pn-inspiral-phasing, matched-filtering-and-mismatch]
checks: scripts/check_orbital_decay.py
---

## Purpose

Feed the radiated power back into the orbit. This is where a binary stops being a
fixed source and starts to inspiral, and it produces the chirp that matched
filtering searches for.

## The balance argument

The orbit has Newtonian energy `E = -G mu M / (2a)` [`B` Eq. (11a)]. Energy
balance, `dE/dt = -F`, with `F` from [[circular-binary-flux]] gives

```
da/dt = -(64/5) (G^3/c^5) mu M^2 / a^3                         **[verified]**
```

In terms of the gravitational-wave frequency `f = Omega/pi`, in geometric units
`G = c = 1`:

```
df/dt = (96/5) pi^(8/3) M_c^(5/3) f^(11/3)                     **[verified]**
```

**[verified]** symbolically from `E(f)` and `F(f)`, and the result depends on the
component masses **only** through `M_c`. See [[chirp-mass]].

## The chirp

Integrating `df/dt` gives the leading-order inspiral in closed form:

```
f(t) = ( 5 / (256 (t_c - t)) )^(3/8) ( pi )^(-1) M_c^(-5/8) ... 
```

more usefully, the combination that is **linear in time**:

```
f^(-8/3)(t) = f^(-8/3)(0) - (256/5) pi^(8/3) M_c^(5/3) t       **[verified]**
```

**Plotting `f^(-8/3)` against time linearises the leading-order chirp**, and the
slope measures `M_c^(5/3)` directly. Curvature in that plot is the PN corrections.
This is the cheapest available diagnostic on an inspiral track.

## Coalescence time

Integrating `da/dt` from `a` to zero:

```
t_c = (5/256) (c^5/G^3) a^4 / ( mu M^2 )                       **[verified]**
```

**[verified]** exactly against numerical integration of `da/dt`.

The `a^4` is the single most important scaling in binary population studies: **a
factor of 2 in separation is a factor of 16 in merger time.** It is why only very
tight binaries merge within a Hubble time, and why the initial separation
distribution, not the mass distribution, controls the merger rate.

For a circular orbit the same result in terms of an initial GW frequency is
`t_c = (5/256) (pi f)^(-8/3) M_c^(-5/3)`, which follows from the `f^(-8/3)` law
above by setting `f(t_c) = infinity`.

## The adiabatic approximation

Everything here assumes the orbit is a slowly shrinking circle, so that `F` may be
computed on a fixed circular orbit and then used to evolve `a`. That requires

```
| (da/dt) / a |  <<  Omega
```

that is, the radiation-reaction timescale is long compared with an orbit. It holds
through almost the entire inspiral and fails at the very end, near the innermost
stable circular orbit. **The approximation does not fail gradually and then
break; it fails at the same time as the PN expansion**, which is why the boundary
is drawn there rather than by monitoring this inequality.

## Inputs and output

Input: `m1`, `m2`, and either `a` or `f`. Output: `da/dt`, `df/dt`, `t_c`.

## Assumptions and domain of validity

1. Everything from [[circular-binary-flux]]: circular, Newtonian, point masses,
   leading PN order.
2. Adiabatic evolution, above.
3. Circular orbits stay circular. This is not assumed, it is a **result**; see
   [[eccentricity-evolution]].
4. `t_c` counts to `a = 0`, which is unphysical. The real inspiral ends at merger,
   but the difference is small because the `a^4` scaling makes the last orbits
   contribute negligibly to the total time.

## Failure modes

1. **Using `t_c` as a merger time for a wide binary and forgetting eccentricity.**
   An eccentric orbit merges faster, by a factor that diverges as `e -> 1`. See
   [[peters-mathews-enhancement]].
2. **Reading `f` as the orbital frequency in `df/dt`.** It is the
   gravitational-wave frequency, twice the orbital one.
3. **Using the Newtonian `df/dt` for a template.** It is missing every PN
   correction and dephases catastrophically over a long waveform. This expression
   is for intuition and order-of-magnitude work; templates come from
   `pn-inspiral-phasing`.
4. **Trusting `t_c` through merger.** The formula integrates to zero separation
   with a Newtonian orbit.
5. **Assuming the `a^4` law makes wide binaries merge "eventually".** For most
   field binaries "eventually" exceeds the age of the universe by many orders of
   magnitude.
6. **Fitting `f(t)` rather than `f^(-8/3)(t)`.** The latter is linear, so its
   residuals are interpretable.

## Boundary of this source

Newtonian, leading order, circular, non-spinning. The PN phasing that a real
template uses is `pn-inspiral-phasing` in this repository, and `B` Sec. 9 for the
full series. Radiation reaction beyond the adiabatic approximation, and the
transition to plunge, are layer 03.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Eqs. (11a) and (12).
The circular-orbit results are the `e = 0` limits of Peters (1964), *Phys. Rev.*
**136**, B1224. Derived and verified here from [[circular-binary-flux]].
