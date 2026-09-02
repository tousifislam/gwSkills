# glworia — Code Map

> **Provenance.** Mapped against glworia at commit dbedd36, dated 2024-03-22, read 2026-09-02. Every path below is relative to the
> repository root. No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
glworia/
├── __init__.py
├── amp/
│   ├── amplification_factor.py  # the diffraction integral F(f)
│   ├── lens_model.py            # lens potentials
│   ├── frequency_domain.py      # assembling F(f) onto a frequency grid
│   ├── load_interp.py           # the precomputed tables
│   └── plot.py
└── pe/
    ├── waveform.py              # the bilby-facing lensed waveform
    └── prior.py
scripts/
├── do_interpolation.py          # build the tables: defines the usable parameter space
└── PE_full.py                   # run the inference
```

## Module guide

### `amp/amplification_factor.py`
Evaluates `F(f)`, the wave-optics amplification factor, as the full diffraction integral.
**The integrand oscillates arbitrarily fast at high frequency**, which is why this is hard
and why the results are tabulated rather than computed inside a sampler.

### `scripts/do_interpolation.py` — read this to know the limits
Builds the interpolation tables. **The parameter range and resolution here bound what any
inference using them can recover**, and outside that range the result is an extrapolation.

### `amp/load_interp.py` and `amp/frequency_domain.py`
Loading the tables and assembling `F(f)` onto the frequency grid a likelihood wants.

### `pe/`
The bilby interface: a lensed waveform source model and the priors over lens parameters.

## Dependencies

`jax`, `numpy`, `scipy`, `bilby`, `astropy`, `h5py`. Enable `jax_enable_x64`.

## The regime boundary

Wave optics and geometric optics are **different regimes, not different accuracies**. Below
the lens mass where the wavelength approaches the Schwarzschild scale there are no separate
images, so [`../lensinggw/SKILL.md`](../lensinggw/SKILL.md)'s per-image quantities do not
exist. The high-frequency limit of `F(f)` reproduces the geometric result, and comparing the
two there is the cleanest check on both packages.
