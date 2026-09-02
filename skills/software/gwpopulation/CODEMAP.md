# gwpopulation — Code Map

> **Provenance.** Mapped against gwpopulation at commit `b3a34f9`, dated 2026-07-17, read
> 2026-09-02. Every path below is relative to the repository root. No path here is tied to
> any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
gwpopulation/
├── __init__.py        # exports conversions, hyperpe, models, utils, vt, set_backend
├── backend.py         # SUPPORTED_BACKENDS and set_backend
├── hyperpe.py         # HyperparameterLikelihood: the object everything feeds
├── vt.py              # selection function / sensitive volume
├── conversions.py     # between spin and mass parameterisations
├── utils.py
├── models/
│   ├── mass.py        # power law plus peak, broken power law, pairing functions
│   ├── spin.py        # effective and component spin models
│   ├── redshift.py    # rate evolution with redshift
│   └── interped.py    # non-parametric interpolated models
└── experimental/      # newer interfaces, including jax-oriented ones
```

## Module guide

### `backend.py` — read this before anything else
`SUPPORTED_BACKENDS = ["numpy", "cupy", "jax"]`, and `set_backend(name)` swaps two module
references used throughout:

```
numpy  ->  numpy        / scipy
cupy   ->  cupy         / cupyx.scipy
jax    ->  jax.numpy    / jax.scipy
```

**The swap is global and it is not retroactive.** Objects built before the call keep the
modules they captured.

### `hyperpe.py` — `HyperparameterLikelihood`
The central object. Beyond the usual `log_likelihood` and `noise_log_likelihood`:

| member | why it matters |
|---|---|
| `ln_likelihood_and_variance` | the likelihood **and** its Monte Carlo variance |
| `maximum_uncertainty` | the threshold above which a point is untrustworthy |
| `_compute_per_event_ln_bayes_factors` | the per-event sums |
| `_get_selection_factor` | the selection correction, applied here |
| `_selection_function_with_uncertainty` | its variance, separately |

**The variance machinery is the part that distinguishes a converged run from a plausible
one**, and it is the same effective-sample-size argument that
`skills/knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md`
makes for reweighted posteriors.

### `vt.py` — the selection function
Sensitive volume and the injection-based correction. Small module, and the difference
between inferring the astrophysical population and inferring the detected one.

### `models/mass.py`
Power law plus peak, broken power law, and the smoothing at the low-mass end. Both
`p(m2|m1)` conditioned models and pairing-function models. **The smoothing parameter is a
model choice that interacts with the low-mass cutoff**, and the two are correlated in the
posterior.

### `models/spin.py` and `conversions.py`
Effective inspiral spin and component-spin parameterisations, with `conversions.py` mapping
between them. A population result quoted in one parameterisation implies but does not equal
the other.

### `models/redshift.py`
Rate evolution. Pairs with
`skills/knowledge/08_black_hole_astrophysics/merger_rate_densities.md`.

### `models/interped.py`
Non-parametric interpolated models, for when a parametric shape is the thing under test
rather than an assumption.

### `experimental/`
Newer interfaces. Being under `experimental` is the authors' own statement about stability;
treat the API as subject to change and pin a version if a result depends on it.

## Dependencies

`numpy`, `scipy`, `bilby`, `astropy`, `pandas`, and optionally `cupy` or `jax` depending on
the backend. `bilby` supplies the sampler interface, so a `gwpopulation` run is usually a
`bilby` run with this likelihood.
