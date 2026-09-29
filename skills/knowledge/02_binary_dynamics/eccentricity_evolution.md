---
id: eccentricity-evolution
title: Eccentricity evolution and circularization
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["6", "11b", "13", "14"]
requires: [peters-mathews-enhancement, quadrupole-luminosity]
used_by: []
checks: scripts/check_eccentric_orbits.py
---

## Purpose

Gravitational radiation circularizes an orbit, `<de/dt> < 0` for all `e` in `(0, 1)`,
and Peters' closed-form `a(e)` traces an observed binary backwards.

## Core equations

Angular momentum is radiated as well as energy [`B` Eq. (6)]. For a Keplerian
ellipse with `J = m1 m2 sqrt(G a (1-e^2)/M)` [`B` Eq. (11b)]:

```
<dJ/dt> = -(32/5) (G^(7/2)/c^5) mu^2 M^(5/2) / a^(7/2)
          × ( 1 + (7/8) e^2 ) / ( 1 - e^2 )^2               **[verified]**
```

Combining the two balance equations gives the Peters (1964) pair:

```
<da/dt> = -(64/5) (G^3/c^5) mu M^2 / a^3
          × ( 1 + (73/24) e^2 + (37/96) e^4 ) / (1 - e^2)^(7/2)

<de/dt> = -(304/15) e (G^3/c^5) mu M^2 / a^4
          × ( 1 + (121/304) e^2 ) / (1 - e^2)^(5/2)
```

Both are derived here from the orbit-averaged fluxes and agree with Peters to
`6e-12`. In `B`'s period variables these are Eqs. (12) and (13).

Checked in `scripts/check_eccentric_orbits.py`: `check_angular_momentum_flux`,
`check_peters_da_dt_and_de_dt`.

## Circularization

`<de/dt>` is negative for all `e` in `(0, 1)`, so radiation reaction always
circularizes. The `e` prefactor makes `e = 0` a fixed point: a circular orbit
stays circular, so [[circular-orbital-decay]] is self-consistent.

The closed-form solution is Peters' relation between separation and eccentricity:

```
a(e) = c0 × e^(12/19) / (1 - e^2)
       × [ 1 + (121/304) e^2 ]^(870/2299)                   **[verified]**
```

This solves `da/de = (da/dt)/(de/dt)` exactly, to `3e-10`. `B`
Eq. (14) writes the same relation in terms of the orbital period,

```
e^2 / (1-e^2)^(19/6) × [ 1 + (121/304) e^2 ]^(145/121) = c0' P^(19/9)
```

which is the same invariant by Kepler's law. For `e << 1` it
reduces to `e^2 ~ c0' P^(19/9)`.

The exponents `12/19`, `870/2299`, `145/121`, `19/9` are exact rationals; a
derivation that produces round numbers here is wrong.

Checked in `scripts/check_eccentric_orbits.py`: `check_radiation_always_circularizes`,
`check_peters_relation_solves_the_flow`, `check_blanchet_invariant_form`,
`check_exponents_are_not_round_numbers`.

## What circularization implies

- Binaries formed wide and evolved by radiation reaction arrive at the
  detector band essentially circular. Since `e ~ a^(19/12)` at small `e`, an
  orbit that shrinks by a factor of 100 circularizes by a factor of about `1e-4`.
  The standard inspiral template bank is therefore circular
  (`check_circularization_is_steep`).
- A measured eccentricity in band is therefore evidence about formation, not
  about the late inspiral. Residual eccentricity points at dynamical assembly,
  where the binary is delivered to a tight orbit too fast to circularize.
- Eccentricity shortens the merger time sharply, through the `f(e)` factor of
  [[peters-mathews-enhancement]]. A wide but eccentric binary can merge in a
  Hubble time when its circular counterpart cannot.

## Inputs and output

Input: `m1`, `m2`, `a`, `e`. Output: `<da/dt>`, `<de/dt>`, and the invariant
constant `c0` that labels the trajectory.

## Assumptions and domain of validity

1. Everything from [[peters-mathews-enhancement]]: Newtonian, leading PN order,
   Keplerian orbit fixed over one period.
2. Secular, orbit-averaged evolution, not instantaneous rates.
3. Isolated binary. A third body, gas drag, or Kozai-Lidov oscillations all
   compete with radiation reaction and can pump eccentricity back up.
4. Newtonian eccentricity, with the same PN ambiguity noted in
   [[peters-mathews-enhancement]].

## Failure modes

1. **Assuming eccentricity is always negligible because radiation circularizes.** True for field binaries evolved from wide orbits, false for dynamically formed ones.
2. **Using round-number exponents.** `12/19` is not `2/3`, and `870/2299` is not `3/8`.
3. **Applying `a(e)` to a system whose eccentricity is not radiation-driven.** The relation solves these two equations only.
4. **Reading `<de/dt>` as instantaneous.** Within one eccentric orbit the osculating elements swing considerably.
5. **Forgetting the eccentricity dependence of the merger time** when converting a population of orbits into a rate.
6. **Confusing `e` at formation with `e` in band.** They differ by orders of magnitude; the relation above maps one to the other.

## Boundary of this source

Newtonian, secular, isolated. The PN eccentric flux is `B` Eqs. (547), (548);
eccentric waveform models, the several PN eccentricity definitions, and formation
channel inference are layers 03 and 08.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Eqs. (6), (11b), (13),
(14). Originally Peters, P. C. (1964), *Phys. Rev.* **136**, B1224. Derived here
rather than transcribed; see `references/sources.md`.
