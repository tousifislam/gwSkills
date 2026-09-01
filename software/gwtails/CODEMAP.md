# gwtails — Code Map

> **Provenance.** Mapped against gwtails 0.1.0, repository state of 2026-02-25.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
gwtails/
├── pyproject.toml
├── __init__.py
├── gwtails/
│   ├── __init__.py                      # exports PostMergerAmplitudeFit, TailFitMCMC, auxiliary functions
│   ├── tails.py                        # PostMergerAmplitudeFit — power-law tail fitting
│   ├── auxiliary.py                    # helper functions (tail exponent, frequency, chi-square)
│   └── bayesian_tails.py              # TailFitMCMC — Bayesian tail fitting with emcee
├── example/                             # example notebooks
└── docs/                                # Sphinx documentation
```

## Module guide

### `tails.py`
`PostMergerAmplitudeFit` fits post-merger gravitational waveform amplitudes to power-law tails A(t) ~ t^n. Identifies the tail start time, fits the exponent, and provides diagnostic plots.

### `bayesian_tails.py`
`TailFitMCMC` performs Bayesian parameter estimation of tail parameters using emcee MCMC sampling with corner plot output.

### `auxiliary.py`
Helper functions: `compute_tail_exponent()`, `compute_frequency()`, `find_tail_start()`, `calculate_chi_square()`, `reduced_chi2()`.

## Dependencies

**Hard:** numpy, scipy, matplotlib, gwtools, emcee, corner

## Entry points

```python
from gwtails import PostMergerAmplitudeFit, TailFitMCMC

fit = PostMergerAmplitudeFit(time, amplitude)
fit.fit_tail()

mcmc = TailFitMCMC(time, amplitude)
mcmc.run()
```
