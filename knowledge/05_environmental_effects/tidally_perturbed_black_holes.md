---
id: tidally-perturbed-black-holes
title: A companion's tide, and why the formalism is negligible wherever it is valid
layer: 05_environmental_effects
version: 0.1.0
maturity: provisional
primary_source: arXiv:2511.14841
source_equations: ["4.8.49", "4.8.50", "4.8.53", "4.8.54", "4.8.55", "4.8.57", "4.8.58"]
requires:
  - vanishing-tidal-love-numbers
  - light-ring-and-the-eikonal-correspondence
used_by: []
checks:
  - scripts/check_strong_field_environments.py
---

## Purpose

`dynamical_friction_and_accretion.md` puts matter on a vacuum background by hand.
This file does the first thing that is not a fudge: it solves for the **actual
metric perturbation** a distant companion induces, and reads the light ring off it.
It also establishes, by a short argument, the range over which the result can
matter, which turns out to be narrow.

## The perturbation and its one parameter

Write `g = g_Schwarzschild + eps h` and expand in tensor harmonics. For a distant,
nearly static companion of mass `M_c` at distance `R`, the polar sector collapses to
`H_1 = 0`, `H_2 = H_0`, and the regular solution, `CG` Eq. (4.8.50),

```
H_2^(l=2)  ~  r^2 ( 1 - 2M/r )  =  r^2 - 2 M r
```

with the single dimensionless parameter, `CG` Eq. (4.8.54),

```
eps = M^2 M_c / R^3
```

**[verified]** as dimensionless in geometric units. The tidal moment follows from
matching to the Newtonian multipole expansion of the companion's potential,
`CG` Eqs. (4.8.51)-(4.8.53), giving `|E_2| = (8 pi/5)(M_c/R^3) |sum_m Y*_2m|`.

## The solution is a polynomial, again

`r^2 - 2Mr` **vanishes at the horizon** `r = 2M`, which is the regularity condition,
and it is a **polynomial of degree `l = 2` with no `r^(-l-1)` piece** **[verified]**.

**That is the vanishing tidal Love number, appearing here in the metric sector.**
`vanishing_tidal_love_numbers.md` makes the argument for the scalar; this is the
gravitational case, and the structure is identical: horizon regularity selects the
purely growing solution, so there is a tidal field and **no induced response**.

## What it changes

Orbits pick up a correction, `CG` Eq. (4.8.57):

```
Omega^2 = M (1 - 2 eps) / r^3  +  eps / M^2
```

The second term is **independent of `r`**, so it dominates beyond
`r = R (M/M_c)^(1/3)` **[verified]**. For a comparable-mass companion that crossover
is at `r ~ R`, which is exactly where the expansion in `r/R` breaks down. **The
correction takes over precisely where it stops being trustworthy**, and `CG` flags
the same issue in a footnote about the potential growing without bound.

The light ring moves, `CG` Eq. (4.8.58):

```
r_LR = 3M (1 + 5 eps)          M Omega_LR = (1 + 5 eps) / (3 sqrt(3))
```

Since the ringdown frequency scales as `1/M`, **an unmodelled companion biases the
inferred remnant mass low by `5 eps`.** This is the ringdown counterpart of the
inspiral bias in `environmental_dephasing.md`.

## How big can `eps` be

This is the question that decides whether any of the above matters, and `CG` does
not ask it. Writing `q = M_c / M` gives `eps = q (M/R)^3`. The companion must be
outside its own horizon, `R > 2 M_c = 2 q M`, hence **[derived]**

```
eps  <  1 / (8 q^2)
```

| `q = M_c/M` | `eps_max` |
|---|---|
| 1 | `0.125` |
| 10 | `1.3e-3` |
| 100 | `1.3e-5` |
| `1e5` | `1.3e-11` |

**[verified]**. **The tidal parameter is appreciable only for comparable masses at
contact separation, which is a merger, where perturbation theory has already
failed.** For the hierarchical configuration the formalism is built for, a stellar
black hole near a supermassive companion, `eps` is smaller than `1e-11`.

**So this is a formalism that is negligible wherever it is valid and invalid
wherever it would matter.** That is worth knowing before building on it, and it is
the honest reading of `CG`'s own remark that "we know close to nothing about the
wave dynamics of black holes close to compact companions" and that full numerical
simulations are "urgently needed".

## Assumptions and domain of validity

1. **Distant and nearly static companion.** The expansion is in `r/R`, and the
   solution grows without bound at large `r`; `CG` notes one must not use it there.
2. **Linear in `eps`**, and `eps` is bounded as above.
3. **Non-rotating background**, polar sector, `l = 2` dominant.
4. **The growing piece is ascribed to the companion by hand.** `CG` states a proper
   treatment would require matched asymptotic expansions, "a highly challenging
   task".
5. **The quasinormal modes of this geometry are unknown.** `CG` says so explicitly;
   the light ring is used as a proxy, justified by
   `light_ring_and_the_eikonal_correspondence.md`.

## Failure modes

1. **Using the perturbation at `r` comparable to `R`.** It is an expansion in `r/R`
   and diverges.
2. **Taking `eps` as a free parameter.** It is bounded by `1/(8 q^2)`.
3. **Expecting a measurable tidal effect from a supermassive companion.**
   `eps < 1e-11` for `q = 1e5`.
4. **Reading `r^2 - 2Mr` as containing an induced response.** It is purely growing;
   the Love number is zero.
5. **Treating the light-ring shift as a quasinormal mode calculation.** The modes of
   this spacetime have not been computed.
6. **Forgetting the sign convention.** `CG`'s Eqs. (4.8.50), (4.8.53) and (4.8.55)
   are mutually inconsistent by one sign; see `references/sources.md`. Only the
   magnitude of `E_2` is used here.

## Boundary of this source

`CG` derives the static perturbation and the light-ring shift and stops. It does not
compute the quasinormal modes of a tidally deformed black hole, which it states are
unknown, nor the gravitational-wave phase correction from Eq. (4.8.57), which it
says "will also affect the phase at some order" without saying which. Matched
asymptotic expansions, the rotating case, and numerical simulations of the full
geometry are all named as open.

## Source

Cardoso, V., Biswas, S. and Sarkar, S. (2025). "The Physics of Black Holes and
Their Environments: Consequences for Gravitational Wave Science."
arXiv:2511.14841. **Open access.** Sec. 4.8.1, Eqs. (4.8.49)-(4.8.58).
