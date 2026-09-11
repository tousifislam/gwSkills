---
name: GRChombo
description: >
  The GRChombo collaboration's open C++14 numerical relativity code: CCZ4 evolution on
  Chombo block-structured AMR, with matter, cosmology, an apparent horizon finder and Weyl4
  extraction. Load this when the problem is not a clean binary black hole in vacuum, since
  its reach is fundamental physics and exotic matter rather than catalogue production. Read
  its constraint-damping and gauge choices before trusting a long run.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [numerical_relativity]
package: GRChombo
mapped_against: "GRChombo at commit 37e6595, 2026-04-16, read 2026-09-02"
repository: https://github.com/GRTLCollaboration/GRChombo
repository_access: public
pypi: none
documentation: https://github.com/GRChombo/GRChombo/wiki
related: [Dendro-GR, mayawaves, sxs, scri, WaSABI, bayRing]
knowledge:
  - knowledge/10_numerical_relativity/the_3plus1_decomposition_and_hyperbolicity.md
  - knowledge/10_numerical_relativity/choosing_coordinates.md
  - knowledge/10_numerical_relativity/the_2005_breakthrough.md
  - knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md
  - knowledge/10_numerical_relativity/initial_data_and_junk_radiation.md
  - knowledge/10_numerical_relativity/numerical_relativity_beyond_waveforms.md
---

# GRChombo

`GRChombo` is an **open-source numerical relativity code** in C++14, using the Chombo
library for block-structured adaptive mesh refinement, hybrid MPI/OpenMP and explicit
vector intrinsics. First released 2015, maintained by the GRTL collaboration.

Cite: "GRChombo: An adaptable numerical relativity code for fundamental physics",
*Journal of Open Source Software* **6**, doi:10.21105/joss.03703 (2021).

**Its niche is stated in its own title.** Where the catalogue codes exist to produce binary
black hole waveforms, GRChombo's example set is `BinaryBH`, `KerrBH`, `ScalarFieldBH` and
`ScalarFieldCosmo`, and its source tree carries `Matter/`, `Cosmology/` and scalar field
initial conditions as first-class citizens.
`skills/knowledge/10_numerical_relativity/numerical_relativity_beyond_waveforms.md` is the
layer-10 file this maps to most directly.

## Links

| | |
|---|---|
| Repository | https://github.com/GRTLCollaboration/GRChombo |
| PyPI | not on PyPI |
| Documentation | https://github.com/GRChombo/GRChombo/wiki |

BSD 3-Clause licensed.

## Entry point

There is no importable interface. A GRChombo *problem* is a small C++ program:

```
Examples/BinaryBH/
  Main_BinaryBH.cpp        the driver
  BinaryBHLevel.cpp        specialises GRAMRLevel: what to do per level, per timestep
  SimulationParameters.hpp reads params.txt
  UserVariables.hpp        names the evolved variables
  DiagnosticVariables.hpp  names the diagnostics
  params.txt               the run
```

**To start a new problem you copy an example directory and edit those files.** That is the
intended workflow, and it is why `Examples/` matters more than `Source/` on first reading.

## Conventions and traps

**The evolution system is CCZ4, not BSSN, and the difference is the point.** `Source/CCZ4/`
carries `CCZ4RHS`, and `BSSNVars.hpp` alongside `CCZ4Vars.hpp`.
`skills/knowledge/10_numerical_relativity/the_3plus1_decomposition_and_hyperbolicity.md`
covers why a formulation's hyperbolicity decides whether a run survives. **CCZ4 damps
constraint violations rather than merely propagating them**, which is what makes long runs
with matter feasible; the damping parameters are yours to set and a bad choice is a slow
failure, not a crash.

**`Constraints.hpp` and `NewConstraints.hpp` both exist.** Check which one your example
uses. The constraint violation is the only honest error measure a single run gives you.

**Gauge is a choice with a name.** `MovingPunctureGauge.hpp` and
`IntegratedMovingPunctureGauge.hpp` implement the moving punctures approach that
`skills/knowledge/10_numerical_relativity/the_2005_breakthrough.md` records; the
`Cosmology/` directory carries `CosmoMovingPunctureGauge.hpp`, a different choice for a
different problem. See
`skills/knowledge/10_numerical_relativity/choosing_coordinates.md`.

**`TraceARemoval` and `PositiveChiAndAlpha` are not optional hygiene.** They enforce
algebraic constraints, that `A_ij` is trace-free and that `chi` and `alpha` stay positive,
at every timestep. **Omitting them from a `BoxLoops` call is a common way to make a run
quietly diverge.**

**Waveform extraction is Weyl4 on coordinate spheres.** `Source/CCZ4/Weyl4.hpp` plus
`AMRInterpolator/`, with `CylindricalExtraction` and `SphericalExtraction` geometries.
`skills/knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md`
records that **the extraction radius is an error source, not a setting**: `psi_4` extracted
at finite radius is not the waveform at infinity, and extrapolation in radius is a separate
step this code does not do for you. Extract at several radii or the error is unmeasured.

**Tagging criteria are the resolution.** `TaggingCriteria/` holds `ChiTaggingCriterion`,
`ChiExtractionTaggingCriterion`, `FixedGridsTaggingCriterion` and cosmological variants. In
an AMR code the refinement criterion *is* the convergence study: a criterion that tracks
`chi` follows the punctures and may under-resolve the extraction sphere, which is exactly
where the waveform is read off. **`ChiExtractionTaggingCriterion` exists because of this.**

**The apparent horizon finder is diagnostic and can fail benignly.**
`ApparentHorizonFinder/` with `AHFinder`, `AHFunctions`. An apparent horizon is
slicing-dependent, so its absence at a given time is not the absence of a black hole.

**`simd/` carries hand-written `x64` and `arm` intrinsics.** Performance depends on the
compiler selecting them. On an unsupported architecture it falls back and the run is
correct but much slower.

**Chombo is a separate dependency with its own build.** `InstallNotes/` is not optional
reading, and the `GNUmakefile` build is not CMake.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `37e6595`, and the wiki is more current than any map. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `Examples/BinaryBH/` in full first, all six
short files, then `Source/GRChomboCore/GRAMRLevel.hpp`, then `Source/CCZ4/CCZ4RHS.hpp`.

A good probe: run `Examples/BinaryBH/params_very_cheap.txt`, then **extract `psi_4` at two
different radii and compare the amplitudes after rescaling by `r`**. The difference is your
extraction systematic, and it should be small compared to whatever you intend to claim.
`skills/knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md`
says what to do with it.
