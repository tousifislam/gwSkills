# cBHBd — Code Map

> **Provenance.** Mapped against cbhbd 1.0.1, repository state of 2026-06-30.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
cBHBd/
├── pyproject.toml
├── cbhbd/
│   ├── __init__.py                      # exports cluster, mergers, remnant, cbhbd
│   ├── cbhbd.py                        # main driver: cluster evolution + BBH assembly
│   ├── cluster.py                      # Cluster class: tidal field, mass function, BH population
│   ├── cluster_prescriptions.py        # star formation, IMF, metallicity prescriptions
│   ├── funcs.py                        # utility functions (timescales, cross-sections)
│   ├── mergers.py                      # BBH merger tracking and GW properties
│   └── remnant.py                      # remnant mass/spin/kick from merger products
├── tests/
│   ├── test_cluster.py
│   └── test_merger.py
└── examples/                            # example scripts
```

## Module guide

### `cbhbd.py` — main driver
Orchestrates cluster evolution: initializes a star cluster, evolves it in a tidal field, tracks BH population dynamics, forms BBH binaries, and records hierarchical mergers.

### `cluster.py` — cluster physics
`Cluster` class representing a star cluster with tidal field, initial mass function, BH mass spectrum, and dynamical properties (half-mass radius, velocity dispersion, escape velocity).

### `cluster_prescriptions.py` — astrophysical prescriptions
Star formation rates, initial mass functions, metallicity models, and BH mass prescriptions.

### `mergers.py` — merger tracking
Tracks BBH mergers, computes GW properties (SNR, detection rates), and manages hierarchical merger chains.

### `remnant.py` — remnant properties
Computes remnant mass, spin, and kick velocity from BBH merger products using fitting formulas.

## Dependencies

**Hard:** scipy, numpy, astropy, pandas, astro-ssptools

## Entry points

```python
import cbhbd
from cbhbd.cbhbd import *
from cbhbd.cluster import Cluster
```
