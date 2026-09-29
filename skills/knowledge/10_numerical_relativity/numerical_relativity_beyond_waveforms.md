---
id: numerical-relativity-beyond-waveforms
title: The same solver answers questions that have nothing to do with detectors
layer: 10_numerical_relativity
version: 0.1.0
maturity: provisional
primary_source: arXiv:1409.0014
source_equations: []
requires:
  - the-3plus1-decomposition-and-hyperbolicity
  - the-2005-breakthrough
used_by: []
checks:
  - scripts/check_gauge_conditions.py
---

## Purpose

The 3+1 solver used for waveforms also serves fundamental physics (cosmic censorship,
the hoop conjecture) and high-energy physics (trans-Planckian collisions, higher
dimensions, AdS/CFT), with the same four obstacles of `the_2005_breakthrough.md`.
`Cardoso` surveys these uses; "numerical relativity" does not mean only binary black
hole waveforms.

## Three constituencies, one solver

`Cardoso` organizes the demand for strong-field solutions into three groups that share
almost no vocabulary:

| | Questions |
|---|---|
| astrophysics | mergers, collapse, accretion, the sources modelled in the other layers |
| fundamental and mathematical | cosmic censorship, the hoop conjecture, stability of exact solutions |
| high-energy physics | trans-Planckian collisions, higher dimensions, AdS/CFT |

The same 3+1 machinery serves all three, and the obstacles of
`the_2005_breakthrough.md` (formulation, singularities, gauge, boundary) are the
same in each: the four requirements are properties of the Einstein equations, not of
the astrophysical application.

Checked in `scripts/check_gauge_conditions.py`: `check_the_four_obstacles_are_application_independent`.

## The non-astrophysical questions

**Cosmic censorship.** The conjecture that singularities are generically hidden behind
horizons. It concerns generic evolution, so exact solutions, which are non-generic by
construction, cannot settle it. Simulation is the only instrument, and a single
counterexample would settle it.

`skills/knowledge/04_black_holes/definition_of_a_black_hole.md` records that the definition
of a black hole assumes censorship implicitly wherever one wants the singularity
inside `B`. That assumption can be tested only numerically.

**The hoop conjecture.** Thorne's criterion for horizon formation: a horizon forms when
a mass is compacted into a region whose circumference in every direction is below
`~4 pi G M / c^2`. This is the Schwarzschild circumference, `2 pi r_s` with
`r_s = 2GM/c^2`, so the conjecture asserts that the spherically symmetric answer
generalizes to arbitrary shape, a prediction about non-spherical collapse that only
simulation reaches.

**Trans-Planckian collisions and higher dimensions.** At sufficiently high energy the
gravitational interaction dominates any other, so a particle collision is a black hole
collision, and its outcome is a general-relativity problem. `Cardoso` notes this
underlies applying general relativity to trans-Planckian particle physics.

**AdS/CFT.** Since 1997, strong-field gravity in anti-de Sitter space computes strongly
coupled field theory, so numerical relativity in AdS is a numerical method for quantum
field theory.

Checked in `scripts/check_gauge_conditions.py`: `check_hoop_circumference_is_the_schwarzschild_one`.

## What changes for these problems

The equations are unchanged; `Cardoso` treats three practical differences separately:

1. **Higher dimensions need an effective `3+1` form.** The decomposition generalizes,
   but a `D`-dimensional simulation is not affordable directly; symmetry reduction to
   an effective `3+1` system makes it tractable.
2. **Boundaries are different.** Asymptotically flat spacetimes have an artificial
   outer boundary, as `waveform_extraction_and_the_error_budget.md` records. AdS has
   a genuine timelike boundary, which is physics rather than an approximation, and
   requires boundary conditions that are part of the problem statement.
3. **Diagnostics are different.** Horizon finding and quasi-local quantities replace
   waveform extraction when there is no waveform of interest.

## Approximation schemes as benchmarks

`Cardoso` places numerical relativity alongside post-Newtonian schemes, spacetime
perturbation theory, the zero-frequency limit and shock-wave collisions, for mutual
validation.

Three of those are covered elsewhere: post-Newtonian in
`skills/knowledge/02_binary_dynamics/`, perturbation theory in
`skills/knowledge/04_black_holes/teukolsky_equation.md`, and post-Minkowskian in
`post_minkowskian_expansion.md`. Each has a regime where it is cheap and reliable,
and the overlap with simulation certifies both, the same argument
`post_minkowskian_expansion.md` makes for PM against PN, one level up.

**Shock-wave collisions** are the analytic handle on the ultra-relativistic limit,
where two boosted black holes approach the Aichelburg-Sexl geometry and the collision
becomes tractable without simulation.

## Assumptions and domain of validity

1. **`Cardoso` is a 2015 Living Review**, and the high-energy and AdS programmes have
   moved considerably since.
2. **The hoop conjecture is a conjecture**, stated as a criterion with an
   order-unity-ambiguous coefficient, not a theorem.
3. **Cosmic censorship has known counterexamples in special settings**, including
   higher dimensions; the conjecture concerns generic four-dimensional evolution.
4. **Higher-dimensional results depend on the symmetry reduction used** to reach an
   effective `3+1` form.
5. **None of the three constituencies is developed here**; each has its own literature.

## Failure modes

1. **Reading "numerical relativity" as "binary black hole waveforms".** That is one
   application of three.
2. **Expecting exact solutions to settle cosmic censorship.** It is a statement about
   generic evolution, and exact solutions are non-generic.
3. **Quoting the hoop conjecture as a theorem.** It is a criterion with an
   order-unity coefficient.
4. **Assuming AdS boundaries are numerical artefacts.** They are physical, unlike the
   outer boundary of an asymptotically flat simulation.
5. **Transplanting an asymptotically flat error budget to AdS or higher dimensions.**
   The boundary term means something different.
6. **Treating approximation schemes as inferior to simulation.** Each is cheap and
   reliable in its regime, and the overlaps validate both.
7. **Assuming higher-dimensional simulations solve the full `D`-dimensional problem.**
   They generally use a symmetry reduction.

## Boundary of this source

`Cardoso` is a very long Living Review covering exact solutions, approximation
schemes, numerical methods, and applications across three fields. Only Secs. 2, 3 and
the framing of Secs. 5 and 6 are used. No result from any of the three
constituencies is reproduced, no formulation detail beyond what
`the_3plus1_decomposition_and_hyperbolicity.md` already carries, and none of the
higher-dimensional or AdS formalism.

## Source

Cardoso, V., Gualtieri, L., Herdeiro, C. and Sperhake, U. (2015). "Exploring New
Physics Frontiers Through Numerical Relativity." *Living Rev. Rel.* **18**, 1.
arXiv:1409.0014. Open access. Secs. 2, 3, 5, 6.
