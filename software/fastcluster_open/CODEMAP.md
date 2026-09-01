# fastcluster_open — Code Map

> **Provenance.** Mapped against unversioned, repository state of 2024-12-16.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
fastcluster_open/
├── fastcluster.py                       # main driver script
├── classes.py                          # core data classes (Cluster, Binary, BH)
├── constants.py                        # physical constants
├── params.py                           # simulation parameters
├── peters.py                           # Peters (1964) orbital decay equations
├── peters_exchanges.py                 # orbital decay with exchange interactions
├── jimenez.py                          # Jimenez et al. cluster prescriptions
├── auxiliary.py                        # utility/helper functions
├── initialize_origbin.py              # initialize original binaries
├── initialize_dynbin.py               # initialize dynamically-formed binaries
├── initialize_nthgen.py               # initialize nth-generation (hierarchical) binaries
├── make_generation.py                  # hierarchical merger generation tracking
├── input/                               # input parameter files
├── analysis/                            # post-processing scripts
└── .gitlab-ci.yml                       # CI configuration
```

## Module guide

### `fastcluster.py` — main driver
Script-based entry point. Runs the full cluster simulation: initializes BH populations, forms binaries (original + dynamical), evolves orbital decay via Peters equations, tracks hierarchical mergers across generations.

### `classes.py` — data structures
Core data classes representing clusters, binaries, and individual BHs with their properties.

### `peters.py` / `peters_exchanges.py` — orbital evolution
Peters (1964) GW-driven orbital decay equations. `peters_exchanges.py` extends with dynamical exchange interactions.

### `initialize_*.py` — binary initialization
Three initialization pathways: original binaries (primordial), dynamical binaries (formed in cluster), and nth-generation binaries (from hierarchical mergers).

### `make_generation.py` — hierarchical mergers
Tracks merger products across generations, feeding remnants back into the cluster.

## Dependencies

**Hard:** numpy, scipy

## Entry points

Script-based (not a library):

```bash
python fastcluster.py input/params.ini
```
