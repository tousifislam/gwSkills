---
id: the-3plus1-decomposition-and-hyperbolicity
title: Ten equations, four of which are constraints, and one formulation that will not run
layer: 10_numerical_relativity
version: 0.1.0
maturity: provisional
primary_source: arXiv:1411.3997
source_equations: ["18", "19", "20", "21"]
requires: []
used_by:
  - the-2005-breakthrough
  - waveform-extraction-and-the-error-budget
checks:
  - scripts/check_numerical_relativity.py
---

## Purpose

Every waveform model in this repository is calibrated against numerical relativity,
and no file says what numerical relativity **is**. This one starts at the beginning:
how a theory with no preferred time is turned into something a computer can step
forward, and why the obvious way of doing it does not work.

The answer to the second question is sharper than "it is hard", and it is the reason
the field waited thirty years for a merger.

## The split

The Arnowitt-Deser-Misner decomposition slices spacetime into spatial hypersurfaces
labelled by a time coordinate. The ten Einstein equations then separate into two
groups of different character:

| | count | character |
|---|---|---|
| **evolution equations** | 6 | step `gamma_ij` and `K_ij` forward |
| **constraints** | 4 | **contain no time derivatives** |

The four constraints are the Hamiltonian constraint, which `Cook` notes most naturally
constrains the 3-metric, and the three momentum constraints, which constrain the
extrinsic curvature.

**[verified]** as the counting `6 + 4 = 10`, and that the split is `1 + 3`.

**The constraints are conditions on initial data, not equations of motion.** Solve
them once at `t = 0` and the evolution equations preserve them analytically. **Numerically
they drift**, and constraint violation is a standard health diagnostic for a running
simulation.

## Four functions the equations do not determine

`Sperhake` states it plainly: the ADM equations **make no predictions about the lapse
`alpha` and the shift `beta^i`.** Of the ten functions `(gamma_ij, alpha, beta^i)`,
four are not evolved by the field equations at all.

**That is not a defect; it is general covariance.** The lapse and shift are the
coordinate freedom, and they must be **chosen**. **[verified]** that the counting works
out: 6 metric components evolved, 4 gauge functions free.

**And the choice is not cosmetic.** A bad gauge drives coordinates into the
singularity; a good one avoids it. **`choosing_coordinates.md` makes this exact**: the
simplest choice, `alpha = 1`, reaches a coordinate singularity at a computable time
`t = 3/K_0`, in a spacetime that may be becoming flat.

## Why ADM will not run

This is the crisp technical answer. Partial differential equation systems form a
hierarchy:

```
weakly hyperbolic  <  strongly hyperbolic  <  symmetric hyperbolic
```

each strictly stronger than the last, **[verified]** as a strict ordering. And
`Sperhake` records the two facts that matter:

1. **Strong hyperbolicity is a *necessary* condition** for a well-posed initial
   boundary value problem.
2. **The ADM evolution equations have been shown to be weakly but not strongly
   hyperbolic** at fixed gauge, and a first-order version only weakly hyperbolic.

**So ADM sits below the threshold for well-posedness.** A well-posed problem is one
whose solution depends continuously on the data; without it, small errors need not stay
small, and a simulation can fail from round-off alone.

`Sperhake` is careful that these results "do not constitute a rigorous proof of the
unsuitability of the ADM equations" — but they explain the empirical fact, and they
explain why the fix was a **reformulation** rather than a better integrator.

**The equations were never wrong. They were written in a form that cannot be
evolved.**

## BSSN: the same physics, rearranged

The Baumgarte-Shapiro-Shibata-Nakamura formulation is derived from ADM by three
moves, `Sperhake` Sec. 3:

1. **Conformal rescaling** of the 3-metric, `gammatilde_ij = chi gamma_ij` with
   `chi = gamma^(-1/3)`, so the conformal metric has unit determinant.
2. **A trace split** of the extrinsic curvature into `K` and a trace-free `Atilde_ij`.
3. **Promoting the contracted Christoffel symbols `Gammatilde^i` to independent
   evolved variables.**

**[verified]**: `chi = gamma^(-1/3)` makes `det(gammatilde) = 1`, and the trace split
gives `Atilde^i_i = 0`, so the new variables carry the same information as the old
ones with the trace and determinant separated out.

**The third move is the one that does the work.** Introducing `Gammatilde^i` as
independent adds evolution equations for quantities that were previously spatial
derivatives, which changes the principal part and lifts the system to strong
hyperbolicity.

## Assumptions and domain of validity

1. **A globally hyperbolic spacetime** admitting a foliation. Not every spacetime does.
2. **Hyperbolicity statements are about the principal part** at fixed gauge; a
   dynamical gauge condition changes the analysis, which is why gauge and formulation
   cannot be chosen independently.
3. **Strong hyperbolicity is necessary, not sufficient.** Boundary conditions,
   discretization and gauge all enter the well-posedness of an actual code.
4. **Constraint preservation is analytic, not numerical.** A running code violates the
   constraints at truncation-error level and must be monitored.
5. **BSSN is one of many formulations.** `Sperhake` notes a great variety developed
   over twenty-five years; two of them underlie the 2005 results.

## Failure modes

1. **Treating the constraints as evolution equations.** They have no time derivatives
   and fix initial data.
2. **Expecting the field equations to determine the lapse and shift.** Four of the ten
   functions are gauge and must be chosen.
3. **Reading ADM's failure as a numerical problem.** It is a property of the
   continuum equations' principal part.
4. **Assuming strong hyperbolicity guarantees a working code.** It is necessary only.
5. **Treating BSSN as different physics.** It is ADM in rearranged variables.
6. **Ignoring constraint violation in a running simulation.** It is the standard
   diagnostic that something has gone wrong.
7. **Choosing gauge and formulation independently.** The hyperbolicity analysis
   assumes a gauge.

## Boundary of this source

`Sperhake` is a focused review of the breakthrough; this file takes its Secs. 2 and 3.
The explicit BSSN evolution equations, the hyperbolicity proofs, the generalized
harmonic formulation, and the wider survey of formulations are not reproduced. `Cook`
supplies the constraint structure only; his conformal decompositions and the
construction of binary initial data are in
`initial_data_and_junk_radiation.md`.

## Source

Sperhake, U. (2015). "The numerical relativity breakthrough for binary black holes."
*Class. Quantum Grav.* **32**, 124011. arXiv:1411.3997. **Open access.** Secs. 2, 3.

Cook, G. B. (2000). "Initial Data for Numerical Relativity." *Living Rev. Rel.* **3**,
5. arXiv:gr-qc/0007085. **Open access.** Sec. 2, for the constraint structure.
