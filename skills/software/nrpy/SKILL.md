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

A Python and SymPy-based symbolic code generation toolkit for numerical relativity. You write
the physics as symbolic expressions; NRPy emits standalone C or CUDA applications, Einstein
Toolkit thorns, Charm++ projects, or JAX workflows.

It generalises the idea of [`../Dendro-GR/SKILL.md`](../Dendro-GR/SKILL.md)'s `CodeGen/` into
its own project. In its public form it provides the core infrastructure for single-patch
BlackHoles@Home simulations in Cartesian, curvilinear and singular coordinate systems.

## Links

| | |
|---|---|
| Repository | https://github.com/nrpy/nrpy |
| PyPI | https://pypi.org/project/nrpy/ |
| Documentation | none in-repo; `nrpy/examples/` are the runnable reference |

Versioned by date, `2.2026.6` at mapping.

## Generated code differs from the symbolic source

The equations you read are not the equations that execute. A generated right-hand side is
thousands of lines of C with common subexpressions eliminated and finite-difference stencils
inlined. Debugging it by reading it is not viable; go back to the symbolic module.

The upside: a formulation change is an edit to a SymPy expression rather than a
hand-derivation and a rewrite, and the generated code is optimised more aggressively than a
human would maintain.

## Curvilinear coordinates are the distinguishing feature

Most numerical relativity codes are Cartesian. NRPy generates reference-metric based
formulations, so spherical-like or cylindrical-like coordinates are first-class.

`skills/knowledge/10_numerical_relativity/choosing_coordinates.md` covers why the choice
matters. For a nearly spherical problem, a spherical grid resolves it at a small fraction of
the cost of a Cartesian one, and singular coordinate systems are handled by carrying the
reference metric symbolically rather than by special-casing the singular points.

## Conventions and traps

**Backends.** Five, not equivalent. `infrastructures/` carries `BHaH` (BlackHoles@Home, the
standalone C), `ETLegacy` (Einstein Toolkit thorns), `CarpetX`, `superB` (Charm++), and `JAX`.
A physics module is shared; what each backend emits is not. Verify on the backend you will
run, not the one that is easiest to test.

**Finite differencing.** `finite_difference.py` builds the stencils symbolically, with the
order as a parameter. Changing the order changes the generated code, not a runtime flag, so a
convergence study means regenerating.

**Tensor algebra.** `indexedexp.py` handles free and dummy indices and symmetries. A sign or
index-placement error would live here; read it before trusting a new equation module.

**Physics and emission.** `equations/` is the physics and `infrastructures/` the emission. A
bug is in one or the other, and the distinction narrows the search.

**Examples.** `examples/` are runnable project generators, not snippets. Running one produces
a complete project directory; this is the intended workflow.

**Generation time.** Symbolic manipulation of a full GR right-hand side is slow, minutes to
much longer. `helpers/` includes caching for this reason.

**Version.** This is NRPy version 2, a rewrite of the earlier NRPy+ which was distributed as
Jupyter notebooks. Material written for NRPy+ will not apply directly.

**Contributor files.** The repository carries `AGENTS.md`, `CLAUDE.md` and `coding_style.md`,
stating its expectations for automated contributors; read them first.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

This map describes commit `d82c1e3`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): run an `nrpy/examples/` generator and read what it
produces, then read the corresponding module in `nrpy/equations/`.

A good probe: generate the same system at two finite-difference orders and diff the emitted
C. The size difference is the cost of the stencil order.
