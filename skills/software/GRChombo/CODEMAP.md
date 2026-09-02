# GRChombo: module guide

**Provenance.** Read at commit `37e6595`, 2026-04-16, on 2026-09-02. This is a C++14
codebase built with `GNUmakefile`, on top of the external Chombo AMR library. **If the code
in front of you disagrees with this map, the code wins**, and the wiki supersedes both.

## Top level

| Path | Role |
|---|---|
| `Source/` | The library |
| `Examples/` | Four complete problems; **the entry point** |
| `Tests/` | Unit and regression tests |
| `InstallNotes/` | Chombo build instructions, required reading |
| `Doxygen/` | API documentation configuration |
| `run_clang_format` | Style enforcement |
| `CITATION.cff` | The JOSS paper |

## `Source/`, by directory

| Directory | Holds |
|---|---|
| `GRChomboCore/` | `GRAMR`, `GRAMRLevel`, `GRLevelData`, boundary conditions, parameter base classes |
| `CCZ4/` | The evolution system, constraints, gauges, `Weyl4` |
| `BoxUtils/` | `BoxLoops`, `Cell`, `AMRReductions`: how a computation is applied to a grid |
| `AMRInterpolator/` | Interpolation and surface extraction geometries |
| `ApparentHorizonFinder/` | `AHFinder` and its function definitions |
| `BlackHoles/` | `BHAMR`, `PunctureTracker` |
| `Matter/` | `MatterCCZ4`, `EMTensor`, potentials, `ChiRelaxation` |
| `Cosmology/` | `CosmoAMR`, `CosmoMovingPunctureGauge` |
| `InitialConditions/` | `BlackHoles/` and `ScalarFields/` |
| `TaggingCriteria/` | Refinement criteria |
| `simd/` | `x64` and `arm` vector intrinsics, plus a scalar fallback |
| `utils/` | Coordinates, tensor algebra, `ADMQuantitiesExtraction`, assertions |

### `GRChomboCore/`

`GRAMRLevel` is the class every problem specialises. `DefaultLevelFactory` builds levels,
`SetupFunctions.hpp` handles startup, `ChomboParameters.hpp` and
`SimulationParametersBase.hpp` define the parameter file grammar, and
`UserVariables.inc.hpp` is the include-time mechanism by which a problem names its
variables.

### `CCZ4/`

| File | Role |
|---|---|
| `CCZ4RHS.hpp`, `.impl.hpp` | The right-hand side of the evolution |
| `CCZ4Geometry.hpp` | Christoffels and curvature from the conformal variables |
| `ADMConformalVars.hpp`, `BSSNVars.hpp`, `CCZ4Vars.hpp` | Variable groupings |
| `Constraints.hpp`, `NewConstraints.hpp` | Hamiltonian and momentum constraint violation |
| `MovingPunctureGauge.hpp`, `IntegratedMovingPunctureGauge.hpp` | Gauge evolution |
| `TraceARemoval.hpp`, `PositiveChiAndAlpha.hpp` | **Algebraic constraint enforcement** |
| `GammaCalculator.hpp` | Recomputes `Gamma^i` from the metric, for initial data |
| `Weyl4.hpp`, `.impl.hpp` | The extracted radiation scalar |
| `ADMQuantities.hpp` | Mass, momentum, angular momentum |

**`GammaCalculator` matters at initialisation.** Initial data routines often supply the
metric but not `Gamma^i`; computing it inconsistently is a classic source of an initial
constraint violation that then propagates. See
`skills/knowledge/10_numerical_relativity/initial_data_and_junk_radiation.md`.

### `BoxUtils/`

`BoxLoops::loop(...)` applies a list of "compute" objects to every cell of a box. **This is
the central idiom of the code**: physics is written as small compute classes and composed
by the loop, which is what makes `TraceARemoval` easy to add and easy to forget.

### `AMRInterpolator/`

`AMRInterpolator`, `SphericalExtraction`, `CylindricalExtraction`, `SurfaceExtraction`,
`Derivative`, plus query and geometry helpers. Everything read off a sphere flows through
here, so the interpolation order is part of the waveform error budget.

**Two interpolators ship: `Lagrange` and `QuinticConvolution`.** They are not
interchangeable at the accuracy a waveform claim needs, and the choice is made in
`DerivativeSetup.hpp` / the query. `IntegrationMethod` sets the quadrature used on the
sphere, and `SphericalGeometryUniform` differs from `SphericalGeometry` in the angular
grid, which changes that quadrature.

## `Examples/`

| Example | Problem |
|---|---|
| `BinaryBH/` | Two punctures, `params.txt`, `params_two_punctures.txt`, `params_very_cheap.txt` |
| `KerrBH/` | Single spinning black hole |
| `ScalarFieldBH/` | Scalar field on a black hole background |
| `ScalarFieldCosmo/` | Cosmological scalar field |

**`params_very_cheap.txt` is the file to run first.** It exists to check the build.

Each example carries `TPAMR.hpp` where two-punctures initial data is used, tying to the
external `TwoPunctures` solver.

## Reading order

1. `Examples/BinaryBH/`, every file
2. `Source/GRChomboCore/GRAMRLevel.hpp`
3. `Source/BoxUtils/BoxLoops.hpp`, to understand the idiom
4. `Source/CCZ4/CCZ4RHS.hpp`
5. `Source/CCZ4/Weyl4.hpp` and `Source/AMRInterpolator/SphericalExtraction.hpp`
