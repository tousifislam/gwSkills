# gravpop: code map

**Provenance.** Mapped against gravpop at commit `3b2cadf`, dated 2025-11-14, read 2026-09-02. Paths are relative to the repository root. Where the installed code disagrees with this map, the code wins. See `Falling back to exploration` in `SKILL.md`.

## Directory structure

```
gravpop/
├── __init__.py
├── models/                  # population models, split into analytic and sampled
├── sampler/
│   └── custompriors.py      # priors for the hyperparameters
├── post_processing/
│   └── posterior.py         # results handling
└── utils/
    ├── beta_parameter_conversion.py   # beta distribution parameterisations
    ├── reading_data.py                # per-event posterior samples in
    └── vmap.py                        # vectorisation helpers
```

## Module guide

### `models/`: where the split lives
Population models for mass, spin and redshift. Components that can be written as
truncated normals are evaluated analytically against each event's truncated Gaussian
mixture representation; the rest fall back to Monte Carlo. This directory defines what the
analytic sector currently covers.

### `utils/beta_parameter_conversion.py`
Beta distributions are the standard spin-magnitude model and are bounded on `[0, 1]`, which
is the boundary case the package targets. This module handles the parameterisation
choices, which differ between conventions and are a common source of confusion when
comparing spin population results.

### `utils/reading_data.py`
Ingests per-event posterior samples. The truncated Gaussian mixture fit to each event's
posterior happens upstream of the inference, and its quality is an input assumption.

### `utils/vmap.py`
Vectorisation helpers, indicating a JAX-style batched evaluation over events.

### `sampler/custompriors.py`
Hyperparameter priors. Read them before interpreting a boundary feature, since a prior
that piles up at the same boundary is the obvious confound.

### `post_processing/posterior.py`
Results handling and summaries.

## Dependencies

`numpy`, `scipy`, `jax`, `numpyro` or an equivalent sampler, `pandas`, `astropy`.

## Relationship to gwpopulation

[`../gwpopulation/SKILL.md`](../gwpopulation/SKILL.md) is the general-purpose tool and the
one to use for features away from boundaries. `gravpop` is the specialist: it exists
because the Monte Carlo population likelihood degrades near edges, and it trades
generality for exactness there. They answer the same question but are not
interchangeable, so a result should say which was used and why.
