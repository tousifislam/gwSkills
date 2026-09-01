---
id: circular-binary-flux
title: Power radiated by a circular binary
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["5", "11a", "11b"]
requires: [quadrupole-luminosity, circular-binary-strain]
used_by: [chirp-mass, circular-orbital-decay]
checks: scripts/check_quadrupole_luminosity.py
---

## Purpose

Evaluate the quadrupole luminosity for two point masses on a circular Newtonian
orbit. This is the single most-used formula in gravitational-wave astronomy.

## Core equations

For masses `m1`, `m2`, total `M = m1 + m2`, reduced `mu = m1 m2 / M`, separation
`a`, orbital angular frequency `Omega` with `Omega^2 a^3 = G M`:

```
F = (32/5) (G^4/c^5) m1^2 m2^2 M / a^5
  = (32/5) (G^4/c^5) mu^2 M^3 / a^5
```

**[verified]** by direct evaluation of [`B` Eq. (5)] on the orbit, and equal to the
`e = 0` limit of [[peters-mathews-enhancement]].

Eliminating `a` with Kepler's third law collapses the two mass parameters into one:

```
F = (32/5) (G^4/c^5) mu^2 M^(4/3) Omega^(10/3)
  = (32/5) (c^5/G) ( G M_c Omega / c^3 )^(10/3)
```

**[verified]** exactly, using `mu M^(2/3) = M_c^(5/3)`. See [[chirp-mass]].

In the symmetric-mass-ratio variables `B` uses, with `nu = mu/M` and
`x = (G M Omega / c^3)^(2/3)`:

```
F = (32/5) (c^5/G) nu^2 x^5                                    [B Eq. (31b)]
```

## The Newtonian orbit

```
E = -G m1 m2 / (2 a)                                           [B Eq. (11a)]
J = m1 m2 sqrt( G a (1 - e^2) / M )                            [B Eq. (11b)]
```

For a circular orbit `e = 0`, and `E = -G mu M / (2a)`.

## Scale of the result

`c^5/G = 3.63e52 W` is the natural unit of gravitational-wave luminosity. It is
enormous, which is why a binary near merger can briefly outshine the electromagnetic
output of the observable universe while producing a strain of `1e-21`. Compare
[[effective-stress-energy-tensor]], where the same tension appears as a
milliwatt-per-square-metre flux from a `1e-22` strain.

## Inputs and output

| Symbol | Meaning |
|---|---|
| `m1`, `m2` | component masses |
| `a` | orbital separation, or `Omega` via Kepler |
| `Omega` | **orbital** angular frequency, not the GW frequency |

Output: `F`, total power radiated in all directions, in watts.

## Assumptions and domain of validity

1. Circular orbit. For `e != 0` multiply by the enhancement factor of
   [[peters-mathews-enhancement]].
2. Newtonian point-mass dynamics, via Kepler's third law.
3. Leading PN order. The 1PN correction to `F` scales as `x`, so for
   `v/c ~ 0.3` it is a tens-of-percent effect.
4. **The orbit is treated as fixed while `F` is computed.** Using `F` to then
   evolve the orbit is the adiabatic approximation, and is only consistent while
   the radiation-reaction timescale is long compared with an orbit. See
   [[circular-orbital-decay]].
5. No spins, no tides, no finite-size effects.

## Failure modes

1. **Reading `Omega` as the gravitational-wave angular frequency.** It is the
   orbital one. `omega_GW = 2 Omega`. This is a factor of `2^(10/3) = 10.1` in `F`.
2. **Using `M_c` in the `mu^2 M^3 / a^5` form.** The chirp-mass collapse happens
   only after Kepler's law is used to remove `a`. At fixed **separation** the flux
   depends on `mu` and `M` separately.
3. **Applying it to an eccentric orbit.** At `e = 0.6171`, the Hulse-Taylor value,
   the true flux is larger by a factor of 11.9.
4. **Using it through merger.** Both the PN expansion and the adiabatic assumption
   fail.
5. **Forgetting that `F` is a total, integrated over all directions.** It is not
   the flux an observer sees, which depends on inclination. See
   [[inclination-and-polarization-amplitudes]].

## Boundary of this source

This is the Newtonian flux. `B` carries it to 4.5PN for circular orbits, with
spin, tail and memory contributions. Everything beyond `x^0` is out of scope here.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Eqs. (5), (11a), (11b),
(31b). The result is originally Peters & Mathews (1963), *Phys. Rev.* **131**, 435,
in the `e = 0` limit of their Eq. (16).
