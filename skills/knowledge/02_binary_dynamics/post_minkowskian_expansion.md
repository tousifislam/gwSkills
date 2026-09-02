---
id: post-minkowskian-expansion
title: Expand in G and keep every power of velocity
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: arXiv:1908.01493
source_equations: ["1.2"]
requires:
  - pn-order-counting
used_by:
  - amplitudes-to-classical-observables
checks:
  - scripts/check_post_minkowskian.py
---

## Purpose

`pn_order_counting.md` records that counting in `G` rather than `v/c` is a different
expansion, and stops there. **This file is that expansion.** It exists because the
post-Minkowskian programme now supplies input to waveform models, and because the two
countings overlap in a way that gives each a check on the other.

## The two organizations

| | expansion parameter | held exact |
|---|---|---|
| **post-Newtonian** | `v/c`, with `G v^2` counted together | nothing |
| **post-Minkowskian** | `G` alone | **all orders in velocity** |

**`nPM` means order `G^n`, exact in `v`.** The conservative potential is organized as
`BCRSSZ` Eq. (1.2):

```
V(p, r)  =  sum_n  c_n(p^2)  ( G / |r| )^n
```

**The velocity dependence sits entirely inside the coefficients `c_n(p^2)`**, which is
why a single PM order contains infinitely many PN orders.

## The counting, and the overlap

`nPM` starts at PN order `n - 1` and then contains every higher PN order at that power
of `G`. **[verified]** as the arithmetic

```
a term  G^n v^(2k)   sits at PN order   ( n - 1 ) + k
```

| | 0PN | 1PN | 2PN | 3PN | 4PN | 5PN |
|---|---|---|---|---|---|---|
| **1PM** | `1` | `v^2` | `v^4` | `v^6` | `v^8` | `v^10` |
| **2PM** | | `1` | `v^2` | `v^4` | `v^6` | `v^8` |
| **3PM** | | | `1` | `v^2` | `v^4` | `v^6` |
| **4PM** | | | | `1` | `v^2` | `v^4` |

**[verified]** that `3PM` expanded to `v^6` lands at **5PN**, which `BCRSSZ` notes was
a previously unknown contribution when computed.

**The overlap is the point.** The two expansions cover different wedges of the same
table, and where they meet each is a check on the other. **A PM result is not a
replacement for a PN one; it is a different slice through the same physics**, and
disagreement in the overlap means one of them is wrong.

## Why the trade is worth making

**PM keeps every power of velocity.** That is the regime PN handles worst: a
high-velocity encounter, or the strong-field part of an inspiral where `v/c` is not
small. `BCRSSZ` motivates the programme on exactly this ground.

**The cost is that low PM orders say nothing about slow motion.** `1PM` is Newtonian
plus every relativistic correction *at one power of `G`*, which is not the same as
knowing the slow-motion dynamics to any accuracy. **Neither expansion dominates the
other.**

## The natural observable is a scattering angle

PM calculations are done on **unbound** trajectories, where the natural gauge-invariant
observable is the **scattering angle** `chi` as a function of energy and angular
momentum. **That is a genuine change of setting**: the bound two-body problem is
computed by first solving a scattering problem.

Converting scattering results into bound-orbit dynamics is the **boundary-to-bound**
step, an analytic continuation in energy from `gamma > 1` (unbound) to `gamma < 1`
(bound). `2405.19181` uses only the **conservative** part of the angle, the terms even
in the centre-of-mass momentum

```
p_infinity = mu sqrt( gamma^2 - 1 ) ,      gamma = E_eff / mu > 1 for scattering
```

**[verified]** that `p_infinity` is real for `gamma > 1` and becomes imaginary for
`gamma < 1`, which is the analytic continuation made concrete: **bound orbits are
scattering at imaginary momentum.**

## Assumptions and domain of validity

1. **Weak field.** The expansion is in `G/(r c^2)`, so it fails when the separation
   approaches the horizon scale, whatever the velocity.
2. **Point particles**, with finite-size and tidal effects entering separately as in
   `effacement_and_tidal_effects.md`.
3. **Conservative dynamics** in the potential above. Radiative and radiation-reaction
   pieces enter separately and first appear at `3PM`.
4. **Boundary-to-bound requires the local-in-time part.** Non-local tail terms, the
   hereditary integrals of `tails_and_hereditary_integrals.md`, do not continue
   naively.
5. **The counting table assumes the conservative potential.** Radiative sectors are
   organized differently.

## Failure modes

1. **Reading `nPM` as "more accurate than `nPN`".** They are different slices; `1PM`
   knows nothing about `2PN` and `2PN` knows nothing about `2PM` beyond `v^2`.
2. **Quoting a PM order without saying which PN orders it reaches.** `3PM` is exact in
   `v` at `G^3` and silent at `G^4`.
3. **Continuing a non-local term from unbound to bound naively.** Tails do not follow
   the local-in-time continuation.
4. **Assuming PM results are automatically conservative.** From `3PM` onward radiative
   contributions appear and must be separated.
5. **Using the scattering angle as if it were a bound-orbit observable.** It is
   defined on unbound trajectories, and the map to bound orbits is a step with its own
   validity conditions.
6. **Expecting PM to help at low velocity.** Its advantage is exactness in `v`, which
   buys nothing when `v` is small and `G/r` is the difficulty.

## Boundary of this source

`BCRSSZ` is a 134-page paper; this file takes its framing of the expansion, Eq. (1.2)
and Fig. 1. The integration methods, the EFT matching and the explicit 3PM Hamiltonian
are in `amplitudes_to_classical_observables.md`; the checks against known results,
the integration-by-parts reduction and the treatment of iteration terms are not used
here. Radiative PM sectors, spin beyond the quadratic order, and the 4PM and 5PM
literature are outside both files.

## Source

Bern, Z., Cheung, C., Roiban, R., Shen, C.-H., Solon, M. P. and Zeng, M. (2019).
"Black Hole Binary Dynamics from the Double Copy and Effective Theory."
*JHEP* **10**, 206. arXiv:1908.01493v2. **Open access.** Secs. 1, 11.3.2, Eq. (1.2),
Fig. 1.

Buonanno, A., Mogull, G., Patil, R. and Pompili, L. (2024). "Post-Minkowskian Theory
Meets the Spinning Effective-One-Body Approach for Bound-Orbit Waveforms."
arXiv:2405.19181v2. **Open access.** For the scattering-angle matching and
`p_infinity`.
