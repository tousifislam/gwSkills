# jax-nrsur7dq4-nn — Code Map

> **Provenance.** Mapped against jax-nrsur7dq4-nn 0.1.0, commit `94b4686`, dated
> 2026-07-29, read 2026-09-02. Every path below is relative to the repository root. No
> path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
src/jax_nrsur7dq4_nn/
├── __init__.py                # public surface; the docstring is the best summary
├── model.py                   # NRSur7dq4NNModel, NRSur7dq4NNModelGeometric
├── nn_forward.py              # the neural network forward pass
├── loader.py                  # resolve and load the HDF5 weights
├── assembly.py                # combine modes into strain
├── harmonics.py               # spin-weighted spherical harmonics
├── spline.py                  # interpolation onto the output time grid
├── constants.py               # physical constants and unit conversions
├── fref.py                    # reference-frequency and reference-time spin solvers
├── forward_remap.py           # batched spins-at-t0 to spins-at-fref remap
└── pe/                        # requires the [pe] extra
    ├── bilby_source.py        # bilby waveform sources
    ├── bilby_likelihood.py    # likelihood
    ├── detector_response.py   # antenna response
    ├── spin_remap_gwsur.py    # ODE-exact spin remap via gwsurrogate
    ├── gpu_likelihood_server.py   # GPU-resident batched likelihood
    ├── gpu_likelihood_proxy.py    # client side of the server
    └── scripts/
        ├── bilby_run_nrsur7dq4nn.py
        ├── importance_sampling_bilby.py
        └── remap_posterior_t0_to_fref.py
tests/                         # golden waveforms and a gwsurrogate comparison
examples/
```

## Module guide

### `model.py` — the models
`NRSur7dq4NNModel` returns physical strain on a fixed physical time grid and is the
class most callers want. `NRSur7dq4NNModelGeometric` works in geometric units, time in
`M` and dimensionless strain, and is what to use when the output time array must be
controlled directly. `generate_waveform` is a one-shot helper returning
`(times_s, hp, hc)` with optional truncation at `f_low`. All are `jit` and `vmap`
compatible, which is the reason the package exists.

### `nn_forward.py` and `loader.py` — the network
`nn_forward.py` evaluates the trained networks; `loader.py` resolves the HDF5 weights
from `JAX_NRSUR7DQ4_NN_H5` or a home directory location. **The weights are not in the
repository**, so `loader.py` is the first place to look when a fresh install produces
no waveform.

### `fref.py` and `forward_remap.py` — the spin frame
The subtle part of the package. The surrogate takes spins **at the start of the
waveform**, while parameter estimation is conventionally parameterised by spins at a
reference frequency. `fref.py` provides `find_input_spins_at_fref`,
`find_input_spins_at_fref_Hz` and `find_input_spins_at_tref`, solving the inverse
problem by Newton iteration in pure JAX so it stays differentiable.
`forward_remap.py` does the batched forward direction using the network's own
trajectory.

`pe/spin_remap_gwsur.py` provides the same remap computed by integrating the spin
equations with `gwsurrogate` instead. **Two routes to one quantity, one fast and
differentiable and one exact**, and comparing them is the honest way to bound the
emulation error in the spin frame specifically, separately from the waveform error.

### `assembly.py`, `harmonics.py`, `spline.py`
`assembly.py` combines the modes into `hp` and `hc`, `harmonics.py` supplies the
spin-weighted spherical harmonics, and `spline.py` interpolates onto the requested
time grid. The mode-to-strain step is the construction described in
`skills/knowledge/02_binary_dynamics/spherical_harmonic_modes.md`.

### `pe/` — the parameter-estimation layer
`bilby_source.py` and `bilby_likelihood.py` are the bilby integration.
`gpu_likelihood_server.py` and `gpu_likelihood_proxy.py` implement a **GPU-resident
likelihood server**: several sampler processes send batched parameter sets to one
process holding the GPU, which is the practical answer to a sampler that cannot
saturate a GPU on its own. `importance_sampling_bilby.py` reweights samples, which is
the exactness-restoring step
`skills/knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md`
describes, applied here to a fast waveform rather than a fast posterior.

## Tests worth reading

The test suite is unusually informative for a code map:

| file | what it pins |
|---|---|
| `test_golden_waveform.py`, `golden_cases.py` | stored reference waveforms |
| `test_comparison.py` | agreement with `gwsurrogate`, the model being emulated |
| `test_fref.py`, `test_tref_phase.py` | the reference-frequency spin solvers |
| `test_identity_rotor.py` | the rotation conventions |
| `test_stacked_bank.py` | batched evaluation |
| `test_bilby_likelihood.py` | the parameter-estimation layer |

`test_comparison.py` is the one that answers the question an emulator has to answer.

## Dependencies

Core: `jax`, `equinox`, `h5py`, `lineax`, `jaxtyping`. The `[pe]` extra adds `bilby`,
`gwsurrogate` and `lalsuite`. `[gpu]` selects a GPU JAX build, `[dev]` implies `[pe]`
and adds the test and notebook tooling.
