# JaxNRSur — Code Map

> **Provenance.** Mapped against JaxNRSur at commit 6839d7c, dated 2025-08-14, read 2026-09-02. Every path below is relative to the
> repository root. No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
src/jaxnrsur/
├── __init__.py
├── NRSur7dq4.py         # the precessing surrogate, q <= 4
├── NRHybSur3dq8.py      # the aligned-spin hybridised surrogate, q <= 8
├── EIMPredictor.py      # empirical interpolation: the mechanism
├── PolyPredictor.py     # polynomial fits over parameter space
├── Spline.py, Kernels.py, special_function.py
├── Harmonics.py         # spin-weighted spherical harmonics
└── DataLoader.py        # the surrogate coefficient files
```

## Module guide

### `EIMPredictor.py` — read this first
Empirical interpolation. A small set of nodes reconstructs the whole waveform, which is what
makes a surrogate fast.
`skills/knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md`
covers the method, and reading the two together explains what a surrogate is.

### `NRSur7dq4.py` and `NRHybSur3dq8.py`
The two models. Their parameter boxes are **inherited unchanged** from the originals: mass
ratio `4` and spin `0.8` for the precessing one, mass ratio `8` in three dimensions for the
aligned one. `skills/knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md`
derives why: `2.85` training points per dimension in seven dimensions.

### `DataLoader.py`
The coefficient files are **not in the repository**. This module loads them, and a fresh
environment cannot produce a waveform until they are present.

### `Harmonics.py`, `Spline.py`, `Kernels.py`
The numerics: harmonics for assembling modes into strain, splines and kernels for the
interpolation.

## Port against emulator

| | |
|---|---|
| **`JaxNRSur`** | **a direct port: same empirical interpolation, same data, in JAX** |
| [`jax-nrsur7dq4-nn`](../jax-nrsur7dq4-nn/SKILL.md) | a neural network **trained to reproduce** the model |
| [`gwsurrogate`](../gwsurrogate/SKILL.md) | the original |

**The port inherits the original's accuracy exactly; the emulator adds an error of its
own.** Which you want depends on whether you need the model or a fast approximation of it.

## Dependencies

`jax`, `equinox`, `h5py`, `numpy`. Enable `jax_enable_x64`.
