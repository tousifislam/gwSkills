# Dendro-GR: module guide

**Provenance.** Read at commit `b3261e2`, 2026-05-07, on 2026-09-02. C++ with CUDA, built
with CMake, and a Python code-generation stage. **If the code in front of you disagrees with
this map, the code wins.**

## Top level

| Path | Role |
|---|---|
| `BSSN_GR/` | The physics module: BSSN evolution, initial data, extraction |
| `CodeGen/` | Python code generation for the right-hand sides |
| `Maxwell/`, `Fluid/` | Other physics modules on the same framework |
| `cmake-modules/`, `CMakeLists.txt` | Build |
| `scripts/` | Helpers |
| `doc/` | Such documentation as exists |

**Dendro itself is a separate repository**, `paralab/Dendro-5.01`, and is the octree,
wavelet and parallel infrastructure. This repository is the GR application on top of it.

## `BSSN_GR/`

| Path | Role |
|---|---|
| `include/` | Headers, and the authoritative parameter list |
| `src/` | Implementation, including the generated right-hand sides |
| `cuda/`, `cuda_gr/` | GPU paths |
| `pars/` | Parameter files by mass ratio, plus scaling configurations |
| `experiment_scripts/` | The strong- and weak-scaling runs from the papers |
| `depreciated/` | Superseded code, spelled as found |

### `include/`, the files that matter

| Header | Holds |
|---|---|
| `parameters.h` | **Every runtime parameter**; the real documentation |
| `bssnCtx.h`, `rkBSSN.h` | The solver context and Runge-Kutta driver |
| `rhs.h`, `hadrhs.h`, `derivs.h` | Right-hand sides and finite differencing |
| `bssn_constraints.h` | Hamiltonian and momentum constraints |
| `gwExtract.h`, `psi4.h` | Waveform extraction |
| `swsh.h`, `sph.h`, `lebedev.h` | Spin-weighted harmonics and sphere quadrature |
| `aeh.h`, `bssnAEH.h` | Apparent horizon |
| `adm2bssn.h` | Variable conversion at initialisation |
| `TPUtilities.h`, `bh.h` | Two-punctures initial data support |
| `grUtils.h`, `grDef.h`, `physcon.h` | Definitions and physical constants |
| `dataUtils.h`, `profile_params.h` | IO and profiling |
| `rhsTestBed.h` | Right-hand side testing harness |

### Generated right-hand sides in `src/`

| File | Variant |
|---|---|
| `bssneqs_eta_const_rochester_gauge.cpp` | Rochester gauge, constant `eta` |
| `bssneqs_eta_const_rochester_gauge_SSL.cpp` | The same with SSL |
| `bssn_eqns_SSL_HD.cpp`, `bssn_eqns_SSL_HDdxsq.inc.cpp` | SSL, high-derivative variants |
| `bssneqs_CAHD_noSSL.inc.cpp` | CAHD damping without SSL |
| `bssn_eqns_SSL_HD_HAM_INCLUDED.inc.cpp` | With the Hamiltonian constraint included |

**These are alternative formulations, selected at build time.** Two runs compiled from
different files are not two runs of the same code.

Also in `src/`: `bssnCtx.cpp` (the context), `bssn_constraints.cpp`, `bssnAEH.cpp`, and
`bssn.par.json` as an in-tree parameter example.

## `pars/`

| File | Case | Formats |
|---|---|---|
| `q1`, `q2`, `q4`, `q8` | The documented examples | `.par.json` and `.par.toml` |
| `q12`, `q16`, `q24`, `q32` | High mass ratio configurations | **`.par.toml` only** |
| `q1.tinytest` | Smoke test | both |

**The README's `pars/scaling/q1_r2.2.par.json` does not exist at this commit**, nor does
the `container/` directory it describes.

Parameters to find first in `parameters.h`: `BSSN_IO_OUTPUT_FREQ`, `BSSN_CHECKPT_FREQ`,
`BSSN_GW_L_MODES`, `BSSN_GW_RADAII`, and the wavelet tolerance controlling refinement.

## `CodeGen/`

Python, using `sympy` and `cogapp`, emitting the C++ right-hand sides. Build-time
dependencies: `sympy numpy numba quaternion spherical_functions cogapp quadpy`.

**If you need to change the equations, this is where you change them**, not `src/`.

## Reading order

1. `ReadMe.md`
2. `BSSN_GR/pars/q1.par.json`
3. `BSSN_GR/include/parameters.h`
4. `BSSN_GR/include/bssnCtx.h` and `rkBSSN.h`
5. `BSSN_GR/include/gwExtract.h`, `psi4.h`, `lebedev.h`
