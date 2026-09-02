# dot-PE — Code Map

> **Provenance.** Mapped against dot-PE at commit `6f6739f`, dated 2026-07-19, read
> 2026-09-02. Every path below is relative to the repository root. No path here is tied to
> any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
dot_pe/
├── __init__.py
├── config.py                        # run configuration
├── sample_banks_flexible.py         # build the intrinsic waveform bank
├── likelihood_calculating.py        # LikelihoodCalculator, LinearFree, the matrices
├── base_sampler_free_sampling.py    # the sampler-free workflow
├── single_detector.py               # per-detector processing
├── coherent_processing.py           # combine detectors coherently
├── parallel_extrinsic.py            # extrinsic parameters in parallel
├── thin_coherent.py                 # pruning
├── marginalization.py               # integrate to posteriors and evidence
├── mp_inference.py                  # multiprocessing driver
├── mass_prior.py                    # mass prior
├── power_law_mass_prior.py          # a power-law variant
└── utils.py
```

## Module guide

### `likelihood_calculating.py` — the core idea
`LikelihoodCalculator` and `LinearFree`, plus `compute_hplus_hcross_safe`,
`create_lal_dict`, `get_shift` and `pick_top_values`.

The formulation: with the waveform bank fixed, the likelihood over the bank is an inner
product that becomes a matrix multiplication. `LinearFree` removes the time and phase
degeneracy analytically. `get_shift` handles the time shifts, and `pick_top_values` is the
pruning step whose threshold is a choice rather than a detail.

### `sample_banks_flexible.py`
Constructs the intrinsic bank. **This is where the method's coverage is decided**, so it is
the module to read when asking whether a posterior is bank-limited.

### `single_detector.py`, `coherent_processing.py`, `parallel_extrinsic.py`
The intrinsic-extrinsic split. Per-detector quantities are computed once, then combined
coherently, then the extrinsic parameters are swept in parallel. **The speed comes from
never recomputing a waveform for a new sky position**, which is the same structural
insight that makes relative binning and reduced-order quadrature fast; see
`skills/knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md`.

### `marginalization.py`
Integrates the weighted bank into posteriors and into the evidence. The evidence is a
direct output rather than a byproduct, which is the distinguishing capability.

### `thin_coherent.py`
Pruning the coherent set. Pairs with `pick_top_values`.

### `mp_inference.py` and `config.py`
The parallel driver and the configuration. Read `config.py` to see which choices are
exposed, since in a bank method the exposed choices are the method.

### `mass_prior.py` and `power_law_mass_prior.py`
Explicit prior modules. **In a bank method the prior enters twice**, through the bank's
construction and through the weights, so these files are not the whole prior.

## Dependencies

`cogwheel` for data, waveforms and utilities, and through it `lalsuite`. Plus `numpy`,
`scipy`, `numba` and the usual scientific stack. The repository ships an `environment.yml`
rather than expecting a pip install.

## Relationship to cogwheel

[`../cogwheel/SKILL.md`](../cogwheel/SKILL.md) is the substrate. Conventions for data
handling, waveform generation, parameter names and the relative-binning machinery are
cogwheel's, not this package's. **A convention question about `dot-PE` is usually a
cogwheel question.**
