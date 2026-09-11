---
name: CMC
description: >
  Henon-style orbit-averaged Monte Carlo for the long-term evolution of dense star
  clusters, with COSMIC for stellar evolution and fewbody for strong encounters. Load this
  before modelling a globular cluster, interpreting a cluster-channel merger rate, or
  reading the CMC catalog. Covers the orbit averaging that makes million-star runs
  possible and what it therefore cannot resolve, and the three codes that have to agree
  inside one run.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [populations]
package: cmc
mapped_against: "CMC-COSMIC at commit e919b44, 2026-08-31, read 2026-09-02"
repository: https://github.com/ClusterMonteCarlo/CMC-COSMIC
repository_access: public
pypi: none
documentation: https://clustermontecarlo.github.io
related: [COSMIC, Rapster, fastcluster_open, cBHBd, gwGenealogy, precession]
knowledge:
  - knowledge/08_black_hole_astrophysics/star_cluster_dynamics.md
  - knowledge/08_black_hole_astrophysics/dynamical_hardening_and_gw_crossover.md
  - knowledge/08_black_hole_astrophysics/cluster_formation_and_fragmentation.md
  - knowledge/08_black_hole_astrophysics/core_collapse_and_evaporation.md
---

# CMC

The **Cluster Monte Carlo** code: a Henon-style orbit-averaging method for collisional
stellar dynamics, carrying the physics needed for the long-term evolution of a dense star
cluster. It is the code behind the CMC cluster catalog.

**Orbit averaging is the whole idea and the whole limitation.** Rather than integrating
every star's orbit, the method advances the cluster in units of a relaxation time using a
statistical treatment of two-body encounters. That is what makes a million-star cluster
evolvable to a Hubble time, and it is why anything happening on an orbital timescale is
outside the method by construction.

`skills/knowledge/08_black_hole_astrophysics/star_cluster_dynamics.md` gives the physics
this implements.

## Links

| | |
|---|---|
| Repository | https://github.com/ClusterMonteCarlo/CMC-COSMIC |
| PyPI | not on PyPI, build from the repository |
| Documentation | https://clustermontecarlo.github.io |

## Entry point

A compiled MPI executable driven by a parameter file, not a Python API. Build with CMake,
then run with an input cluster model and a `.ini`-style parameter file. The `examples/`
directory holds working configurations.

## Conventions and traps

**Three codes have to agree inside one run.** `CMC` supplies the dynamics, **`COSMIC`
supplies the stellar and binary evolution** through `bse_wrap`, and **`fewbody`** resolves
strong few-body encounters directly. **A physical prescription is therefore set in more
than one place**, and a stellar-evolution question about a CMC run is usually a
[`../COSMIC/SKILL.md`](../COSMIC/SKILL.md) question.

**Time is measured in relaxation times, not years.** Output timesteps and much of the
internal bookkeeping are in `N`-body or relaxation units. Converting to physical units
requires the cluster's mass, radius and particle number, and getting that conversion wrong
rescales every timescale in the result.

**Orbit averaging cannot resolve orbital-timescale physics.** Anything that depends on
where a star is in its orbit, rather than on its orbital energy and angular momentum, is
outside the method. This is why strong encounters are handed to `fewbody` instead of being
treated statistically, and it bounds what the code can say about, for example, eccentric
mergers formed during a single encounter.

**The binary fraction and the initial mass function are the dominant inputs.** A cluster's
compact-binary output is set by them more than by most of the dynamical parameters, and
they are inputs rather than outcomes.

**Gravitational-wave mergers are an output at the end of a long chain.** Dynamical
hardening drives a binary to the point where gravitational radiation takes over; see
`skills/knowledge/08_black_hole_astrophysics/dynamical_hardening_and_gw_crossover.md` for
where that crossover sits. **The eccentricity at crossover is the observable, and it is
recorded far from the band it would be measured in**, which is the argument
`skills/ideas/astrophysics/dense_cluster_dynamics.md` derives: `e = 0.9` at `1` mHz is
`9e-4` by `10` Hz.

**CUDA support exists and is optional.** A `cuda/` tree ships; whether a build uses it
changes performance and not physics, and a result should record which.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `src/cmc/` is the dynamics,
`src/bse_wrap/` the bridge to COSMIC's stellar evolution, `src/fewbody-0.24/` the direct
few-body integrator, `include/` the headers, and `examples/` the working configurations.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `e919b44`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`examples/` for a working parameter file, since the parameter file is the model, then
`src/cmc/` for the main loop.

A good probe: evolve a small cluster and confirm core collapse occurs on the timescale
`skills/knowledge/08_black_hole_astrophysics/core_collapse_and_evaporation.md` predicts.
**If the timescale is wrong, the unit conversion is the first suspect**, not the physics.
