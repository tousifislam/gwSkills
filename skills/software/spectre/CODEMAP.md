# spectre: module guide

**Provenance.** Read at commit `f6c47d1`, 2026-09-02, on 2026-09-02. C++20, CMake, Charm++.
**If the code in front of you disagrees with this map, the code wins**, and this code is
under active development with dated releases.

## Layout

| Path | Role |
|---|---|
| `src/Evolution/` | **Time evolution, and the systems** |
| `src/Elliptic/` | Elliptic solves, including initial data |
| `src/Domain/` | Coordinate maps, blocks, element structure |
| `src/ControlSystem/` | **Feedback keeping excision surfaces on the holes** |
| `src/Parallel/`, `src/ParallelAlgorithms/` | **Task-based parallelism over Charm++** |
| `src/NumericalAlgorithms/` | Discontinuous Galerkin machinery, interpolation, time steppers |
| `src/PointwiseFunctions/` | Analytic solutions, equations of state, GR quantities |
| `src/DataStructures/` | Tensors, DataVector, variables |
| `src/IO/` | Observers and output |
| `src/Executables/` | The programs |
| `src/Options/`, `src/Informer/` | Input parsing and run metadata |
| `docs/`, `containers/`, `external/`, `cmake/` | |
| `AGENTS.md`, `CLAUDE.md` | **Expectations for automated contributors** |

## `src/Evolution/Systems/`

| System | Physics |
|---|---|
| `GeneralizedHarmonic` | Vacuum GR, generalized harmonic formulation |
| `Ccz4` | Vacuum GR, CCZ4 formulation |
| `Cce` | **Cauchy Characteristic Extraction**, waveform at future null infinity |
| `GrMhd` | General relativistic magnetohydrodynamics |
| `RadiationTransport` | |
| `ForceFree` | Force-free electrodynamics |
| `NewtonianEuler` | Newtonian hydrodynamics |
| `CurvedScalarWave` | Scalar field on a curved background |
| `ScalarAdvection`, `Burgers` | **Test systems**, the smallest complete examples |
| `Python` | Python bindings for the systems |

**Read `ScalarAdvection` before anything else.** It is the pattern with none of the physics.

## Citation

`CITATION.cff` and `citation.bib` at the top level, plus a Zenodo DOI per dated release.
`Metadata.yaml` carries the release metadata.

## Reading order

1. `src/Evolution/Systems/ScalarAdvection`
2. `src/Evolution/Systems/GeneralizedHarmonic`
3. `src/Parallel/`, to see what task-based means here
4. `src/Evolution/Systems/Cce`
5. `src/ControlSystem/`
