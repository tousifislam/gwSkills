---
name: gwModeller
description: >
  A waveform modelling toolkit combining post-Newtonian analytic expressions (to 4.5PN
  phasing, 3.5PN modes, 5.5PN test-mass), loaders for six NR catalogs (SXS, RIT, Maya,
  CoRe, ICCUB, BAM), ppBHPT simulation handling and calibration, a paper-by-paper library
  of eccentricity parametrizations, GW memory, denoising, SVD and hybridization. Load this
  when you need a PN coefficient at a stated order, an NR waveform from a named catalog,
  or an eccentricity definition traced to a specific paper and equation.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling, numerical_relativity, perturbation_theory]
package: gwModeller
mapped_against: "gwModeller 0.2.0, repository state of 2026-08-19"
repository: https://github.com/tousifislam/gwModeller
repository_access: restricted
pypi: none
documentation: repository tutorial/ and gwModeller/eccentricity/references.txt
related: [gwModels, BHPTutils, gwtools, gwMiner, teobresums, pyseobnr]
---

# gwModeller

The largest map in this tree, and the one organised most explicitly around papers. Its
`eccentricity/` subpackage is a module-per-paper library: `Moore2016_*`, `KG2006_*`,
`Gamboa2024_*`, `Laxman2026_*`, `Sridhar2024_*`, `Tiec2011_*`, `Mora2002_*`,
`Islam2023_*`, each function carrying the equation number it implements. That structure
is what makes the package usable as a reference rather than only as a library: when two
papers define eccentricity differently, both definitions are present under their own
names instead of one silently winning.

## Links

| | |
|---|---|
| Repository | https://github.com/tousifislam/gwModeller (access-controlled at time of mapping) |
| PyPI | not on PyPI |
| Install | clone and `pip install -e .` |
| Import | `import gwModeller` |
| Documentation | `tutorial/` in the repository; paper-to-module map in `gwModeller/eccentricity/references.txt` |

## What it is for

| Task | Where to go |
|---|---|
| PN phasing, energy, flux, modes | `pn/` (Blanchet 2023 4.5PN, Blanchet 2008 3PN, Henry 2022 3.5PN, Fujita-Iyer 5.5PN) |
| NR waveform from a catalog | `nr/{sxs,rit,maya,core,iccub,bam}_nr.py`, all returning `(t, h_dict, metadata)` |
| ppBHPT simulations and calibration | `bhpt/` |
| An eccentricity definition from a named paper | `eccentricity/<Author><Year>_<topic>.py` |
| Mass, spin, tidal, unit conversions | `utils/*_conversions.py` |
| Mode decomposition, alignment, peaks | `utils/{decomposition,waveform_ops,peak_finder}.py` |
| GW memory | `memory/{memory_pn,memory_mwm,memory_kludge}.py` |
| SVD, filtering, hybridization | `modelling/` |
| TEOBResumS / SEOBNRv5 / WaSABI waveforms | `waveform_models/{teob,seob,wasabi}.py` |

## Minimal use

```python
from gwModeller.nr.sxs_nr import load_sxs_simulation
t, h_dict, meta = load_sxs_simulation("SXS:BBH:0305", lev=5, modes=[(2, 2)])

from gwModeller.pn.nospin_l2m2_blanchet2023 import pn_hl2m2_of_t
from gwModeller.eccentricity.Moore2016_ecc_ano_evolution import pn_et_of_x
```

## Conventions and traps

- `q >= 1`, `(l, m)` tuple keys, geometric units, consistently across the package.
- **Eccentricity is not one quantity.** `e_t` (time eccentricity, gauge-dependent, MH
  gauge in KG2006), Keplerian `e` in EOB coordinates (Gamboa 2024), Darwin `e_b` (BHPT),
  and modulation-based estimates are different numbers for the same binary. The module
  naming keeps them apart; mixing them across module boundaries is the failure this
  layout exists to prevent. `Gamboa2024_qk_transformations` and
  `Laxman2026_bhp_pn_conversion` are the explicit bridges.
- PN functions take an `order` argument. The default is not always the highest available,
  and the highest available is not always the most accurate near merger.
- The NR loaders download. `sxs_nr` needs the `sxs` package, `maya_nr` queries need
  `mayawaves`, `core_nr` uses HTTP LFS, `bam_nr` pulls from Zenodo. Each has its own
  cache and its own failure mode when offline.
- `waveform_models/` are all optional imports: `EOBRun_module` for TEOB, `pyseobnr` for
  SEOB, `wolframclient` plus a Wolfram Engine for WaSABI.
- The eccentric evolution drivers floor eccentricity (at `1e-4` in the Gamboa driver);
  a "circular" result from an eccentric integrator may be the floor, not physics.

## Structure

`CODEMAP.md` in this directory is a full symbol index: every public class and function
with its signature, plus the import graph and the end-to-end data flow. It is long
because it is meant to be searched, not read start to finish.

## Falling back to exploration

Mapped against **gwModeller 0.2.0** (repository state of 2026-08-19).

```python
import gwModeller
print(getattr(gwModeller, "__version__", "?"), gwModeller.__file__)
```

The `CODEMAP.md` header carries its own regeneration command:
`grep -nE '^(class |def )' gwModeller/**/*.py`. Run it rather than guessing when the map
looks stale.

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something. This map lists what was found; it never proves what is absent.
