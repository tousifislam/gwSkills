# COMPAS: code map

**Provenance.** Mapped against COMPAS at commit `e728869`, dated 2026-08-26, read 2026-09-02. Paths are relative to the repository root. Where the installed code disagrees with this map, the code wins; see `Falling back to exploration` in `SKILL.md`.

## Directory structure

```
src/                                # THE PHYSICS, in C++ (35 .cpp, 43 .h)
├── BaseStar.cpp/.h                 # single-star evolution interface
├── BaseBinaryStar.cpp/.h           # binary evolution: the main loop
├── BinaryConstituentStar.cpp/.h    # a star inside a binary
├── BH.cpp/.h                       # black hole formation and properties
├── HeGB.cpp/.h                     # helium giant branch, and the other stellar types
├── Star.cpp, Log.cpp, utils.cpp
compas_python_utils/                # THE ANALYSIS, in Python
├── compas_runner.py                # drive runs
├── cosmic_integration/             # population into a rate: SFH convolution
├── detailed_evolution_plotter/     # per-system evolution plots
├── preprocessing/
├── h5view.py, h5copy.py, h5sample.py   # inspect, subset and sample the output
└── debugging_utils.py
py_tests/
online-docs/
compas_matlab_utils/
misc/
```

## Module guide

### `src/`: the physics
One class per stellar type, all deriving from `BaseStar`. `BaseBinaryStar` holds the binary
evolution loop: mass transfer, common envelope, supernovae and the orbital response. Every
prescription lives here, each selected by a command-line option parsed into an enum.

`BaseBinaryStar.h` gives the structure of one timestep, the fastest way to see what the code
does per system.

### `compas_python_utils/h5view.py`: output inspection
Prints the group and dataset structure of a COMPAS HDF5 file. `h5copy.py` extracts subsets
and `h5sample.py` samples them; a population file is often too large to load whole.

### `compas_python_utils/cosmic_integration/`: rates
Convolves the metallicity-dependent population with a star-formation history and a
metallicity distribution to produce a merger rate as a function of redshift. Its assumptions
are separate from the evolution's and frequently dominate the quoted uncertainty.

### `compas_python_utils/detailed_evolution_plotter/`
Consumes the detailed per-timestep output, which is a separate and much larger output mode
than the population summary.

### `compas_python_utils/compas_runner.py`
Drives runs, including grids over parameters, and shows how a prescription scan is set up.

### `py_tests/`
The Python-side tests. The C++ side is exercised through the runs rather than through unit
tests, so a physics change is checked by comparing populations.

## Build

C++ with a `Makefile` under `src/`, plus a `Dockerfile` for a reproducible environment.
`setup.py` installs the Python utilities only, not the simulator.

## Dependencies

C++: `boost`, `gsl`, `hdf5`. Python: `numpy`, `scipy`, `pandas`, `h5py`, `astropy`,
`matplotlib`.

## Relationship to COSMIC

Independent implementations of overlapping physics.
[`../COSMIC/SKILL.md`](../COSMIC/SKILL.md) is BSE-derived with a Fortran core and a Python
interface; COMPAS is a fresh C++ implementation driven from the command line. Where they
disagree, neither is the reference, and the disagreement measures prescription uncertainty
rather than a bug.
