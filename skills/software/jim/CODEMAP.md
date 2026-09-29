# jim: code map

**Provenance.** Mapped against jim at commit `3d01168`, dated 2025-07-24, read 2026-09-02;
paths are relative to the repository root. Where the installed code disagrees with this map,
the code wins; see the `Falling back to exploration` section of `SKILL.md`.

## Directory structure

```
src/jimgw/
├── __init__.py
├── core/
│   ├── jim.py                     # Jim: the flowMC interface
│   ├── base.py                    # LikelihoodBase
│   ├── prior.py                   # Prior classes
│   ├── transforms.py              # BijectiveTransform, NtoMTransform
│   ├── constants.py
│   ├── utils.py
│   ├── single_event/
│   │   ├── likelihood.py          # the likelihood family, including heterodyned
│   │   ├── detector.py            # detector objects and responses
│   │   ├── data.py                # strain data and PSDs
│   │   ├── waveform.py            # waveform interface
│   │   ├── wave.py
│   │   ├── prior.py               # event-specific priors
│   │   ├── transforms.py          # event-specific coordinate transforms
│   │   ├── gps_times.py
│   │   └── utils.py
│   └── population/
│       └── injection_util.py
└── run/
    ├── run_manager.py, run_definition.py
    ├── single_event_run_manager.py, single_event_run_definition.py
    ├── cli/execute_single_run.py
    └── library/
        ├── IMRPhenomPv2_standard_cbc.py   # a complete worked configuration
        └── class_definitions.py
pipeline/                                   # dagster pipelines for catalogs and injections
```

## Module guide

### `core/jim.py`: `Jim`
The master class for interfacing with `flowMC`. Imports
`RQSpline_MALA_PT_Bundle`, a rational-quadratic spline flow with MALA and parallel
tempering, which is the default sampling strategy. Key methods: `sample`,
`get_samples`, `evaluate_prior`, `evaluate_posterior`, `sample_initial_condition`,
`add_name`.

The sampler works on an unnamed array; `add_name` holds the mapping to physical parameter
names.

### `core/single_event/likelihood.py`: the likelihood family
| class | what it is |
|---|---|
| `SingleEventLikelihood` | base |
| `ZeroLikelihood` | prior-only runs, useful for testing |
| `BaseTransientLikelihoodFD` | the full frequency-domain likelihood |
| `TimeMarginalizedLikelihoodFD` | coalescence time integrated out |
| `PhaseMarginalizedLikelihoodFD` | phase integrated out, dominant mode only |
| `PhaseTimeMarginalizedLikelihoodFD` | both |
| `HeterodynedTransientLikelihoodFD` | relative binning around a reference point |

The heterodyned class builds a frequency grid around the reference, with explicit low and
high masks, and logs `Initializing heterodyned likelihood..` when it does. The grid
construction decides whether the approximation is valid.

### `core/prior.py` and `core/transforms.py`
`Prior` classes, and `BijectiveTransform` and `NtoMTransform`. The bijective transforms
allow sampling in a well-conditioned space while evaluating in a physical one; the `NtoM`
transform handles spaces of different dimension, as a marginalized likelihood needs.

### `core/single_event/detector.py` and `data.py`
Detector responses, strain data and PSDs. Compare conventions against
[`../gwpy/SKILL.md`](../gwpy/SKILL.md) before feeding data in from elsewhere.

### `run/`
A declarative layer: a run is a definition object plus a manager, with
`cli/execute_single_run.py` as the entry point and `library/` holding standard
configurations. `IMRPhenomPv2_standard_cbc.py` is the reference example.

### `pipeline/`
Dagster pipelines for `RealDataCatalog` and `InjectionRecovery`. Infrastructure for running
many events, not part of the inference itself.

## Dependencies

`jax`, `flowmc>=0.4.4`, `jaxtyping`, `numpy`, `scipy`, `astropy`. GPU support is the
`jax[cuda]` optional extra. `flowMC` is the sampler and is a separate package, so a
sampling question is often a `flowMC` question rather than a `jim` one.
