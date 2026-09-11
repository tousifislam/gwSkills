---
name: scri
description: >
  Manipulation of asymptotic gravitational waveforms in spin-weighted spherical harmonic
  decomposition: WaveformModes containers, the full BMS group (supertranslations, boosts,
  rotations), Bondi-gauge asymptotic data with its charges and constraints, extrapolation
  to null infinity, and frame fixing (superrest, corotating, coprecessing). Load this for
  BMS transformations, superrest frame mapping, Bondi charges, or CCE data.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [numerical_relativity, waveform_modelling]
package: scri
mapped_against: "scri 2024.0.13"
repository: https://github.com/moble/scri
repository_access: public
pypi: https://pypi.org/project/scri/
documentation: https://scri.readthedocs.io/
related: [sxs, qnmfits, pyseobnr, gw-polarizations-and-modes]
---

# scri

The BMS machinery. Where `sxs` gives you mode data, `scri` gives you the transformation
group acting on it, and the asymptotic charges that make the transformations meaningful.
`AsymptoticBondiData` holds psi0 through psi4 plus sigma in one object, which is what
makes constraint checking and charge computation possible.

## Links

| | |
|---|---|
| Repository | https://github.com/moble/scri |
| PyPI | https://pypi.org/project/scri/ |
| Install | `pip install scri` |
| Import | `import scri` |
| Documentation | https://scri.readthedocs.io/ |

## What it is for

| Task | Where to go |
|---|---|
| Mode time series container | `waveform_modes.WaveformModes` |
| Time and angular derivatives on modes | `modes_time_series.ModesTimeSeries` (`dot`, `int`, `eth`) |
| BMS transformations | `bms_transformations.py` |
| Bondi mass, momentum, angular momentum | `asymptotic_bondi_data/bms_charges.py` |
| Bianchi identity constraint checks | `asymptotic_bondi_data/constraints.py` |
| Superrest frame | `asymptotic_bondi_data/map_to_superrest_frame.py` |
| Corotating / coprecessing frames | `rotations.py`, `WaveformModes` frame methods |
| Extrapolation to null infinity | `extrapolation.py` |
| Energy and momentum flux | `flux.py` |
| Centre-of-mass drift correction | `SpEC/com_motion.py` |
| LVC NR injection format | `LVC/file_io.py` |

## Minimal use

```python
import scri
from scri.asymptotic_bondi_data.map_to_superrest_frame import map_to_superrest_frame
```

## Conventions and traps

- **A waveform without a stated BMS frame is ambiguous.** Supertranslation freedom means
  two correct codes can produce different-looking strain for the same spacetime. Fixing
  to the superrest frame is what makes a comparison meaningful, and it is a step people
  skip.
- `WaveformBase` tracks `dataType`, `frameType`, and scaling flags in metadata, and the
  library uses them. Constructing a `WaveformModes` by hand with the wrong flags produces
  transformations that run and are wrong.
- Memory shows up as a non-zero `(2,0)` mode and interacts with frame fixing; the two
  cannot be treated independently.
- The dependency stack is heavy and version-sensitive: `numba`, `quaternion`,
  `spherical_functions`, `spinsfast`. `spinsfast` in particular is the usual install
  failure. `pyseobnr` and `qnmfits` both depend on `scri`, so its constraints propagate.
- Extrapolation order is a choice here as it is in `sxs`, and the two packages must agree
  on it when used together.

## Structure

`CODEMAP.md` in this directory maps the waveform classes, the asymptotic Bondi data
subpackage, the BMS transformations, and the SpEC and LVC I/O layers.

## Falling back to exploration

Mapped against **scri 2024.0.13**.

```python
import scri
print(scri.__version__, scri.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something. This map lists what was found; it never proves what is absent.
