---
id: multipolar-post-minkowskian-construction
title: How the post-Newtonian waveform is actually built
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["68", "69", "114", "115", "116"]
requires: [pn-order-counting, retarded-solution-and-far-zone]
used_by: [tails-and-hereditary-integrals]
checks: null
---

## Purpose

Sketch the machinery that produces every coefficient in
[[circular-orbit-energy-and-flux]]. Not to enable a calculation, but so that the
structural features, the logarithms, the hereditary terms, the regularization
constants, stop looking like accidents.

## Two expansions, two domains

Post-Newtonian theory cannot use one expansion everywhere.

- **Near the source**, velocities are small and the field is quasi-static, so a
  post-Newtonian expansion in `v/c` works. It fails far away, where retardation
  matters.
- **Outside the source**, the field is weak, so a **post-Minkowskian** expansion
  in `G` works, with no restriction on velocity. It fails inside the matter.

Neither is valid everywhere. The construction is **matched asymptotic expansions**,
also called singular perturbation theory: the two expansions are computed in their
own domains and matched in the overlap region where both hold.

## The exterior iteration

Outside the source, write `h = SUM_n G^n h_(n)` and iterate the vacuum field
equations:

```
box h_(2) = N[h_(1), h_(1)]                                   [B Eq. (69a)]
box h_(3) = M[h_(1), h_(1), h_(1)] + N[h_(1), h_(2)] + N[h_(2), h_(1)]
                                                              [B Eq. (69b)]
```

At each order the source is known from the previous ones, so this is a flat wave
equation with a known right-hand side.

**But it cannot be solved with the ordinary retarded integral.** The source is a
product of multipole expansions, each singular at the origin `r = 0`, and the
retarded integral diverges there. The equation is only physically valid **outside**
the matter, so the divergence at `r = 0` is spurious, an artefact of extending a
solution into a region where it does not apply.

## The B-regularization

`B` uses analytic continuation. Multiply the source by `r^B` with `B` complex:

```
I(B) = box^-1_ret [ r^B Lambda_(n) ]
```

For `Re(B)` large enough the regularized source is tame at the origin and the
retarded integral converges. One then **analytically continues in `B`** and takes
the finite part at `B = 0`.

**This is where the logarithms come from.** Analytic continuation of a power
produces a pole in `B`, and the finite part of a pole leaves a `ln r`. Every
`ln(16x)` in [[circular-orbit-energy-and-flux]], and the `ln` and `gamma_E` at
3PN and 4PN, trace to this step. They are not optional and not removable.

## The matching equation

The interior and exterior solutions are joined by

```
M(hbar) = Mbar(h)                                             [B Eq. (115)]
```

read as an infinite set of functional identities: **the near-zone expansion of the
multipole decomposition is identical, term by term, to the multipole expansion of
the post-Newtonian solution.** Both sides have the common structure

```
SUM  nhat_L  r^m (ln r)^p  F_{L,m,p}(t)                       [B Eq. (116)]
```

which can be read either as the singular re-expansion of the exterior solution as
`r -> 0`, or of the interior solution as `r -> infinity`.

## The honest caveat

`B` states plainly that the numerical equality underlying the matching

> has not really been justified mathematically within the approximation scheme,
> and we simply take it here as part of our fundamental assumptions.

[`B` Sec. 2.2.1]

**The matching is an assumption, not a theorem.** It is physically natural, it is
universally used, and every independent derivation agrees with its consequences,
but it has not been proved within the scheme. Anyone quoting PN results as rigorous
should know where the rigour stops.

## What this explains

| Feature of the series | Where it comes from |
|---|---|
| `ln(16x)`, `gamma_E` at 3PN and 4PN | the finite part of the `B`-continuation |
| gauge constants like `r_0'` | the same, before they cancel in invariants |
| hereditary integrals over the past | the exterior iteration, wave-on-wave scattering |
| the need for regularization at all | point sources in a nonlinear theory |
| half-integer PN orders carrying `pi` | tails, from the exterior iteration |

See [[tails-and-hereditary-integrals]] and
[[regularization-and-ambiguity-parameters]].

## Failure modes

1. **Treating the `ln` terms as removable.** They come from the structure of the
   construction, and they cancel only in specific gauge-invariant combinations.
2. **Using an ordinary retarded integral for the exterior iteration.** It diverges.
3. **Assuming the matching is proved.** `B` says it is assumed.
4. **Expecting the post-Minkowskian expansion to work inside the source**, or the
   post-Newtonian one to work at infinity. Each fails where the other is needed.
5. **Confusing the `B` of the regularization with any physical parameter.** It is
   a complex continuation variable.
6. **Assuming a single expansion could have done the job.** The two-domain
   structure is forced.

## Boundary of this source

`B` Sec. 2 is around eighty pages and gives the construction in full: the linearized
solution, the MPM algorithm, source versus canonical moments, radiative
coordinates, the matching, the interior field, radiation-reaction potentials, and
the radiative moments including tails, tails of tails and memory. This file is a
map, not a substitute.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Secs. 2.1.3 and 2.2.1,
Eqs. (68), (69), (114), (115), (116). The `B`-regularization is attributed there to
Blanchet and Damour (1986).
