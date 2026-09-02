# gravpop — Code Map

> **Provenance.** Mapped against gravpop at commit `3b2cadf`, dated 2025-11-14, read
> 2026-09-02. Every path below is relative to the repository root. No path here is tied to
> any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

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

### `models/` — where the split lives
Population models for mass, spin and redshift. **The distinction that matters is which
components can be written as truncated normals**, since those are evaluated analytically
against each event's truncated Gaussian mixture representation, and the rest fall back to
Monte Carlo.

Reading this directory tells you what the analytic sector can currently cover, which bounds
what the method buys.

### `utils/beta_parameter_conversion.py`
Beta distributions are the standard spin-magnitude model and are bounded on `[0, 1]`, which
is exactly the boundary case the package targets. This module handles the parameterisation
choices, which differ between conventions and are a common source of confusion when
comparing spin population results.

### `utils/reading_data.py`
Ingests per-event posterior samples. **The truncated Gaussian mixture fit to each event's
posterior happens upstream of the inference**, and its quality is an input assumption.

### `utils/vmap.py`
Vectorisation helpers, indicating a JAX-style batched evaluation over events.

### `sampler/custompriors.py`
Hyperparameter priors. Worth reading before interpreting a boundary feature, since a prior
that piles up at the same boundary is the obvious confound.

### `post_processing/posterior.py`
Results handling and summaries.

## Dependencies

`numpy`, `scipy`, `jax`, `numpyro` or an equivalent sampler, `pandas`, `astropy`.

## Relationship to gwpopulation

[`../gwpopulation/SKILL.md`](../gwpopulation/SKILL.md) is the general-purpose tool and the
one to use for features away from boundaries. `gravpop` is the specialist: it exists
because the Monte Carlo population likelihood degrades near edges, and it trades
generality for exactness there. **They answer the same question and are not
interchangeable**, so a result should say which was used and why.
