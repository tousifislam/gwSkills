---
name: spectre
description: >
  The SXS collaboration's task-based discontinuous Galerkin code, built to replace SpEC:
  spectral accuracy on a distributed task scheduler rather than a fixed domain decomposition,
  with Cauchy characteristic evolution for waveform extraction at future null infinity. Load
  this when the question is where the next generation of SXS waveforms comes from.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [numerical_relativity]
package: spectre
mapped_against: "spectre at commit f6c47d1, 2026-09-02, read 2026-09-02"
repository: https://github.com/sxs-collaboration/spectre
repository_access: public
pypi: none
documentation: none
related: [sxs, scri, GRChombo, Dendro-GR, mayawaves, nrpy, kuibit]
knowledge:
  - knowledge/10_numerical_relativity/the_3plus1_decomposition_and_hyperbolicity.md
  - knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md
  - knowledge/10_numerical_relativity/choosing_coordinates.md
  - knowledge/10_numerical_relativity/initial_data_and_junk_radiation.md
  - knowledge/10_numerical_relativity/matter_and_the_astrophysical_reach.md
---

# spectre

**A task-based, discontinuous Galerkin numerical relativity and astrophysics code**, C++20,
MIT licensed, from the SXS collaboration. It is the intended successor to `SpEC`, the code
behind the SXS waveform catalogue that
[`../sxs/SKILL.md`](../sxs/SKILL.md) serves.

## Links

| | |
|---|---|
| Repository | https://github.com/sxs-collaboration/spectre |
| PyPI | not on PyPI |
| Documentation | none in-repo; `docs/` builds it, and the project site hosts it |

Releases are dated, `v2026.08.27` at the time of mapping, with a Zenodo DOI per release.

## Two design choices, and both are the point

**Discontinuous Galerkin, not finite difference.** Elements carry spectral expansions and
communicate through fluxes at their faces. **This buys spectral convergence where the
solution is smooth and keeps the stencil local**, which is what makes the parallelism below
work. Contrast [`../GRChombo/SKILL.md`](../GRChombo/SKILL.md)'s finite differences on
block-structured AMR and [`../Dendro-GR/SKILL.md`](../Dendro-GR/SKILL.md)'s wavelet-adaptive
octree.

**Task-based parallelism, not bulk-synchronous.** `Parallel/` and `ParallelAlgorithms/` are
built on Charm++: work is expressed as tasks with dependencies and scheduled dynamically,
rather than as a loop over a fixed domain decomposition with synchronisation barriers.
**The motivation is that a binary black hole simulation is badly load-imbalanced** and gets
worse at high mass ratio, which is exactly the regime
`skills/ideas/waveform_modelling/intermediate_mass_ratio_gap.md` records as out of reach.

## The waveform extraction is different in kind

**`Evolution/Systems/Cce` is Cauchy Characteristic Extraction.** Rather than reading `psi_4`
on a coordinate sphere at finite radius and extrapolating, CCE evolves the field equations
outward along null cones to **future null infinity**, where the waveform is defined.

`skills/knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md`
records finite-radius extraction as a systematic that only multiple radii can expose.
**CCE removes that systematic rather than estimating it**, which is why it matters for the
accuracy targets in `waveform_accuracy_requirements.md`. It introduces its own choices, in
particular the treatment of the worldtube and of the BMS frame; see
[`../scri/SKILL.md`](../scri/SKILL.md) for the frame-fixing problem downstream.

## Conventions and traps

**Both formulations are present.** `Evolution/Systems/GeneralizedHarmonic` and `Ccz4`.
`skills/knowledge/10_numerical_relativity/the_3plus1_decomposition_and_hyperbolicity.md`
covers why the choice decides whether a run survives; here it is a compile-time selection of
system, and **two runs from different systems are not two runs of the same code**.

**It is not only vacuum.** `GrMhd`, `RadiationTransport`, `ForceFree`, `NewtonianEuler`,
`CurvedScalarWave`, `Burgers`, `ScalarAdvection`. **The scalar systems are test problems**,
present so the infrastructure can be verified against known solutions, and reading them first
is the fastest way into the code.

**`Elliptic/` is initial data**, solved as a separate elliptic problem.
`skills/knowledge/10_numerical_relativity/initial_data_and_junk_radiation.md` records that
inconsistent initial data announces itself as junk radiation, and the elliptic solve is where
that is avoided or not.

**`ControlSystem/` keeps the excision surfaces tracking the holes.** In an excision code the
domain moves with the black holes, and the control system is a feedback loop. **A control
system failure is a common way for a run to die**, and it is a numerical-relativity concept
with no analogue in the analysis codes elsewhere in this tree.

**`Domain/` is where coordinates live.** See
`skills/knowledge/10_numerical_relativity/choosing_coordinates.md`.

**Building is substantial.** CMake, C++20, Charm++, and a long dependency list; `containers/`
exists for that reason and is the sensible route.

**The repository carries `AGENTS.md` and `CLAUDE.md`**, so it states its own expectations for
automated contributors. **Read them before proposing changes.**

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `f6c47d1`, and this is an actively developed code. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `Evolution/Systems/ScalarAdvection` first,
because it is the smallest complete system and shows the pattern, then
`Evolution/Systems/GeneralizedHarmonic`.

A good probe: run a scalar test problem at two element orders and check that the error falls
faster than any power of the element size. **That is the spectral convergence the whole
design is buying**, and confirming it once tells you what a discontinuous Galerkin code is
for.
