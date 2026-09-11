---
name: ringdown
description: >
  Bayesian ringdown analysis with explicit start-time targets, quasinormal mode indexing
  and numpyro sampling. Load this before fitting quasinormal modes to data, choosing a
  ringdown start time, or interpreting an overtone amplitude. Covers the import-order
  requirement that silently oversubscribes a machine if broken, the sky-versus-detector
  target distinction, and the start-time dependence that is the physics rather than a bug.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [ringdown_and_remnants, parameter_estimation, tests_of_gr]
package: ringdown
mapped_against: "ringdown at commit b3e238e, 2026-09-01, read 2026-09-02"
repository: https://github.com/maxisi/ringdown
repository_access: public
pypi: https://pypi.org/project/ringdown/
documentation: repository README and https://ringdown.readthedocs.io
related: [qnmfits, qnm, bilby, cogwheel, pycbc, gwpy]
knowledge:
  - knowledge/04_black_holes/quasinormal_mode_definition.md
  - knowledge/04_black_holes/kerr_qnm_spectrum.md
  - knowledge/04_black_holes/excitation_factors.md
  - knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md
---

# ringdown

Isi and Farr's `ringdown` performs **Bayesian inference on the post-merger signal**:
quasinormal mode amplitudes, frequencies and damping times, with the analysis start time
treated as an explicit, first-class choice rather than a preprocessing detail.

**This package is where three of this repository's results become operational.**
`skills/knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md`
derives that a two-mode fit is conditioned `21` times worse at `t_0 = 20 M` than at the
peak; `skills/pitfalls/ringdown/good_qnm_fit_not_qnm_detection.md` derives that a fit to
data with no overtone returns an amplitude of `0.3` times the noise; and
`skills/pitfalls/ringdown/overtone_start_time_dependence.md` derives why fitting later
looks safer and is not. **`ringdown` is the tool those cautions are about.**

## Links

| | |
|---|---|
| Repository | https://github.com/maxisi/ringdown |
| PyPI | https://pypi.org/project/ringdown/ |
| Documentation | https://ringdown.readthedocs.io |

## Entry point

```python
import ringdown                       # import this BEFORE any jax operation

fit = ringdown.Fit(modes=[(1, -2, 2, 2, 0), (1, -2, 2, 2, 1)])
fit.add_data(data, ifo="H1")
fit.set_target(t0, ra=..., dec=..., duration=...)
fit.condition_data(ds=..., flow=...)
fit.compute_acfs()
fit.update_model(...)
fit.run()
```

`FitSequence` runs the same analysis across a range of start times, which is the
recommended way to use the package rather than an optional extra.

## Conventions and traps

**Import `ringdown` before the first jax operation, or set `OMP_NUM_THREADS` yourself.**
The package sets `OMP_NUM_THREADS=1` at import to stop the sampler's thread pools
oversubscribing the machine. **If jax has already initialised its backends, that default
cannot take effect**, and the package emits a warning rather than failing. The symptom is a
machine running many more threads than cores and a sampler that is slower with more
chains. `ringdown` checks the private `jax._src.xla_bridge` state to detect this, and notes
that a future jax may move it.

**A start time is not a number, it is a target.** `set_target` takes either a sky position,
giving a `SkyTarget` that derives per-detector start times from the antenna patterns, or
explicit per-detector times, giving a `DetectorTarget`. **Mixing them, or giving one time
for a network, is a physical statement about where the source is**; the code warns when it
sets the same start time for all detectors, and that warning is the one to read.

**Start-time dependence is expected, and it is not only contamination.** The usual reading
is that early data are contaminated by nonlinear merger physics. That is true and
incomplete: the overtone damps in `4.07 M` against the fundamental's `12.32 M`, so a later
start also makes the fit **worse conditioned**, by `21` times at `t_0 = 20 M`. **Amplitudes
that drift with start time may be reporting the conditioning rather than the physics.**

**Modes are indexed by a five-tuple**, `(p, s, l, m, n)`, with `p` the prograde or
retrograde label. `ModeIndex`, `HarmonicIndex` and `ModeIndexList` in `indexing.py`
formalise it. **Retrograde modes are a real option and a real trap**: an unconstrained fit
can place amplitude in a retrograde mode that is not physically excited.

**`condition_data` is part of the analysis, not preprocessing.** Downsampling and the
low-frequency cutoff change what the fit sees, and the autocovariance from `compute_acfs`
is estimated from the conditioned data. Two runs with different conditioning are two
different analyses.

**The `t0` option set is mutually exclusive in places.** `target.py` defines
`T0_INCOMPATIBLE_OPTS`, so `start`, `stop` and `step` cannot be combined with `delta`.
The error is raised, which is the good case.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `fit.py` holds `Fit` and `FitSequence`,
`target.py` the start-time logic, `qnms.py` the mode frequencies, `indexing.py` the mode
labelling, `model.py` the numpyro model, `data.py` the time and frequency series types,
and `imr.py` the interface to a full inspiral-merger-ringdown analysis.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `b3e238e`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`ringdown/target.py` first, because the start time is the scientific choice the package
exists to make explicit, then `ringdown/fit.py` for the workflow.

A good probe: run a `FitSequence` over start times on an injection **without** an overtone
and confirm the recovered overtone amplitude tracks the noise level rather than the signal.
That is the check `skills/pitfalls/ringdown/good_qnm_fit_not_qnm_detection.md` derives, and
running it on the real pipeline is worth more than reading it.
