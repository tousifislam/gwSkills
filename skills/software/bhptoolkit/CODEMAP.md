# Black Hole Perturbation Toolkit — Code Map

> **Provenance.** Mapped against the `bhptoolkit.org/tools` listing, retrieved
> 2026-09-01. Paths below are repository names under the toolkit's GitHub
> organization, not filesystem paths. No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## What this map is, and is not

The toolkit is **an umbrella organization, not a package**. There is no import, no
top-level module, no single install. This file therefore maps the **organization**:
which repository holds which capability.

**Five members are mapped in source in this tree**: `qnm`, `KerrGeoPy`,
`FastEMRIWaveforms`, `BHPTNRSurrogate` and `WaSABI`, each with its own directory.
**The other nineteen entries below are indexed, not mapped** — the descriptions come
from the toolkit's own listing.

## Organization structure

```
github.com/BlackHolePerturbationToolkit/
├── Teukolsky                        # Mathematica  Teukolsky equation, Kerr
├── ReggeWheeler                     # Mathematica  Regge-Wheeler, Schwarzschild
├── GremlinEq                        # C/C++        Teukolsky with point-particle source
├── qnm                              # Python       Kerr QNM frequencies      [mapped]
├── QNM-Mathematica                  # Mathematica  QNMs, Schwarzschild and Kerr
├── SpinWeightedSpheroidalHarmonics  # Mathematica  spheroidal harmonics
├── KerrGeodesics                    # Mathematica  bound timelike Kerr geodesics
├── KerrGeoPy                        # Python       Kerr geodesics       [mapped]
├── kerrgeodesic_gw                  # SageMath     waves from circular Kerr orbits
├── h1Lorenz                         # C/C++        first-order Lorenz-gauge h_ab
├── FastSelfForcedInspirals          # C/C++        near-identity transformed inspirals
├── SelfForce-1D                     # Fortran      time-domain effective source
├── Punctures                        # Mathematica  self-force punctures
├── RegularizationParameters         # Mathematica  regularization parameters
├── PerturbationEquations            # Mathematica  first/second-order equations
├── SecondOrderRicci                 # C/C++        second-order Ricci modes
├── GeneralRelativityTensors         # Mathematica  tensor calculus
├── PostNewtonianSelfForce           # Mathematica  high-order PN series (data)
├── CircularOrbitSelfForceData       # Mathematica  circular-orbit fluxes (data)
├── FastEMRIWaveforms                # Python       fast EMRI waveforms  [mapped]
├── WaSABI                           # Mathematica  SF and SF-PN waveforms   [mapped]
└── BHPTNRSurrogate                  # Python       PT surrogates, NR-calibrated [mapped]

Outside the organization but listed by the toolkit:
├── znasipak/pybhpt                  # Python       general BHPT
└── alvincjk/EMRI_Kludge_Suite       # C/C++        kludge EMRI waveforms  [deprecated]
```

## Capability index

**Use this to go from a problem to a repository.**

| I need | Repository | Language |
|---|---|---|
| Kerr QNM frequencies from Python | `qnm` | Python |
| spherical-spheroidal mixing coefficients | `qnm`, `SpinWeightedSpheroidalHarmonics` | Python, Mathematica |
| to solve the Teukolsky equation | `Teukolsky`, `pybhpt`, `GremlinEq` | Mathematica, Python, C++ |
| Schwarzschild perturbations | `ReggeWheeler` | Mathematica |
| Kerr geodesics from Python | `KerrGeoPy` | Python |
| Kerr geodesics with full analytic control | `KerrGeodesics` | Mathematica |
| an EMRI waveform, fast | `FastEMRIWaveforms` | Python |
| an EMRI waveform from self-force theory | `WaSABI` | Mathematica |
| a comparable-to-extreme mass-ratio surrogate | `BHPTNRSurrogate` | Python |
| first-order metric perturbation | `h1Lorenz` | C/C++ |
| second-order perturbation theory | `PerturbationEquations`, `SecondOrderRicci` | Mathematica, C++ |
| regularization parameters | `RegularizationParameters`, `Punctures` | Mathematica |
| high-order PN series at linear order in `q` | `PostNewtonianSelfForce` | Mathematica (data) |
| circular-orbit flux ground truth | `CircularOrbitSelfForceData` | Mathematica (data) |
| symbolic tensor calculus for black holes | `GeneralRelativityTensors` | Mathematica |

## Which knowledge layers these serve

| Repositories | Knowledge |
|---|---|
| `Teukolsky`, `ReggeWheeler`, `GremlinEq`, `pybhpt` | `skills/knowledge/04_black_holes/teukolsky_equation.md`, `teukolsky_asymptotics_and_boundary_conditions.md` |
| `qnm`, `QNM-Mathematica`, `SpinWeightedSpheroidalHarmonics` | `skills/knowledge/04_black_holes/kerr_qnm_spectrum.md`, `spherical_spheroidal_mode_mixing.md` |
| `KerrGeodesics`, `KerrGeoPy`, `kerrgeodesic_gw` | `skills/knowledge/04_black_holes/kerr_geodesics_and_the_carter_constant.md` |
| self-force group | `skills/knowledge/02_binary_dynamics/first_law_and_self_force_comparison.md` |
| `PostNewtonianSelfForce`, `CircularOrbitSelfForceData` | `skills/knowledge/02_binary_dynamics/circular_orbit_energy_and_flux.md` |
| EMRI waveform group | `skills/knowledge/03_waveform_modelling/modelling_approach_domains.md` |

## Install forms

| Kind | Form |
|---|---|
| Python | `pip install qnm`, `fastemriwaveforms`, `pybhpt`, `kerrgeopy` |
| Mathematica | `PacletInstall["Teukolsky"]`, `["ReggeWheeler"]`, `["QNM"]`, `["SpinWeightedSpheroidalHarmonics"]`, `["KerrGeodesics"]`, `["WaSABI"]` |
| SageMath | `sage -pip install kerrgeodesic_gw` |
| C/C++, Fortran | build from source; no packaged distribution advertised |

## Verified behaviour

**None.** This map indexes an organization; it makes no claim about the behaviour of
any package except `qnm`, whose behaviour is verified in
[`../qnm/CODEMAP.md`](../qnm/CODEMAP.md) against version 0.4.4. The `KerrGeoPy` and
`FastEMRIWaveforms` maps are readings of source, not executions.
