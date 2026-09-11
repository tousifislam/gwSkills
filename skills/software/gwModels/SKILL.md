---
name: gwModels
description: >
  Data-driven and phenomenological models for binary black hole waveforms, remnant
  properties and orbital dynamics: eccentric higher-mode waveform frameworks, published
  remnant mass/spin/kick fitting formulas (HBR, UIB2016, HLZ, IW2025), eccentricity
  estimators, and a uniform wrapper layer over LALSuite, gwsurrogate, BHPT surrogates
  and pyseobnr. Load this before computing a remnant kick from a fitting formula,
  measuring eccentricity from a waveform, generating an eccentric higher-mode waveform,
  or calling several external waveform models through one interface.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling, ringdown_and_remnants]
package: gwModels
mapped_against: "gwModels 0.2.0, repository state of 2026-08-03"
repository: https://github.com/tousifislam/gwModels
repository_access: public
pypi: https://pypi.org/project/gwModels/
documentation: https://tousifislam.com/gwModels/
related: [gw_remnant, gwGenealogy, gwModeller, gwsurrogate, pyseobnr]
---

# gwModels

A model library rather than a waveform generator: it collects published fitting formulas
for remnant properties, eccentricity measurement schemes, PN eccentric orbital dynamics,
and an eccentric higher-mode waveform framework, and puts a single interface in front of
external models (LAL, gwsurrogate, BHPT surrogates, SEOBNRv5) so they can be swapped
without rewriting calling code.

## Links

| | |
|---|---|
| Repository | https://github.com/tousifislam/gwModels |
| PyPI | https://pypi.org/project/gwModels/ |
| Install | `pip install gwModels` |
| Import | `import gwModels` |
| Documentation | https://tousifislam.com/gwModels/ |
| Key papers | [2403.15506](https://arxiv.org/abs/2403.15506), [2403.03487](https://arxiv.org/abs/2403.03487), [2408.02762](https://arxiv.org/abs/2408.02762), [2502.02739](https://arxiv.org/abs/2502.02739), [2511.11536](https://arxiv.org/abs/2511.11536) |

## What it is for

| Task | Where to go |
|---|---|
| Remnant mass and spin from a fit | `gwModels.remnants.HBR_mass_spin`, `UIB2016_mass_spin` |
| Recoil kick, non-precessing | `gwModels.remnants.IW2025_kick_nonprecessing`, `HLZ_kick` |
| Recoil kick, precessing | `gwModels.remnants.IW2025_kick_precessing`, `IW2025_kick_gpr` |
| Eccentricity from a waveform | `gwModels.ecc_measures.ecc_from_omega`, `ecc_from_modulations` |
| Eccentric orbital evolution | `gwModels.dynamics.gwEccEvolve` |
| Eccentric higher-mode waveform | `gwModels.frameworks.gwnrhme`, `waveforms.eccentric_hm` |
| One interface over external models | `gwModels.waveforms.externals.{lal,nrsur,seob,bhpt}_models` |
| Mismatch and alignment | `gwModels.utils.metrics`, `gwModels.utils.alignment` |

## Minimal use

```python
import gwModels
from gwModels.remnants.HBR_mass_spin import *
from gwModels.ecc_measures.ecc_from_omega import *
```

The remnant and eccentricity subpackages are written as free functions in flat modules,
so `from ... import *` is the idiom the tutorials use. Import the specific names once
you know them.

## Conventions and traps

- Mass ratio is `q >= 1` throughout, body 1 the more massive. Several external models
  this package wraps use the opposite convention internally; the wrapper layer is where
  that is reconciled, so do not hand a `q < 1` straight to a `gwModels` function.
- The remnant subpackage carries several independent fitting formulas that disagree with
  each other by more than their quoted errors in parts of parameter space. Which one you
  pick is a physics choice, not an implementation detail. State it.
- The kick models split precessing from non-precessing at the module level. Calling the
  non-precessing model on a precessing system returns a number rather than an error.
- Optional dependency groups gate large parts of the package: `lal`, `surrogates`,
  `seob`, and `kicks` (the last pulls scikit-learn, torch and nflows for the IW2025 GPR
  and normalizing-flow kick models). A missing extra shows up as an ImportError deep in
  a submodule, not at `import gwModels`.
- Model data is fetched by `gwmodels_setup_data.py`, not bundled in the wheel.

## Structure

`CODEMAP.md` in this directory maps the seven subpackages (`frameworks`, `waveforms`,
`dynamics`, `remnants`, `ecc_measures`, `utils`) and their dependency extras.

## Falling back to exploration

Mapped against **gwModels 0.2.0** (repository state of 2026-08-03).

```python
import gwModels
print(getattr(gwModels, "__version__", "?"), gwModels.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something. This map lists what was found; it never proves what is absent.
