---
id: gauge-transformations-and-lorenz-gauge
title: Gauge transformations and the Lorenz gauge
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["2.8-2.13"]
requires: [metric-perturbation-and-linearization]
used_by: [linearized-einstein-equations, transverse-traceless-gauge]
checks: scripts/check_linearized_theory.py
---

## Purpose

Any `h_ab` can be put into Lorenz gauge `d^a hbar_ab = 0` by solving
`box xi_b = d^a hbar_ab` (Eq. 2.13), leaving 4 residual functions with `box xi^b = 0`.

## Core equations

A gauge transformation in general relativity is a coordinate transformation.
For an infinitesimal `x^a -> x^a + xi^a(x^b)`:

```
h'_ab = h_ab - 2 d_(a xi_b)                                   [FH Eq. (2.8)]

hbar'_ab = hbar_ab - 2 d_(b xi_a) + eta_ab d^c xi_c           [FH Eq. (2.9)]
```

The Lorenz gauge condition is

```
d^a hbar_ab = 0                                               [FH Eq. (2.10)]
```

and it is always reachable, because under Eq. (2.9) the divergence shifts by a
wave operator acting on `xi`:

```
d^a hbar'_ab = d^a hbar_ab - box xi_b                         [FH Eq. (2.12)]

box xi_b = d^a hbar_ab                                        [FH Eq. (2.13)]
```

Solutions to Eq. (2.13) always exist, so any `h_ab` can be put into Lorenz gauge.

## What remains after Lorenz gauge

Lorenz gauge is not fully fixed. The gauge freedom is reduced from 4 freely
specifiable functions of 4 variables to 4 functions satisfying the *homogeneous*
wave equation `box xi^b = 0`, equivalently 8 freely specifiable functions of 3
variables on an initial data hypersurface. [`FH` text following Eq. (2.13)]

[[transverse-traceless-gauge]] uses this residual freedom. TT gauge imposes 5
further conditions against 4 residual functions, and works only because the vacuum
field equation supplies the difference.

## Gauge invariance

The linearized Riemann tensor `R^a_bcd` of [`FH` Eq. (2.3)] is invariant under
Eq. (2.8). Every measurable quantity in linearized theory is built from it; see
[[geodesic-deviation-and-detector-response]].

Checked in `scripts/check_linearized_theory.py`: `check_riemann_is_gauge_invariant`,
`check_lorenz_gauge_divergence_shift`.

## The spelling

The gauge is due to Ludvig Lorenz, not Hendrik Lorentz. `FH` states this in a
footnote and then deliberately writes "Lorentz gauge" anyway, following
historical usage and Griffiths. [`FH` footnote to Eq. (2.10)] Both spellings are
in wide use and a literature search on one will miss papers using the other.

## Inputs and output

Input: `h_ab` in any gauge. Output: `h_ab` satisfying Eq. (2.10), plus the
residual freedom above.

## Assumptions and domain of validity

- Linearized theory. Eq. (2.8) is the first-order form of the Lie derivative and
  drops terms of order `xi h`.
- `xi^a` infinitesimal, in the same sense that `h_ab` is small.
- Reaching Lorenz gauge requires solving a wave equation globally. In a finite
  region the statement is weaker; see [[local-definition-of-gws]].

## Failure modes

1. **Believing Lorenz gauge is completely fixed.** Four residual functions remain.
   A "physical" conclusion drawn from a Lorenz-gauge quantity may be pure gauge.
2. **Searching the literature for only one spelling.** Lorenz and Lorentz gauge
   are the same object.
3. **Confusing Lorenz gauge with harmonic gauge.** They coincide in linearized
   theory, but the harmonic condition of [[self-gravitating-sources]],
   `d_a(sqrt(-g) g^ab) = 0`, is a statement about the exact metric and is
   strictly stronger.
4. **Applying Eq. (2.8) to a finite coordinate transformation.**
5. **Assuming a gauge-fixed quantity is observable.** Only gauge-invariant
   combinations are, and Sec. 2.2 identifies which ones. See
   [[gauge-invariant-metric-decomposition]].

## Boundary of this source

`FH` treats only infinitesimal gauge transformations of the linear theory. Gauge
choices used in numerical relativity, harmonic and moving-puncture among them, are
not in this paper.

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 2, Eqs. (2.8)-(2.13).
