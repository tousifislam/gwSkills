# BHPTNR_Remnant — Code Map

> **Provenance.** Mapped against BHPTNRremnant 0.0.4, repository state of 2026-02-25.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
BHPTNR_Remnant/
├── pyproject.toml
├── __init__.py
├── BHPTNRremnant/
│   ├── __init__.py                      # exports BHPTNRSurRemnant, BHPTAnalyticalFits, PointParticle
│   ├── remnant.py                      # BHPTNRSurRemnant — GPR-based remnant predictions
│   ├── analytical_fits.py              # BHPTAnalyticalFits — closed-form remnant formulas
│   ├── point_particle.py              # PointParticle — test-particle limit predictions
│   ├── data/                           # GPR model data files (.pkl)
│   └── tests/
│       └── test_remnant.py            # unit tests
└── tutorials/                          # Jupyter notebook tutorial
```

## Module guide

### `remnant.py`
`BHPTNRSurRemnant` computes remnant mass, spin, peak luminosity, and kick velocity from NR-calibrated BHPT waveforms. Uses GPR fits trained on BHPT-NR surrogate data. Supports both 1D (non-spinning) and 2D (spinning) models.

### `analytical_fits.py`
`BHPTAnalyticalFits` provides closed-form fitting formulas for remnant properties as functions of mass ratio and spin. Faster than GPR but lower accuracy.

### `point_particle.py`
`PointParticle` computes remnant properties in the test-particle (extreme mass ratio) limit, serving as a baseline/validation tool.

## Dependencies

**Hard:** numpy, matplotlib, scipy, scikit-learn

## Entry points

```python
from BHPTNRremnant import BHPTNRSurRemnant, BHPTAnalyticalFits, PointParticle

sur = BHPTNRSurRemnant()
mf, chif, Lpeak, vkick = sur.predict(q=50)
```
