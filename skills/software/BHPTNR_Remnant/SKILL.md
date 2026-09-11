---
name: BHPTNR_Remnant
description: >
  Remnant black hole mass, spin, peak luminosity and kick velocity for comparable to
  extreme mass-ratio binaries, from GPR fits trained on NR-calibrated black hole
  perturbation theory surrogate waveforms, with closed-form and test-particle-limit
  alternatives. Load this when you need remnant properties at large mass ratio, where
  NR-only fitting formulas are extrapolating.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [ringdown_and_remnants, perturbation_theory]
package: BHPTNRremnant
mapped_against: "BHPTNRremnant 0.0.4, repository state of 2026-02-25"
repository: https://github.com/tousifislam/BHPTNR_Remnant
repository_access: public
pypi: https://pypi.org/project/BHPTNRremnant/
documentation: https://github.com/tousifislam/BHPTNR_Remnant/blob/main/tutorials/tutorial.ipynb
related: [BHPTNRSurrogate, gw_remnant, gwModels, BHPTutils]
---

# BHPTNR_Remnant

Remnant fits whose training data comes from the BHPT-NR surrogate family rather than
from NR alone, which is what lets them cover mass ratios where NR simulations do not
exist. Three predictors of decreasing cost and accuracy are provided side by side, which
makes the package useful for bracketing systematic error as well as for prediction.

## Links

| | |
|---|---|
| Repository | https://github.com/tousifislam/BHPTNR_Remnant |
| PyPI | https://pypi.org/project/BHPTNRremnant/ |
| Install | `pip install BHPTNRremnant` |
| Import | `from BHPTNRremnant import BHPTNRSurRemnant, BHPTAnalyticalFits, PointParticle` |
| Documentation | [tutorials/tutorial.ipynb](https://github.com/tousifislam/BHPTNR_Remnant/blob/main/tutorials/tutorial.ipynb) |
| Key paper | [2301.07215](https://arxiv.org/abs/2301.07215) |

Note the mismatch between repository name (`BHPTNR_Remnant`) and import name
(`BHPTNRremnant`).

## What it is for

| Task | Where to go |
|---|---|
| GPR remnant prediction | `remnant.BHPTNRSurRemnant` |
| Closed-form fitting formulas | `analytical_fits.BHPTAnalyticalFits` |
| Test-particle (EMRI) limit baseline | `point_particle.PointParticle` |

## Minimal use

```python
from BHPTNRremnant import BHPTNRSurRemnant

sur = BHPTNRSurRemnant()
mf, chif, Lpeak, vkick = sur.predict(q=50)
```

## Conventions and traps

- The three predictors are not interchangeable. `BHPTAnalyticalFits` is faster and less
  accurate than the GPR by construction; `PointParticle` is the `q -> infinity` limit and
  is a validation baseline, not a prediction for finite `q`.
- Disagreement between the three at a given `q` is a useful systematic-error estimate,
  and is more honest than the GPR's own variance.
- The GPR models ship as pickled scikit-learn objects in `BHPTNRremnant/data/`. Pickles
  are version-sensitive: a scikit-learn major upgrade can make them fail to load or,
  worse, load with changed behaviour. Check the loaded model before trusting output after
  an environment rebuild.
- 1D (non-spinning) and 2D (spinning) models have different validity ranges. Passing a
  spin to the 1D model is a silent error.

## Structure

`CODEMAP.md` in this directory maps the three predictor modules and the bundled data.

## Falling back to exploration

Mapped against **BHPTNRremnant 0.0.4** (repository state of 2026-02-25).

```python
import BHPTNRremnant
print(getattr(BHPTNRremnant, "__version__", "?"), BHPTNRremnant.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something. This map lists what was found; it never proves what is absent.
