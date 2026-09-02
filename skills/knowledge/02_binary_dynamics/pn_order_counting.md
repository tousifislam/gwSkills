---
id: pn-order-counting
title: What nPN means, and where each effect first enters
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: []
requires: [circular-binary-flux]
used_by: [tails-and-hereditary-integrals, nonlinear-memory, effacement-and-tidal-effects]
checks: scripts/check_pn_structure.py
---

## Purpose

Fix the bookkeeping. "3.5PN" is used loosely for several different things, and the
order at which an effect enters the **equations of motion** is not the order at
which it enters the **radiation field**.

## The counting

An `nPN` term is suppressed relative to the leading term by `(v/c)^(2n)`,
equivalently by `(G m / r c^2)^n`. Newtonian order is `0PN`. `PN` and `PM` count
differently; see [[modelling-approach-domains]].

The two expansions that get conflated:

| | Leading order | `nPN` correction |
|---|---|---|
| **Equations of motion** | Newtonian gravity | relative `(v/c)^(2n)` |
| **Radiation field / flux** | the quadrupole formula of [[quadrupole-luminosity]] | relative `(v/c)^(2n)` |

**A statement like "the waveform is known to 3.5PN" means the flux and phase, not
the conservative dynamics, and vice versa.** As of `B`, the conservative equations
of motion are known to 4PN and the wave generation to 4.5PN, but those numbers
refer to different series.

## Where each effect first enters

| Order | Effect | Character |
|---|---|---|
| 0PN | quadrupole radiation | instantaneous |
| **1.5PN** | **tails** | **hereditary, non-local in time** |
| 1.5PN | spin-orbit coupling | instantaneous |
| 2PN | spin-spin coupling | instantaneous |
| **2.5PN** | **radiation reaction in the equations of motion** | **first non-conservative effect** |
| 2.5PN | higher-order tails; origin of non-linear memory | hereditary |
| **3PN** | **tails of tails**, the first cubic process | hereditary |
| 4PN | a non-local-in-time tail term in the **conservative** dynamics | hereditary |
| **5PN** | **internal structure of the bodies**, tides | see [[effacement-and-tidal-effects]] |

Sources for each row: `B` Sec. 1.2.1 for the 2.5PN statement, Sec. 1.2.2 for tails,
memory and tails of tails, Secs. 3.6.4 and 3.6.5 for spin, Sec. 1.1.3 for 5PN.

## Two structural facts

**Up to 2PN the equations of motion are conservative.** [`B` Sec. 1.2.1] The first
non-conservative effect is the 2.5PN radiation reaction, and it is what reproduces
the quadrupole-formula orbital decay of [[circular-orbital-decay]]. `B` notes
this was the level used for the binary pulsar, in agreement with `B` Eq. (12).

**Not every half-integer order is dissipative.** The 1.5PN tail is a propagation
effect in the radiation field, not a dissipative term in the equations of motion,
and the 4PN conservative dynamics contains a non-local tail term. **Odd order does
not imply dissipation, and non-local does not imply dissipative.**

## Instantaneous versus hereditary

This is the division that matters most for computation.

- **Instantaneous** terms depend on the source's state at the single retarded
  time. Everything in layer 01 and everything in the rest of layer 02 is of this
  kind.
- **Hereditary** terms depend on the source's **entire past history** through an
  integral over all previous times. Tails, tails of tails, and memory are
  hereditary.

A hereditary term cannot be evaluated from the instantaneous orbital elements. It
requires a model for the past evolution, which is why `B` devotes a whole
subsection to post-adiabatic evaluation of hereditary integrals (Sec. 3.4.2), and
why these terms are the awkward ones in any waveform code.

## Failure modes

1. **Quoting one PN order for "the waveform" without saying which series.**
   Equations of motion and radiation field are counted separately and are known to
   different orders.
2. **Assuming half-integer orders are all radiation reaction.** The 1.5PN tail is
   not.
3. **Assuming all PN terms are instantaneous.** From 1.5PN they are not, and a
   code that evaluates everything from instantaneous orbital elements is silently
   dropping the tails.
4. **Reading "known to 4PN" as "accurate to 4PN for my system".** Knowing a series
   term is not the same as the series converging usefully; see
   [[circular-orbital-decay]] on the adiabatic limit and `B` Sec. 3.3.1 on the
   innermost circular orbit.
5. **Counting PN order in `G` rather than `v/c`.** That is the post-Minkowskian
   counting, a different expansion.
6. **Assuming the internal structure enters at the same order in the equations of
   motion and in the flux.** Both are 5PN here, but that is a result, not a
   convention.

## Boundary of this source

`B` is the authority on the non-spinning and aligned-spin PN series. This file
carries only the bookkeeping. The actual coefficients of the energy and flux
series are `B` Secs. 3.2.5 and 3.4.3, and the phasing approximants are Sec. 3.4.4;
`skills/knowledge/02_binary_dynamics/taylor_approximants.md` in this repository carries the TaylorF2 phase
coefficients through 3.5PN.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Secs. 1.1.3, 1.2.1,
1.2.2, 3.6.4, 3.6.5.
