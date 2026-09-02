# ringdown — Code Map

> **Provenance.** Mapped against ringdown at commit `b3e238e`, dated 2026-09-01, read
> 2026-09-02. Every path below is relative to the repository root. No path here is tied to
> any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
ringdown/
├── __init__.py          # sets OMP_NUM_THREADS=1 and warns if jax got there first
├── fit.py               # Fit and FitSequence: the whole workflow
├── target.py            # Target, SkyTarget, DetectorTarget: the start-time choice
├── qnms.py              # KerrMode, get_ftau: frequencies and damping times
├── indexing.py          # ModeIndex, HarmonicIndex, ModeIndexList, GenericIndex
├── model.py             # the numpyro probabilistic model
├── result.py            # posterior handling
├── data.py              # Series, TimeSeries, FrequencySeries, Data, PowerSpectrum
├── imr.py               # interface to a full inspiral-merger-ringdown analysis
├── labeling.py          # human-readable mode labels
├── config.py            # configuration files
├── _setup.py            # setup, get_sampling_kwargs, backend detection
└── utils/
    ├── swsh.py          # spin-weighted spheroidal harmonics
    ├── stats.py
    └── utils.py
```

## Module guide

### `__init__.py` — read this before anything else
Sets `OMP_NUM_THREADS=1` so the sampler's thread pools do not oversubscribe, and calls
`_warn_if_omp_default_is_moot` to detect the case where jax has **already initialised its
backends**, in which case the default arrives too late. It inspects
`jax._src.xla_bridge`, a private API, and degrades to "not initialized" if a future jax
moves it. **Merely importing jax is fine; performing an operation is not.**

### `fit.py` — `Fit` and `FitSequence`
The workflow, in the order the methods are called:

| method | does |
|---|---|
| `add_data(data, time, ifo, acf)` | attach detector data |
| `set_target(...)` | choose the start time, via `target.py` |
| `condition_data(...)` | downsample and filter; **part of the analysis** |
| `compute_acfs(...)` | autocovariance from the conditioned data |
| `update_model(**kws)` | model settings |
| `run(...)` | sample |

`compute_injected_snrs` and `conditioned_injections` support injection studies, which is
the right way to establish what the pipeline recovers when a mode is absent.

`FitSequence` and `set_target_collection` run the analysis across start times. **This is
the intended mode of use**, not a convenience: a single start time is a single point on a
curve whose shape is the result.

### `target.py` — the start time as a first-class object
`Target` is abstract; `SkyTarget` derives per-detector start times from a sky position and
the antenna patterns; `DetectorTarget` takes them explicitly. `T0_KEYS`,
`START_STOP_STEP` and `T0_INCOMPATIBLE_OPTS` define which combinations of options are
allowed, and incompatible ones raise.

The module warns when it sets the same start time for all detectors, which for a real
network is a statement that the light travel time is being ignored.

### `qnms.py` — the spectrum
`KerrMode` and `get_ftau`, returning frequency and damping time for a mode. Compare against
[`../qnm/SKILL.md`](../qnm/SKILL.md), which computes the same spectrum by Leaver's
continued fraction; agreement between the two is a good independent check, and the sign
convention on `Im(omega)` is the thing to verify first.

### `indexing.py` — five-tuple mode labels
`ModeIndex`, `GenericIndex`, `HarmonicIndex`, `ModeIndexList`. A mode is
`(p, s, l, m, n)` with `p` distinguishing prograde from retrograde. `get_mode_label` and
`get_mode_coordinate` map between the tuple and the sampler's coordinates.

### `model.py` and `result.py`
The numpyro model and the posterior wrapper. `_setup.py` holds `get_sampling_kwargs` and
the backend detection.

### `data.py`
`Series`, `TimeSeries`, `FrequencySeries`, `Data` and `PowerSpectrum`. These are the
package's own types; they interoperate with `gwpy` and `pycbc` types but are not the same
objects.

### `imr.py`
Connects a ringdown analysis to a full inspiral-merger-ringdown one, which is what an
inspiral-merger-ringdown consistency test needs. See
`skills/ideas/fundamental_physics/strong_field_consistency_tests.md` for what that test can
and cannot establish.

## Dependencies

`numpy`, `scipy`, `jax`, `numpyro`, `arviz`, `h5py`, `pandas`, and `lalsuite` for some
data handling. The jax dependency is why the import-order trap above exists.
