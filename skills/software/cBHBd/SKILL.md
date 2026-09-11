---
name: cBHBd
description: >
  Fast simulation of star cluster evolution in a tidal field together with the black hole
  binary population it produces, combining cluster evolution (ClusterBH) with black hole
  merger dynamics (BHBdynamics). Load this for cluster evolution with a tidal field, or
  population synthesis of BBH mergers in a time-evolving cluster.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [populations]
package: cbhbd
mapped_against: "cbhbd 1.0.1, repository state of 2026-06-30"
repository: https://github.com/cBHBd/cBHBd
repository_access: public
pypi: https://pypi.org/project/cbhbd/
documentation: repository examples/
related: [Rapster, fastcluster_open, gwGenealogy]
---

# cBHBd

The name is the join of its two halves: ClusterBH for cluster evolution, BHBdynamics for
the black hole mergers inside it. Its distinguishing feature relative to `Rapster` is
that the cluster evolves in a tidal field, so the escape velocity and the mass loss are
time-dependent inputs to the merger population rather than fixed parameters.

## Links

| | |
|---|---|
| Repository | https://github.com/cBHBd/cBHBd |
| PyPI | https://pypi.org/project/cbhbd/ |
| Install | `pip install cbhbd` |
| Import | `import cbhbd` |
| Documentation | `examples/` in the repository |
| Attribution | Antonini & Gieles (2020), Antonini et al. (2023), with updates by Fronimos Pouliasis et al. (2025), Chattopadhyay et al. (2026) and Marin Pina et al. (in prep). The repository README carries the exact citation form it asks for. |

## What it is for

| Task | Where to go |
|---|---|
| Run the full simulation | `cbhbd.cbhbd` |
| Cluster with tidal field | `cluster.Cluster` |
| IMF, star formation, metallicity | `cluster_prescriptions.py` |
| BBH merger tracking and GW properties | `mergers.py` |
| Remnant mass, spin, kick | `remnant.py` |
| Timescales and cross-sections | `funcs.py` |

## Minimal use

```python
import cbhbd
from cbhbd.cluster import Cluster
```

## Conventions and traps

- The tidal field is the point of this code. A run configured with a negligible tidal
  field is a different physical model, and the cluster mass loss history it produces is
  not the one the published results use.
- Hierarchical merger chains depend on the escape velocity at the time of each merger,
  which is evolving. Comparing against a fixed-`v_esc` code (or against `gwGenealogy`'s
  fixed-escape-velocity mode) is comparing two different setups.
- `astro-ssptools` is a hard dependency, alongside astropy and pandas.
- Note the mismatch between repository name (`cBHBd`) and import name (`cbhbd`).

## Structure

`CODEMAP.md` in this directory maps the driver, the cluster physics, the prescriptions,
and the merger and remnant modules.

## Falling back to exploration

Mapped against **cbhbd 1.0.1** (repository state of 2026-06-30). A newer release exists
on PyPI, so a version check is worth doing before relying on any signature here.

```python
import cbhbd
print(getattr(cbhbd, "__version__", "?"), cbhbd.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something. This map lists what was found; it never proves what is absent.
