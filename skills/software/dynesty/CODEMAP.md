# dynesty: module guide

**Provenance.** Read at commit `d8affbc`, 2026-08-08, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.**

## Layout

| Path | Role |
|---|---|
| `py/dynesty/` | The package. Note the `py/` prefix |
| `demos/` | **The documentation in practice** |
| `docs/` | Sphinx sources |
| `paper/` | The methods paper |
| `priors.py` | At the top level, outside the package |
| `AGENTS.md` | Guidance for automated contributors |

## `py/dynesty/`

| Module | Role |
|---|---|
| `sampler.py` | Static nested sampling |
| `dynamicsampler.py` | **Dynamic nested sampling** |
| `bounding.py` | **Iso-likelihood contour approximations** |
| `internal_samplers.py` | **How a new point is drawn inside the bound** |
| `dynesty.py` | The user-facing constructors |
| `results.py` | The results object, and weights |
| `plotting.py` | Trace, run, corner and bound plots |
| `pool.py` | Parallelisation |
| `utils.py` | Including `resample_equal` |

## `dynamicsampler.py`

| Object | Role |
|---|---|
| `DynamicSampler` | The sampler |
| `DynamicSamplerStatesEnum` | Its state machine |
| `weight_function(results, args=None, return_weights=False)` | **Where to add the next batch: evidence or posterior** |
| `stopping_function(results, ...)` | **When to stop** |
| `compute_weights(results)` | Importance weights |
| `_configure_batch_sampler(main_sampler, ...)` | Batch setup |

**`weight_function` and `stopping_function` are both replaceable.** They are the two places
a user decides what the run is for.

## Reading order

1. `dynamicsampler.py`, `weight_function` then `stopping_function`
2. `bounding.py`
3. `internal_samplers.py`
4. `results.py` and `utils.resample_equal`
5. `demos/`
