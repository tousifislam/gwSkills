---
name: cogwheel
description: >
  Bayesian parameter estimation for gravitational wave sources, built around relative
  binning for a fast likelihood plus marginalization over distance, phase and the full
  extrinsic parameter set through coherent scores, with a modular prior system and an
  injection-recovery validation pipeline. Load this before running PE, choosing a
  marginalization scheme, or building a prior for a GW posterior.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [parameter_estimation]
package: cogwheel
mapped_against: "cogwheel-pe 1.6.0, repository state of 2026-04-07"
repository: https://github.com/jroulet/cogwheel
repository_access: public
pypi: https://pypi.org/project/cogwheel-pe/
documentation: https://cogwheel.readthedocs.io/en/latest/index.html
related: [pycbc, lalsuite, pyseobnr]
---

# cogwheel

A PE code whose distinguishing feature is how much of the parameter space it integrates
out analytically or by lookup before sampling. Relative binning makes each likelihood
evaluation cheap; the coherent-score machinery marginalizes the extrinsic parameters, for
quadrupolar and higher-mode waveforms separately.

## Links

| | |
|---|---|
| Repository | https://github.com/jroulet/cogwheel |
| PyPI | https://pypi.org/project/cogwheel-pe/ |
| Install | `pip install cogwheel-pe` |
| Import | `import cogwheel` |
| Documentation | https://cogwheel.readthedocs.io/en/latest/index.html |
| Key papers | [2207.03508](https://arxiv.org/abs/2207.03508), [2210.16278](https://arxiv.org/abs/2210.16278), [2404.02435](https://arxiv.org/abs/2404.02435) |

Note the mismatch between PyPI name (`cogwheel-pe`) and import name (`cogwheel`).

## What it is for

| Task | Where to go |
|---|---|
| Run PE | `posterior.Posterior`, `sampling.py` |
| Fast likelihood | `likelihood.relative_binning.RelativeBinningLikelihood` |
| Marginalize distance / phase | `likelihood.marginalized_distance{,_phase}.py` |
| Marginalize extrinsic parameters | `likelihood.marginalized_extrinsic{,_qas}.py`, `likelihood/marginalization/` |
| Build a prior | `gw_prior/combined.py` over `mass`, `spin`, `extrinsic`, `tides`, `pn` |
| Waveform generation | `waveform.py` (LAL backend), `waveform_models/xode.py` |
| Detector data | `data.py` |
| Injection and recovery | `validation/` |

## Minimal use

```python
from cogwheel.posterior import Posterior
from cogwheel.likelihood.relative_binning import RelativeBinningLikelihood
from cogwheel.gw_prior.combined import CombinedPrior
```

## Conventions and traps

- **Relative binning needs a good reference waveform.** If the reference is far from the
  peak of the likelihood, the approximation degrades quietly: you get a posterior, and it
  is wrong. `likelihood/reference_waveform_finder.py` exists for this reason and is not
  optional in practice.
- The marginalization variants are not interchangeable. `_qas` is for quadrupolar
  aligned-spin waveforms; using it with a higher-mode waveform is a modelling error, not
  a performance choice.
- The prior system is modular and the combination is where errors hide. A prior that
  looks flat in one parametrization is not flat after transformation; check the Jacobian
  the combined prior applies.
- This package has been observed to be installed `--no-deps` to avoid pinning conflicts
  with `numpy`, `scipy`, `lalsuite` and `pycbc`. If it is installed that way in an
  environment, its dependency set is unverified and an ImportError deep in a submodule is
  the expected symptom.

## Structure

`CODEMAP.md` in this directory maps the likelihood family, the prior modules, the
marginalization internals, and the validation pipeline.

## Falling back to exploration

Mapped against **cogwheel-pe 1.6.0** (repository state of 2026-04-07).

```python
import cogwheel
print(getattr(cogwheel, "__version__", "?"), cogwheel.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something. This map lists what was found; it never proves what is absent.
