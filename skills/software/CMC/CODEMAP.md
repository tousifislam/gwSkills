# CMC — Code Map

> **Provenance.** Mapped against CMC-COSMIC at commit `e919b44`, dated 2026-08-31, read
> 2026-09-02. Every path below is relative to the repository root. No path here is tied to
> any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
src/
├── cmc/              # the Henon orbit-averaging dynamics: the main loop
├── bse_wrap/         # the bridge to COSMIC's BSE stellar and binary evolution
├── fewbody-0.24/     # direct few-body integration of strong encounters
├── common/
├── utils/
└── libs/
include/              # headers, 38 of them
cuda/                 # optional GPU paths
examples/             # working parameter files: THE model definition
docs/
cmake/, CMakeLists.txt, CMCConfig.h.in
ci/
requirements.txt
```

## Module guide

### `src/cmc/` — the dynamics
The Henon-style orbit-averaged Monte Carlo. Advances the cluster in steps related to the
relaxation time, treating two-body relaxation statistically and sampling encounters. **This
directory is the method**; everything else is physics it delegates.

### `src/bse_wrap/` — the stellar evolution bridge
Wraps `BSE`, the same lineage [`../COSMIC/SKILL.md`](../COSMIC/SKILL.md) is built on. This
is why the repository is named CMC-COSMIC: **the two codes share the stellar evolution**,
so a wind prescription or a kick distribution set in COSMIC's terms applies here.

### `src/fewbody-0.24/` — strong encounters
Direct integration of small-`N` encounters, because those are exactly what orbit averaging
cannot resolve. **The existence of this directory is the statement of the method's
boundary**: encounters that matter individually are handed off rather than averaged.

### `include/`
Headers, including the structures for stars, binaries and the cluster state. Reading the
cluster state structure shows what is tracked and therefore what can be output.

### `examples/`
Working parameter files. **In a code with no Python API, the parameter file is the
interface**, so this directory is the practical entry point and the honest record of what a
published run configured.

### `cuda/`
Optional GPU acceleration for parts of the calculation. Performance, not physics.

## Build

CMake, with MPI. `requirements.txt` covers the Python-side tooling only. The `Dockerfile`
is the most reliable way to get a working build, since the dependency set spans MPI, GSL,
HDF5 and a Fortran compiler for the BSE core.

## Language mix

Roughly 9 C/C++ sources with 38 headers, plus the Fortran BSE inside the wrapper and 6
Python files for tooling. **The physics is not in Python**, and this is the second code in
this tree after [`../COMPAS/SKILL.md`](../COMPAS/SKILL.md) where that is worth saying
plainly.

## Relationship to the other cluster codes

| | |
|---|---|
| **`CMC`** | **orbit-averaged Monte Carlo, full cluster evolution, million stars** |
| [`Rapster`](../Rapster/SKILL.md) | fast semi-analytic cluster populations with explicit channels |
| [`cBHBd`](../cBHBd/SKILL.md) | cluster evolution in a tidal field, and its black hole binaries |
| [`fastcluster_open`](../fastcluster_open/SKILL.md) | script-based hierarchical mergers |

CMC is the expensive, detailed end of that range: the others trade resolution for the
ability to sweep a population of clusters.
