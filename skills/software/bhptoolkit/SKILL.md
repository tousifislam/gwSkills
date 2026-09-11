---
name: bhptoolkit
description: >
  Index of the Black Hole Perturbation Toolkit: twenty-four packages for Teukolsky and
  Regge-Wheeler solutions, Kerr geodesics, quasinormal modes, self-force, second-order
  perturbation theory and EMRI waveforms. Load this to find which package solves a
  given black-hole-perturbation problem, what language it is in, and whether it is
  callable from Python. Most of the toolkit is Mathematica, which is the first thing
  to check before planning to use it.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [perturbation_theory, waveform_modelling]
package: none
mapped_against: "bhptoolkit.org/tools listing, retrieved 2026-09-01"
repository: https://github.com/BlackHolePerturbationToolkit
repository_access: public
pypi: none
documentation: https://bhptoolkit.org/
related: [qnm, BHPTNRSurrogate, WaSABI, qnmfits, gwsurrogate]
knowledge:
  - knowledge/04_black_holes/teukolsky_equation.md
  - knowledge/04_black_holes/kerr_geodesics_and_the_carter_constant.md
  - knowledge/04_black_holes/kerr_qnm_spectrum.md
---

# Black Hole Perturbation Toolkit

An umbrella project collecting the community's black-hole-perturbation codes. **This
is an index, not a map of any one package**: it exists so an agent can find which tool
solves a problem without reading twenty-four repositories.

Five of its members are mapped individually in this tree:
[`qnm`](../qnm/SKILL.md), [`KerrGeoPy`](../KerrGeoPy/SKILL.md),
[`FastEMRIWaveforms`](../FastEMRIWaveforms/SKILL.md),
[`BHPTNRSurrogate`](../BHPTNRSurrogate/SKILL.md) and
[`WaSABI`](../WaSABI/SKILL.md). **`qnm` is the only one verified by execution**; the
other four are read from source.

## Links

| | |
|---|---|
| Repository | https://github.com/BlackHolePerturbationToolkit |
| PyPI | not on PyPI |
| Documentation | https://bhptoolkit.org/ |
| Tool listing | https://bhptoolkit.org/tools/ |
| Zenodo community | https://zenodo.org/communities/bhptoolkit/ |

## The first thing to check: language

**Fourteen of the twenty-four are Mathematica paclets.** That is the toolkit's centre
of gravity and the single most common surprise. A plan that assumes a Python import
will fail for most of this list.

| Language | Count | Callable from Python? |
|---|---|---|
| Mathematica | 11 | no, without a Wolfram kernel |
| Python | 5 | yes |
| C/C++ | 5 | via a build, no bindings advertised |
| Fortran | 1 | via a build |
| SageMath | 1 | inside Sage |
| Mathematica data | 2 | data, loadable with a Mathematica loader |

## The five Python packages

**These are the ones usable directly from this repository's environments.**

| Package | Purpose | Install | Mapped |
|---|---|---|---|
| [`qnm`](../qnm/SKILL.md) | Kerr QNM frequencies and spherical-spheroidal mixing | `pip install qnm` | **yes** |
| [`FastEMRIWaveforms`](../FastEMRIWaveforms/SKILL.md) | fast accurate EMRI waveforms, CPU and GPU | `pip install fastemriwaveforms` | **yes** |
| [`KerrGeoPy`](../KerrGeoPy/SKILL.md) | timelike geodesics in Kerr | `pip install kerrgeopy` | **yes** |
| [`pybhpt`](https://github.com/znasipak/pybhpt) | general black hole perturbation theory | `pip install pybhpt` | no |
| [`BHPTNRSurrogate`](../BHPTNRSurrogate/SKILL.md) | perturbation-theory surrogates calibrated to NR | see its map | **yes** |

## The full listing

Grouped by what they solve, with status as the toolkit reports it.

### Teukolsky and Regge-Wheeler

| Tool | Language | Status | What it does |
|---|---|---|---|
| [Teukolsky](https://github.com/BlackHolePerturbationToolkit/Teukolsky) | Mathematica | stable | solutions to the Teukolsky equation for Kerr perturbations |
| [Regge-Wheeler](https://github.com/BlackHolePerturbationToolkit/ReggeWheeler) | Mathematica | beta | solutions to the Regge-Wheeler equation for Schwarzschild |
| [pybhpt](https://github.com/znasipak/pybhpt) | Python | stable | black hole perturbation theory problems |
| [Gremlin](https://github.com/BlackHolePerturbationToolkit/GremlinEq) | C/C++ | stable | Teukolsky equation with a point-particle source |

Physics: `skills/knowledge/04_black_holes/teukolsky_equation.md` and
`teukolsky_asymptotics_and_boundary_conditions.md`.

### Quasinormal modes and harmonics

| Tool | Language | Status | What it does |
|---|---|---|---|
| [qnm](../qnm/SKILL.md) | Python | stable | Kerr QNM frequencies and mixing coefficients |
| [QNM](https://github.com/BlackHolePerturbationToolkit/QNM-Mathematica) | Mathematica | beta | quasinormal modes in Schwarzschild and Kerr |
| [SpinWeightedSpheroidalHarmonics](https://github.com/BlackHolePerturbationToolkit/SpinWeightedSpheroidalHarmonics) | Mathematica | stable | spin-weighted spheroidal harmonics and eigenvalues |

Physics: `skills/knowledge/04_black_holes/kerr_qnm_spectrum.md` and
`spherical_spheroidal_mode_mixing.md`.

### Geodesics

| Tool | Language | Status | What it does |
|---|---|---|---|
| [KerrGeodesics](https://github.com/BlackHolePerturbationToolkit/KerrGeodesics) | Mathematica | stable | bound timelike geodesics about Kerr |
| [KerrGeoPy](../KerrGeoPy/SKILL.md) | Python | stable | timelike geodesics in Kerr |
| [kerrgeodesic_gw](https://github.com/BlackHolePerturbationToolkit/kerrgeodesic_gw) | SageMath | stable | waves from a circular orbit about Kerr |

Physics: `skills/knowledge/04_black_holes/kerr_geodesics_and_the_carter_constant.md`.

### Self-force

| Tool | Language | Status | What it does |
|---|---|---|---|
| [h1Lorenz](https://github.com/BlackHolePerturbationToolkit/h1Lorenz) | C/C++ | stable | first-order metric perturbation in Lorenz gauge |
| [FastSelfForcedInspirals](https://github.com/BlackHolePerturbationToolkit/FastSelfForcedInspirals) | C/C++ | stable | inspirals via near-identity transformed equations |
| [SelfForce-1D](https://github.com/BlackHolePerturbationToolkit/SelfForce-1D) | Fortran | beta | time-domain effective-source EMRI infrastructure |
| [Punctures](https://github.com/BlackHolePerturbationToolkit/Punctures) | Mathematica | stable | punctures for first- and second-order self-force |
| [RegularizationParameters](https://github.com/BlackHolePerturbationToolkit/RegularizationParameters) | Mathematica | beta | regularization parameters for the regular field |

Physics: `skills/knowledge/02_binary_dynamics/first_law_and_self_force_comparison.md`.

### Second order

| Tool | Language | Status | What it does |
|---|---|---|---|
| [PerturbationEquations](https://github.com/BlackHolePerturbationToolkit/PerturbationEquations) | Mathematica | stable | first- and second-order Einstein and Teukolsky equations |
| [SecondOrderRicci](https://github.com/BlackHolePerturbationToolkit/SecondOrderRicci) | C/C++ | stable | modes of the second-order Ricci tensor |

### EMRI waveforms

| Tool | Language | Status | What it does |
|---|---|---|---|
| [FastEMRIWaveforms](../FastEMRIWaveforms/SKILL.md) | Python | stable | fast EMRI waveforms on CPU and GPU |
| [WaSABI](../WaSABI/SKILL.md) | Mathematica | stable | self-force waveforms and SF-PN hybrids |
| [BHPTNRSurrogate](../BHPTNRSurrogate/SKILL.md) | Python | stable | perturbation-theory surrogates calibrated to NR |
| [EMRI Kludge Suite](https://github.com/alvincjk/EMRI_Kludge_Suite) | C/C++ | **deprecated** | kludge waveforms for generic EMRIs |

Physics: `skills/knowledge/03_waveform_modelling/modelling_approach_domains.md` places
EMRI modelling among the approaches.

### Tensors, series and data

| Tool | Language | Status | What it does |
|---|---|---|---|
| [GeneralRelativityTensors](https://github.com/BlackHolePerturbationToolkit/GeneralRelativityTensors) | Mathematica | stable | coordinate-based tensor calculations |
| [PostNewtonian-SelfForce](https://github.com/BlackHolePerturbationToolkit/PostNewtonianSelfForce) | Mathematica | data | high-order PN series at linear order in mass ratio |
| [CircularOrbitSelfForceData](https://github.com/BlackHolePerturbationToolkit/CircularOrbitSelfForceData) | Mathematica | data | fluxes and self-force quantities for circular orbits |

## Traps

**Check the language before planning.** Eleven entries are Mathematica paclets
installed with `PacletInstall["Name"]`, not importable from Python.

**"Data" is a status, not a library.** `PostNewtonian-SelfForce` and
`CircularOrbitSelfForceData` are tabulated results with a Mathematica loader. Useful
as ground truth, not as a solver.

**`EMRI Kludge Suite` is marked deprecated** by the toolkit itself. Prefer
`FastEMRIWaveforms` for new work.

**Two entries share a name.** `qnm` (Python) and `QNM` (Mathematica) are different
packages by different authors with different maturity. This tree maps the Python one.

**Beta status is declared, not inferred.** `Regge-Wheeler`, `QNM` (Mathematica),
`RegularizationParameters` and `SelfForce-1D` are marked beta upstream.

**Status and version here come from the listing page, not from the repositories.**
A package's own README is the authority on its current state.

## Falling back to exploration

**If the listing in front of you disagrees with this map, the listing wins.** This
index was taken from `https://bhptoolkit.org/tools/` on 2026-09-01, and the toolkit
adds and retires packages. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): re-read the tools page, then the specific
repository's README, then verify a call whose answer you already know.

**None of the nineteen unmapped entries has been inspected in source.** Their
descriptions here are the toolkit's own one-line summaries, not the result of reading
their code. Treat them as pointers to follow, not as maps.

**Of the five that are mapped, only `qnm` is verified by execution.** `KerrGeoPy` and
`FastEMRIWaveforms` were mapped by reading their repositories, and neither is
installed in this repository's environments; their maps say so and name a first probe
to run.
