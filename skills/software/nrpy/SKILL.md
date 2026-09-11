---
name: nrpy
description: >
  Ruchlin and Etienne's symbolic code generation for numerical relativity: write the physics
  once in SymPy, emit optimised C, CUDA, Einstein Toolkit thorns or JAX. Load this when the
  question is how a numerical relativity right-hand side is produced rather than run, and
  note that the equations you read are not the equations that execute.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [numerical_relativity]
package: nrpy
mapped_against: "nrpy at commit d82c1e3, 2026-08-31, read 2026-09-02"
repository: https://github.com/nrpy/nrpy
repository_access: public
pypi: https://pypi.org/project/nrpy/
documentation: none
related: [spectre, GRChombo, Dendro-GR, kuibit, mayawaves, sxs]
knowledge:
  - knowledge/10_numerical_relativity/the_3plus1_decomposition_and_hyperbolicity.md
  - knowledge/10_numerical_relativity/choosing_coordinates.md
  - knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md
  - knowledge/10_numerical_relativity/the_2005_breakthrough.md
---

# nrpy

**A Python and SymPy-based symbolic code generation toolkit for numerical relativity.** You
write the physics as symbolic expressions; NRPy emits standalone C or CUDA applications,
Einstein Toolkit thorns, Charm++ projects, or JAX workflows.

**This is the same idea as [`../Dendro-GR/SKILL.md`](../Dendro-GR/SKILL.md)'s `CodeGen/`,
generalised into its own project.** In its public form it provides the core infrastructure
for single-patch **BlackHoles@Home** simulations in Cartesian, curvilinear and singular
coordinate systems.

## Links

| | |
|---|---|
| Repository | https://github.com/nrpy/nrpy |
| PyPI | https://pypi.org/project/nrpy/ |
| Documentation | none in-repo; `nrpy/examples/` are the runnable reference |

Versioned by date, `2.2026.6` at mapping.

## The consequence worth stating first

**The equations you read are not the equations that execute.** A generated right-hand side is
thousands of lines of C with common subexpressions eliminated and finite-difference stencils
inlined. **Debugging it by reading it is not viable**, and the correct move is to go back to
the symbolic module.

This cuts both ways, and the upside is the reason the project exists: **a formulation change
is an edit to a SymPy expression rather than a hand-derivation and a rewrite**, and the
generated code is optimised more aggressively than a human would maintain.

## Curvilinear coordinates are the distinguishing feature

Most numerical relativity codes are Cartesian. NRPy generates **reference-metric** based
formulations, so spherical-like or cylindrical-like coordinates are first-class.

`skills/knowledge/10_numerical_relativity/choosing_coordinates.md` covers why the choice
matters. The practical payoff: **for a nearly spherical problem, a spherical grid resolves
it at a small fraction of the cost of a Cartesian one**, and singular coordinate systems are
handled by carrying the reference metric symbolically rather than by special-casing the
singular points.

## Conventions and traps

**Five backends, and they are not equivalent.** `infrastructures/` carries `BHaH`
(BlackHoles@Home, the standalone C), `ETLegacy` (Einstein Toolkit thorns), `CarpetX`,
`superB` (Charm++), and `JAX`. **A physics module is shared; what each backend emits is
not.** Verify on the backend you will run, not the one that is easiest to test.

**Finite differencing is generated, and the order is a parameter.**
`finite_difference.py` builds the stencils symbolically. **Changing the order changes the
code, not a runtime flag**, so a convergence study means regenerating.

**`indexedexp.py` is the tensor algebra layer.** Free and dummy indices, symmetries. **This
is where a sign or an index-placement error would live**, and it is worth reading before
trusting a new equation module.

**`equations/` is the physics and `infrastructures/` is the emission.** Keeping them separate
is the design; **a bug is in one or the other and the distinction narrows the search
enormously.**

**`examples/` are runnable project generators, not snippets.** Running one produces a
complete project directory. **That is the intended workflow** and the fastest way to see what
the toolkit does.

**Generation time is not run time.** Symbolic manipulation of a full GR right-hand side is
slow, minutes to much longer. `helpers/` includes caching for this reason.

**This is NRPy version 2**, a rewrite of the earlier NRPy+ which was distributed as Jupyter
notebooks. **Material written for NRPy+ will not apply directly.**

**The repository carries `AGENTS.md`, `CLAUDE.md` and `coding_style.md`.** It states its own
expectations for automated contributors; read them first.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `d82c1e3`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): run an
`nrpy/examples/` generator and read what it produces, then read the corresponding module in
`nrpy/equations/`.

A good probe: generate the same system at two finite-difference orders and diff the emitted
C. **The size difference is what the stencil order costs**, and seeing generated code once
makes concrete why reading it to debug it is the wrong instinct.
