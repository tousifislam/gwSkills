# COSMIC — Code Map

> **Provenance.** Mapped against COSMIC at commit `ebc3a70`, dated 2026-08-04, read
> 2026-09-02. Every path below is relative to the repository root. No path here is tied to
> any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
src/cosmic/
├── __init__.py
├── evolve.py            # Evolve.evolve: the interface to the Fortran BSE core
├── sample/              # initial-condition samplers and InitialBinaryTable
├── utils.py             # conversions, rate helpers, table manipulation
├── checkstate.py        # evolutionary state bookkeeping
├── consts.py            # physical constants and stage codes
├── plotting.py          # standard population diagnostics
├── get_commit_hash.py   # provenance of a run
└── _version.py
src/                     # the Fortran BSE sources, built by meson
bin/                     # command-line drivers
examples/                # worked populations
docs/
├── create_settings_html.py     # generates the authoritative BSEDict reference
├── generate_default_bsedict.py # the defaults, in one place
└── create_params_ini.py
```

## Module guide

### `evolve.py` — `Evolve`
The Python side of the Fortran core. `Evolve.evolve(initialbinarytable, BSEDict, ...)`
returns four tables:

| table | contains |
|---|---|
| `bpp` | one row per **evolutionary stage change**: an event log |
| `bcm` | the state sampled at **fixed times** |
| `initC` | initial conditions sufficient to reproduce a system |
| `kick_info` | supernova kick magnitudes and directions |

**`bpp` and `bcm` answer different questions** and mixing them is the common error.

### `sample/`
`InitialBinaryTable` and the samplers, including `independent` and the multidimensional
options. Returns the population **and** the normalisation: `mass_singles`,
`mass_binaries`, `n_singles`, `n_binaries`. **Those four are what a rate is divided by**,
not the number of rows.

The convergence machinery stops sampling when the distribution of interest is stable, which
means the row count is a consequence rather than a setting.

### `consts.py`
Physical constants and, more importantly, the **stellar type codes**. The integers in
`bpp` and `bcm` that label a main-sequence star, a Hertzsprung-gap star, a white dwarf, a
neutron star or a black hole are defined here, and reading them is a prerequisite to
reading any output.

### `checkstate.py`
Evolutionary state bookkeeping, including whether a system is in a state the prescriptions
handle.

### `utils.py`
Conversions, table filtering, and the helpers for turning a population into a rate. This
is where the star-formation-history weighting is applied if it is applied.

### `docs/generate_default_bsedict.py` and `docs/create_settings_html.py`
**These generate the documentation from the code**, so they are the authoritative statement
of what flags exist and what their defaults are. Read them rather than a paper's appendix.

### `bin/`
Command-line drivers for running a population without writing Python.

## Dependencies

`numpy`, `scipy`, `pandas`, `astropy`, `h5py`, `matplotlib`, `tqdm`, and a Fortran
compiler. The build is `meson` based, declared in `pyproject.toml` and `meson.build`.

## Relationship to the other population codes in this tree

| | |
|---|---|
| **`COSMIC`** | **isolated binary evolution, BSE lineage, metallicity grids** |
| [`COMPAS`](../COMPAS/SKILL.md) | isolated binary evolution, independent C++ implementation |
| [`CMC`](../CMC/SKILL.md) | dense cluster dynamics, uses COSMIC for the stellar evolution |
| [`Rapster`](../Rapster/SKILL.md) | cluster populations with explicit formation channels |
| [`McFACTS`](../McFACTS/SKILL.md) | the AGN disc channel |

**`COSMIC` and `COMPAS` are independent implementations of overlapping physics**, which
makes disagreement between them informative rather than a bug in one.
