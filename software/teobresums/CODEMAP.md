# teobresums (TEOBResumS) — Code Map

> **Provenance.** Mapped against TEOBResumS Dali branch, repository state of 2026-07-10.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
teobresums/
├── C/
│   └── src/
│       ├── TEOBResumS.c                # main driver
│       ├── TEOBResumS.h                # header with all declarations
│       ├── TEOBResumSDynamics.c        # EOB dynamics integration
│       ├── TEOBResumSFits.c            # NR-calibrated fitting coefficients
│       ├── TEOBResumSFlux.c            # gravitational wave energy flux
│       ├── TEOBResumSInitialConditions.c # initial conditions solver
│       ├── TEOBResumSMetric.c          # EOB metric potentials
│       ├── TEOBResumSPars.c            # parameter handling
│       ├── TEOBResumSPostAdiab.c       # post-adiabatic approximation
│       ├── TEOBResumSWaveform.c        # waveform computation (multipolar)
│       ├── TEOBResumSUtils.c           # utility functions
│       ├── TEOBResumSOMP.c             # OpenMP parallelization
│       └── SpecialFuns.c               # special mathematical functions
├── Python/
│   ├── pyproject.toml                   # Python package config
│   ├── setup.py                        # C extension build script
│   ├── TEOBResumSWrap.c               # C-to-Python wrapper (CPython extension)
│   └── Examples/
│       ├── ExampleGW150914.py
│       ├── ExampleEccentricBBH.py
│       ├── ExampleEccentricPrecessingBBH.py
│       ├── ExampleHyperbolicBBH.py
│       └── ExampleMatch.py
├── PyCBC/
│   ├── teobresums.py                   # PyCBC plugin
│   └── setup.py
├── Mathematica/
│   ├── Rholm_orb_6PN.m                 # 6PN residual amplitude coefficients
│   └── clm_to_c.py                     # Mathematica-to-C coefficient converter
├── Matlab/SNR/                          # Matlab SNR computation tools
├── Utils/
│   ├── eobutils.py                     # Python utilities for EOB analysis
│   ├── parfile.py                      # parameter file handler
│   ├── multipleruns.py                 # batch run manager
│   └── iterateNQC.py                   # NQC iteration
└── Validation/tests/                    # integration and unit tests
```

## Module guide

### `C/src/` — core EOB engine
Full C implementation of the TEOBResumS effective-one-body model. Handles BBH, BNS, and BHNS systems with quasi-circular or generic (eccentric/hyperbolic) orbits, precessing and non-precessing spins, and higher multipolar modes.

### `Python/` — Python bindings
CPython extension module (`EOBRun_module`) wrapping the C core. Built via `setup.py` which compiles all C sources into a shared library. Installed from the Dali branch.

### `PyCBC/` — PyCBC integration
Plugin for using TEOBResumS waveforms within the PyCBC framework.

### `Utils/` — analysis utilities
Python utilities for parameter file handling, batch runs, EOB analysis, and NQC coefficient iteration.

## Dependencies

**Build:** C compiler (gcc/clang), Python development headers

**Python runtime:** numpy, scipy, matplotlib

## Entry points

```python
import EOBRun_module as EOB

pars = {'q': 3.0, 'chi1': 0.5, 'chi2': 0.0, ...}
t, hp, hc = EOB.EOBRunPy(pars)
```
