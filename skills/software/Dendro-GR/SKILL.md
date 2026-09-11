---
name: Dendro-GR
description: >
  The Paralab's octree-based, wavelet-adaptive, multi-GPU numerical relativity framework:
  BSSN on a distributed octree with a code generator, targeting binary black holes at mass
  ratios up to 100:1. Load this when the question is high mass ratio or GPU scaling, since
  that is the gap it was built for. Its refinement is wavelet-driven rather than
  criterion-driven, which changes what a convergence study means.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [numerical_relativity]
package: Dendro-GR
mapped_against: "Dendro-GR at commit b3261e2, 2026-05-07, read 2026-09-02"
repository: https://github.com/paralab/Dendro-GR
repository_access: public
pypi: none
documentation: none
related: [GRChombo, mayawaves, sxs, scri, BHPTNRSurrogate, bhptoolkit]
knowledge:
  - knowledge/10_numerical_relativity/the_3plus1_decomposition_and_hyperbolicity.md
  - knowledge/10_numerical_relativity/the_2005_breakthrough.md
  - knowledge/10_numerical_relativity/choosing_coordinates.md
  - knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md
  - knowledge/10_numerical_relativity/initial_data_and_junk_radiation.md
  - knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md
---

# Dendro-GR

`Dendro-GR` couples the **Dendro** parallel octree framework, with wavelet adaptive
multiresolution, to a BSSN physics module and a node-local **code generator**. Its README
states the target plainly: **binary black holes at mass ratios on the order of 100:1**, and
it reports being the first highly scalable adaptive multi-GPU numerical relativity code
performing binary black hole mergers, with weak scaling to `229,376` x86 cores on Frontera.

**The mass ratio target is why this code belongs in this tree.**
`skills/ideas/waveform_modelling/intermediate_mass_ratio_gap.md` records the gap between
what numerical relativity reaches and what perturbation theory covers, and
`skills/knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md`
records that surrogate training sets are `1528` simulations in seven dimensions, **`2.85`
points per dimension**, because each point is a supercomputer run. **A code that makes
those runs cheaper or reaches further in `q` moves both numbers**, and the shipped
parameter files go to `q32`.

## Links

| | |
|---|---|
| Repository | https://github.com/paralab/Dendro-GR |
| PyPI | not on PyPI |
| Documentation | none beyond `ReadMe.md` and `doc/` |

## Entry point

Two executables, run in order:

```bash
./BSSN_GR/tpid q1.par.json <threads>                       # two-punctures initial data
mpirun -np <nGPUs> ./BSSN_GR/bssnSolverCUDA q1.par.json 1  # GPU evolution
mpirun -np <nCPUs> ./BSSN_GR/bssnSolverCtx  q1.par.json 1  # CPU evolution
```

Build targets: `bssnSolverCtx` (CPU), `bssnSolverCUDA` (GPU), `tpid` (initial data).
`-DWITH_CUDA=ON` builds both CPU and GPU paths.

**You must create `vtu/`, `cp/` and `dat/` relative to the executable before running**, for
output, checkpoints and diagnostics respectively. The code does not create them.

## Conventions and traps

**Refinement is wavelet-driven, not criterion-driven, and this is the central difference
from a Chombo-style code.** Wavelet adaptive multiresolution refines where the wavelet
coefficients of the solution exceed a tolerance, so **the grid is a function of the
solution rather than of a hand-written tagging rule** such as
[`../GRChombo/SKILL.md`](../GRChombo/SKILL.md)'s `ChiTaggingCriterion`.

Two consequences worth stating:

- **Convergence testing means varying the wavelet tolerance, not only the base
  resolution.** A study that halves the grid spacing while holding the tolerance fixed has
  not halved the error everywhere.
- **The waveform extraction spheres are not automatically well resolved.** The wavelet
  criterion tracks features of the metric, and the far field where `psi_4` is read off is
  smooth by construction, so it is exactly where refinement is cheapest to drop.

**Gravitational waves are extracted by observers at fixed radii, set in the parameter
file.** `"BSSN_GW_RADAII": [50,60,70,80,90,100]` and `"BSSN_GW_L_MODES": [2,3,4]`.
**Six radii is the right design**, because
`skills/knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md`
records that finite-radius extraction is a systematic that only multiple radii can expose.
Extrapolation to infinity is still yours to do.

**Parameter files exist in two formats, and the split is not cosmetic.** `pars/` carries
`.par.json` and `.par.toml` for `q1`, `q2`, `q4` and `q8`, but **`q12`, `q16`, `q24` and
`q32` exist only as `.toml`.** The README documents the `.json` invocation throughout, so
**the high mass ratio configurations are exactly the ones the documented path cannot
read.** TOML support comes from the `lib/toml11` git submodule, which a `--depth 1` clone
without `--recurse-submodules` will not fetch.

**Mass ratio coverage is the headline, and it should be read carefully.** A `q32`
parameter file existing is not the same as a published, converged `q32` waveform. Treat
these as configurations the authors ran, and read the scaling papers before assuming any
one of them resolves a waveform rather than demonstrating that the code runs.

**`q1.tinytest.par.json` is the smoke test.**

**The physics is generated, not written.** `CodeGen/` produces the BSSN right-hand sides,
and `BSSN_GR/src/` contains several generated variants:
`bssneqs_eta_const_rochester_gauge.cpp`, `..._SSL.cpp`, `bssn_eqns_SSL_HD.cpp`,
`bssneqs_CAHD_noSSL.inc.cpp`. **`SSL` and `CAHD` are different damping and gauge choices,
compiled in.** Which file your build uses is a build-time decision, not a runtime one, and
it changes the equations being solved. Check the `CMakeLists.txt` before comparing two runs.

**Code generation has its own Python dependencies**, `sympy numpy numba quaternion
spherical_functions cogapp quadpy`, needed at build time rather than run time.

**`depreciated/` is spelled that way in the tree and contains an older right-hand side.**
Do not read it for current behaviour.

**The README describes a Singularity container definition under `container/`, and that
directory is absent at this commit.** The README's `sudo singularity build --sandbox
dgr-cuda dgr.def` cannot be run as written. Likewise the README points at
`BSSN_GR/pars/scaling/q1_r2.2.par.json` for strong scaling, and `pars/scaling/` does not
exist either. **Treat the README's paths as aspirational and the tree as authoritative.**

**`aeh.h` and `bssnAEH.cpp` are the apparent-event-horizon machinery**, `lebedev.h` and
`swsh.h` the Lebedev quadrature and spin-weighted spherical harmonics used to project the
extracted signal onto modes. **The quadrature order on the extraction sphere is part of the
mode-mixing error budget.**

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `b3261e2`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`ReadMe.md` and `BSSN_GR/pars/q1.par.json` first, then `BSSN_GR/include/parameters.h` for
what every parameter means, then `BSSN_GR/include/gwExtract.h` and `psi4.h`.

A good probe: run `q1.tinytest.par.json`, then **compare the `(2,2)` amplitude across the
six extraction radii after scaling by `r`**. They should agree to within the extraction
systematic and disagree in a way that is monotonic in `r`. If the disagreement is not
monotonic, the extraction spheres are under-resolved, which is the specific failure the
wavelet criterion invites.
