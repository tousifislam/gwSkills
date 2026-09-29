# flowMC: code map

**Provenance.** Mapped against flowMC at commit b6a06e5, dated 2025-10-28, read 2026-09-02. Paths are relative to the repository root. Where the installed code disagrees with this map, the code wins. See `Falling back to exploration` in `SKILL.md`.

## Directory structure

```
src/flowMC/
├── __init__.py
├── Sampler.py                     # the driver
├── resource/
│   ├── logPDF.py                  # the target
│   ├── optimizer.py
│   ├── states.py
│   └── ...                        # flows, kernels, buffers
└── resource_strategy_bundle/
    ├── base.py
    ├── RQSpline_MALA.py           # spline flow + MALA local steps
    └── RQSpline_MALA_PT.py        # the same, with parallel tempering
```

## Module guide

### `resource_strategy_bundle/`: the configuration unit
A bundle pairs a flow with a local sampler and a strategy for alternating them.
`RQSpline_MALA_PT_Bundle` is what [`../jim/SKILL.md`](../jim/SKILL.md) imports: a
rational-quadratic spline normalizing flow, Metropolis-adjusted Langevin local moves, and
parallel tempering.

The bundle file defines the sampler and is shorter than `Sampler.py`.

### `Sampler.py`
The driver that alternates local exploration, flow training, and global proposals from the
trained flow.

### `resource/`
The components: the target `logPDF`, optimisers, sampler states and buffers. The
`resource`/`strategy` split is a recent reorganisation and the repository carries a
stability warning.

## Failure modes

**Poorly trained flow.** Inefficient: global proposals get rejected, the sampler falls
back on local moves, and the run is slow rather than wrong.

**Collapsed flow.** Wrong: if the flow has only seen one mode, its global proposals only
ever suggest that mode. `skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md`
covers why missed multimodality is not detectable from a single chain, and the practical
defence is multiple seeds.

## Dependencies

`jax`, `equinox`, `optax`, `numpy`, `tqdm`. Enable `jax_enable_x64`. The likelihood must be
differentiable for the local sampler to work at all, which is why the surrounding stack,
[`../ripple/SKILL.md`](../ripple/SKILL.md) and
[`../JaxNRSur/SKILL.md`](../JaxNRSur/SKILL.md), is written in JAX.
