---
id: circular-orbital-decay
title: Orbital decay, the chirp, and the coalescence time
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["11a", "12"]
requires: [circular-binary-flux, chirp-mass]
used_by: [taylor-approximants, mismatch-in-practice]
checks: scripts/check_orbital_decay.py
---

## Purpose

Energy balance `dE/dt = -F` shrinks the orbit and gives the leading-order chirp
`df/dt = (96/5) pi^(8/3) M_c^(5/3) f^(11/3)` and coalescence time
`t_c = (5/256) (c^5/G^3) a^4 / ( mu M^2 )`.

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

This follows symbolically from `E(f)` and `F(f)`, and depends on the component
masses only through `M_c`; see [[chirp-mass]].

## The chirp

Integrating `df/dt` gives the leading-order inspiral in closed form:

```
f(t) = ( 5 / (256 (t_c - t)) )^(3/8) ( pi )^(-1) M_c^(-5/8) ... 
```

or, as a combination linear in time:

```
f^(-8/3)(t) = f^(-8/3)(0) - (256/5) pi^(8/3) M_c^(5/3) t       **[verified]**
```

Plotting `f^(-8/3)` against time linearises the leading-order chirp; the
slope measures `M_c^(5/3)` and the curvature measures the PN corrections. This is
the cheapest diagnostic on an inspiral track.

## Coalescence time

Integrating `da/dt` from `a` to zero:

```
t_c = (5/256) (c^5/G^3) a^4 / ( mu M^2 )                       **[verified]**
```

This agrees exactly with numerical integration of `da/dt`.

With `t_c ~ a^4`, a factor of 2 in separation is a factor of 16 in merger time.
Only very tight binaries therefore merge within a Hubble time, and the initial
separation distribution, not the mass distribution, controls the merger rate.

For a circular orbit the same result in terms of an initial GW frequency is
`t_c = (5/256) (pi f)^(-8/3) M_c^(-5/3)`, which follows from the `f^(-8/3)` law
above by setting `f(t_c) = infinity`.

Checked in `scripts/check_orbital_decay.py`: `check_da_dt_from_energy_balance`,
`check_df_dt_depends_only_on_chirp_mass`, `check_f_to_the_minus_eight_thirds_is_linear_in_time`,
`check_coalescence_time_by_integration`, `check_coalescence_time_scales_as_the_fourth_power`,
`check_frequency_form_of_the_coalescence_time`.

## The adiabatic approximation

Everything here assumes the orbit is a slowly shrinking circle, so that `F` may be
computed on a fixed circular orbit and then used to evolve `a`. That requires

```
| (da/dt) / a |  <<  Omega
```

that is, the radiation-reaction timescale is long compared with an orbit. It holds
through almost the entire inspiral and fails at the very end, near the innermost
stable circular orbit, at the same point where the PN expansion fails, so the
boundary is drawn there rather than by monitoring this inequality. Checked in
`scripts/check_orbital_decay.py`: `check_adiabatic_condition_holds_early_and_fails_late`.

## Inputs and output

Input: `m1`, `m2`, and either `a` or `f`. Output: `da/dt`, `df/dt`, `t_c`.

## Assumptions and domain of validity

1. Everything from [[circular-binary-flux]]: circular, Newtonian, point masses,
   leading PN order.
2. Adiabatic evolution, above.
3. Circular orbits stay circular. This is a result, not an assumption; see
   [[eccentricity-evolution]].
4. `t_c` counts to `a = 0`, which is unphysical. The real inspiral ends at merger,
   but the difference is small because the `a^4` scaling makes the last orbits
   contribute negligibly to the total time.

## Failure modes

1. **Using `t_c` as a merger time for a wide binary and forgetting eccentricity.** An eccentric orbit merges faster, by a factor that diverges as `e -> 1`; see [[peters-mathews-enhancement]].
2. **Reading `f` as the orbital frequency in `df/dt`.** It is the gravitational-wave frequency, twice the orbital one.
3. **Using the Newtonian `df/dt` for a template.** It lacks every PN correction and dephases badly over a long waveform; templates come from [[taylor-approximants]].
4. **Trusting `t_c` through merger.** The formula integrates a Newtonian orbit to zero separation.
5. **Assuming the `a^4` law makes wide binaries merge "eventually".** For most field binaries the merger time exceeds the age of the universe by many orders of magnitude.
6. **Fitting `f(t)` rather than `f^(-8/3)(t)`.** The latter is linear, so its residuals are interpretable.

## Boundary of this source

Newtonian, leading order, circular, non-spinning. The PN phasing that a real
template uses is [[taylor-approximants]], and `B` Sec. 9 for the
full series. Radiation reaction beyond the adiabatic approximation, and the
transition to plunge, are layer 03.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Eqs. (11a) and (12).
The circular-orbit results are the `e = 0` limits of Peters (1964), *Phys. Rev.*
**136**, B1224. Derived here from [[circular-binary-flux]].
