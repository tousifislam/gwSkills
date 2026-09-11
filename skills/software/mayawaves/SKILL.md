---
name: mayawaves
description: >
  Reading and postprocessing numerical relativity simulations from the Maya catalog
  (Einstein Toolkit output): compact object trajectories and horizons, Psi4 modes with
  extrapolation to infinity, strain, and radiated energy, angular momentum and linear
  momentum. Load this for Maya catalog NR data or for converting raw Einstein Toolkit
  output into a standard HDF5 form.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [numerical_relativity]
package: mayawaves
mapped_against: "mayawaves 2025.12"
repository: https://github.com/MayaWaves/mayawaves
repository_access: public
pypi: https://pypi.org/project/mayawaves/
documentation: repository, and the Maya catalog site
related: [sxs, scri, gwModeller, gw_remnant]
---

# mayawaves

The Maya (Georgia Tech) counterpart to `sxs`. A `Coalescence` object wraps one simulation
HDF5 file and exposes compact objects, a radiation bundle, initial parameters and remnant
quantities. Unlike SXS data, Maya waveforms are natively Psi4 at finite extraction radii,
so extrapolation and the double time integration to strain are steps you take explicitly.

## Links

| | |
|---|---|
| Repository | https://github.com/MayaWaves/mayawaves |
| PyPI | https://pypi.org/project/mayawaves/ |
| Install | `pip install mayawaves` |
| Import | `from mayawaves.coalescence import Coalescence` |
| Issues | https://github.com/MayaWaves/mayawaves/issues |

## What it is for

| Task | Where to go |
|---|---|
| Load a simulation | `coalescence.Coalescence("simulation.h5")` |
| Trajectories, spins, horizons | `compactobject.CompactObject`, via `primary_compact_object` etc. |
| Psi4 modes, strain, radiated quantities | `radiation.RadiationBundle` / `RadiationSphere` / `RadiationMode` |
| Browse and download the catalog | `utils.catalogutils.Catalog`, `Parameter` |
| PN orbital frequency from separation | `utils.postnewtonianutils` |
| Raw Einstein Toolkit output to HDF5 | `utils.postprocessingutils` |

## Minimal use

```python
from mayawaves.coalescence import Coalescence
c = Coalescence("path/to/simulation.h5")

from mayawaves.utils.catalogutils import Catalog, Parameter
cat = Catalog()
cat.get_simulations(Parameter.MASS_RATIO, 4.0)
```

## Conventions and traps

- **Psi4 to strain is a double time integration, and it is where the artifacts come
  from.** Fixed-frequency integration introduces a low-frequency cutoff that has to be
  chosen; the choice shows up as drift and as a spurious offset in the `(2,0)` mode.
- Modes exist at several extraction radii. Extrapolation to infinity is a separate step
  with its own order parameter; a result quoted from a finite radius is a different
  number.
- Centre-of-mass drift correction is available and is not applied by default. It matters
  most for the kick and for higher modes.
- `Column` and `Parameter` enums are the intended access path for time-series columns and
  catalog filtering; positional indexing into the raw arrays is version-fragile.
- The catalog interface loads a pickled metadata file (`MAYAmetadata.pkl`), which carries
  the usual pickle version sensitivity.

## Structure

`CODEMAP.md` in this directory maps `Coalescence`, the compact-object and radiation
classes, and the three utility modules.

## Falling back to exploration

Mapped against **mayawaves 2025.12**. A newer release exists on PyPI, so check the
version before relying on any signature here.

```python
import mayawaves
print(getattr(mayawaves, "__version__", "?"), mayawaves.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something. This map lists what was found; it never proves what is absent.
