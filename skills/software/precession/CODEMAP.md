# precession: code map

**Provenance.** Mapped against precession 2.1.2, repository state of 2026-06-06, paths relative to the repository root. Where the installed code disagrees with this map, the code wins. Read `Falling back to exploration` in `SKILL.md` first.

## Directory structure

```
precession/
├── pyproject.toml, setup.py
├── precession/
│   ├── __init__.py                      # re-exports precession.py
│   ├── __version__.py                  # version string
│   ├── precession.py                   # entire library in a single module
│   └── eccentricity.py                # eccentricity extensions (v2)
├── utils/
│   └── dstrings_builder.py            # docstring generation utility
└── docs/                                # Sphinx documentation
```

## Module guide

### `precession.py`: core library
Single-file library implementing multi-timescale dynamics of precessing BH binaries. Key capabilities:
- Closed-form solutions for spin precession on the precession timescale
- Orbit-averaged inspiral integration on the radiation-reaction timescale
- Remnant mass, spin, and kick estimation
- Morphological classification of spin-precession dynamics
- Effective potentials and spin-orbit resonances

### `eccentricity.py`: eccentricity module
v2 extension adding eccentricity to the precession dynamics framework.

## Dependencies

**Hard:** numpy, scipy

## Entry points

```python
import precession

# All functions are in the top-level namespace
precession.evolve_precession(...)
precession.inspiral(...)
precession.remnant(...)
```
