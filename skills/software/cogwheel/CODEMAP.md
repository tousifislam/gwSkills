# cogwheel — Code Map

> **Provenance.** Mapped against cogwheel-pe 1.6.0, repository state of 2026-04-07.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
cogwheel/
├── pyproject.toml, setup.py
├── cogwheel/
│   ├── __init__.py                      # version, author metadata
│   ├── waveform.py                     # waveform generation interface (LAL backend)
│   ├── waveform_models/
│   │   └── xode.py                     # XODE waveform model
│   ├── likelihood/
│   │   ├── likelihood.py               # base likelihood class
│   │   ├── relative_binning.py        # relative binning for fast likelihood
│   │   ├── reference_waveform_finder.py # reference waveform selection
│   │   ├── marginalized_distance.py   # distance-marginalized likelihood
│   │   ├── marginalized_distance_phase.py # distance+phase marginalized
│   │   ├── marginalized_extrinsic.py  # extrinsic-marginalized (HM)
│   │   ├── marginalized_extrinsic_qas.py # extrinsic-marginalized (QAS)
│   │   └── marginalization/
│   │       ├── base.py                 # marginalization base
│   │       ├── coherent_score_hm.py   # coherent score for higher modes
│   │       ├── coherent_score_qas.py  # coherent score for QAS
│   │       ├── lookup_table.py        # lookup table marginalization
│   │       └── skydict.py             # sky location dictionary
│   ├── gw_prior/
│   │   ├── combined.py                 # combined prior
│   │   ├── extrinsic.py               # extrinsic parameter priors
│   │   ├── mass.py                    # mass priors
│   │   ├── spin.py                    # spin priors
│   │   ├── pn.py                      # PN-inspired priors
│   │   ├── tides.py                   # tidal parameter priors
│   │   ├── miscellaneous.py           # miscellaneous priors
│   │   └── twosquircle.py             # two-squircle prior
│   ├── prior.py                        # generic prior base class
│   ├── prior_ratio.py                  # prior ratio computation
│   ├── posterior.py                    # posterior class (MCMC + nested sampling)
│   ├── sampling.py                     # sampler interface
│   ├── data.py                         # detector data handling
│   ├── cosmology.py                   # cosmological calculations
│   ├── pn_coordinates.py              # PN coordinate transformations
│   ├── skyloc_angles.py               # sky localization angles
│   ├── gw_utils.py                    # GW utility functions
│   ├── utils.py                        # general utilities
│   ├── plotting.py                     # general plotting
│   ├── gw_plotting.py                 # GW-specific plotting
│   ├── postprocessing.py              # posterior postprocessing
│   ├── validation/                     # injection/recovery validation
│   │   ├── generate_injections.py
│   │   ├── inference.py
│   │   ├── analyze.py
│   │   └── injection_prior.py
│   └── tests/                          # pytest suite
├── scripts/                             # utility scripts
├── tutorials/                           # Jupyter notebooks
└── docs/                                # Sphinx documentation
```

## Module guide

### `likelihood/` — fast likelihood evaluation
Implements relative binning (heterodyned likelihood) for fast evaluation. Supports distance marginalization, phase marginalization, and full extrinsic marginalization with coherent scores for both quadrupolar (QAS) and higher-mode waveforms.

### `gw_prior/` — parameter priors
Modular prior system: mass, spin, extrinsic, tidal, and PN-inspired priors. Combined prior assembles components for full parameter estimation.

### `posterior.py` — posterior sampling
Posterior class combining likelihood and prior for MCMC and nested sampling. Interfaces with samplers via `sampling.py`.

### `waveform.py` — waveform interface
Wraps LALSuite waveform generation behind a clean interface. `waveform_models/xode.py` provides XODE model support.

### `validation/` — injection/recovery
Pipeline for generating injections, running inference, and analyzing results for validation.

## Dependencies

**Hard:** numpy, scipy, matplotlib, lalsuite, pycbc

**Optional:** emcee, dynesty, corner

## Entry points

```python
import cogwheel
from cogwheel.posterior import Posterior
from cogwheel.likelihood.relative_binning import RelativeBinningLikelihood
from cogwheel.gw_prior.combined import CombinedPrior
```
