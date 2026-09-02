# Rapster — Code Map

> **Provenance.** Mapped against rapster 2.10.3, repository state of 2026-06-29.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
Rapster/
├── rapster/
│   ├── __init__.py                      # exports cluster evolution + analysis functions
│   ├── run_cluster.py                  # main entry point: run_cluster()
│   ├── cluster_evolution.py            # cluster evolution driver (timestep loop)
│   ├── analyze_cluster.py             # post-simulation analysis
│   ├── plot_cluster.py                # visualization utilities
│   ├── binary_evolution.py            # compact binary evolution
│   ├── stellar_evolution.py           # stellar evolution (SEVN/Fryer prescriptions)
│   ├── remnant.py                     # compact remnant formation (BH/NS masses, spins)
│   ├── exchanges.py                   # dynamical exchange interactions
│   ├── three_body_binary.py           # three-body binary formation
│   ├── two_body_capture.py            # two-body GW capture
│   ├── triples.py                     # Kozai-Lidov triple dynamics
│   ├── tidal_disruptions.py           # tidal disruption events
│   ├── compact_accretion.py           # compact object accretion
│   ├── constants.py                   # physical constants
│   └── functions.py                   # utility functions
├── Example/                             # example scripts
├── Data/                                # reference data
└── .assets/                             # documentation assets
```

## Module guide

### `cluster_evolution.py` — main evolution loop
Drives cluster evolution: initializes cluster properties, forms binaries, evolves interactions, tracks mergers. Functions: `initialize_cluster()`, `form_binaries()`, `evolve_interactions()`, `update_cluster()`.

### `binary_evolution.py` — binary dynamics
Evolves compact binaries through hardening, GW inspiral, and merger.

### `stellar_evolution.py` — stellar physics
Maps initial stellar masses to compact remnants using SEVN and Fryer supernova prescriptions with natal kicks.

### `three_body_binary.py` / `two_body_capture.py` / `exchanges.py`
Dynamical formation channels: three-body binary formation, GW capture of unbound pairs, and exchange interactions.

### `triples.py` — Kozai-Lidov dynamics
Hierarchical triple interactions via the Kozai-Lidov mechanism.

### `tidal_disruptions.py`
Tidal disruption events by massive BHs.

## Dependencies

**Hard:** numpy, scipy, matplotlib

## Entry points

```python
from rapster.run_cluster import run_cluster
run_cluster(config_file="params.ini")

from rapster.analyze_cluster import analyze_cluster
results = analyze_cluster(output_dir="./output")
```
