# gwAgent — Code Map

> **Provenance.** Mapped against unversioned, repository state of 2026-05-13.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
gwAgent/
├── modulation_learning/                 # LLM-driven analytic surrogate construction
│   ├── context/                        # reference material (Mathematica supplements)
│   │   ├── chandra_ecc_spin_paper_supplement.m
│   │   └── EOB_modes.dat.m
│   └── spin/
│       ├── context/                    # spin-specific reference material
│       ├── scripts/
│       │   ├── generate_data.py        # training data generation
│       │   ├── fit.py                  # fitting pipeline
│       │   ├── benchmark_inference.py  # inference benchmarking
│       │   └── make_compact_ridge_plots.py
│       ├── interpretability/
│       │   ├── analysis.py             # interpretability analysis
│       │   ├── compactify.py           # expression compactification
│       │   ├── pareto_ligo.py          # Pareto-optimal LIGO mismatch
│       │   └── resum_ecc.py            # eccentricity resummation
│       └── timing_optimization/
│           └── optimize.py             # timing optimization
├── dynamics_implementation/             # fast eccentric EOB dynamics
│   ├── src/
│   │   ├── dynamics.py                 # main dynamics integrator
│   │   ├── dynamics_6mode.py           # 6-mode dynamics
│   │   ├── ecc_corrections.py          # eccentricity corrections
│   │   ├── ecc_mode_corrections.py     # mode-specific eccentricity corrections
│   │   ├── evolution_equations.py      # ODE system
│   │   ├── fits.py                     # calibration fits
│   │   ├── flux.py                     # energy/angular momentum flux
│   │   ├── hamiltonian.py              # EOB Hamiltonian
│   │   ├── integrator.py              # ODE integration
│   │   └── waveform_modes.py          # waveform mode construction
│   ├── scripts/                        # data generation scripts
│   │   ├── gen_ecc_corrections.py
│   │   └── gen_mode_corrections.py
│   └── comparison_scripts/             # validation and comparison plots
```

## Module guide

### `modulation_learning/` — LLM-driven analytic surrogates
Workflow for using LLMs to discover interpretable analytic expressions that approximate eccentric BBH waveform modulations. Includes data generation, fitting, interpretability analysis, and Pareto-optimal complexity/accuracy tradeoffs. Achieves LIGO mismatch ~6.9e-4.

### `dynamics_implementation/` — fast eccentric EOB
Numba-based implementation of eccentric EOB dynamics. Includes Hamiltonian, flux, evolution equations, eccentricity corrections, and waveform mode construction. Comparison scripts validate against reference implementations.

## Dependencies

**Hard:** numpy, scipy, numba

**Research deps:** matplotlib, anthropic (for LLM interaction)

## Entry points

This is a project repository, not an installable package. Run scripts directly:

```python
from gwAgent.dynamics_implementation.src.dynamics import *
from gwAgent.modulation_learning.spin.scripts.fit import *
```
