# FastEMRIWaveforms — Code Map

> **Provenance.** Mapped against the FastEMRIWaveforms repository, branch `master`,
> state of 2026-09-01. Built by reading the repository, not by running an installed
> copy. Every path below is relative to the repository root. No path here is tied to
> any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
FastEMRIWaveforms/
├── src/few/
│   ├── __init__.py              # exports the subpackages, resolves version and backend
│   ├── waveform/
│   │   ├── base.py              # shared waveform machinery
│   │   └── waveform.py          # GenerateEMRIWaveform and the five model classes
│   ├── trajectory/
│   │   ├── inspiral.py          # the inspiral driver
│   │   ├── integrate.py         # integrator interface
│   │   ├── dopr853.py           # Dormand-Prince 8(5,3) stepper
│   │   ├── base.py
│   │   └── ode/
│   │       ├── base.py          # ODEBase
│   │       ├── flux.py          # SchwarzEccFlux, KerrEccEqFlux, KerrEccEqFluxLegacy
│   │       └── pn5.py           # PN5
│   ├── amplitude/
│   │   ├── base.py
│   │   ├── ampinterp2d.py       # 2-D interpolation of tabulated amplitudes
│   │   └── romannet.py          # neural-network amplitude model
│   ├── summation/
│   │   ├── base.py
│   │   ├── directmodesum.py     # direct sum over modes
│   │   ├── interpolatedmodesum.py
│   │   ├── fdinterp.py          # frequency-domain interpolation
│   │   └── aakwave.py           # AAK waveform assembly
│   ├── utils/
│   │   ├── baseclasses.py       # shared base classes
│   │   ├── modeselector.py      # mode power thresholding
│   │   ├── geodesic.py          # geodesic quantities
│   │   ├── ylm.py               # spin-weighted spherical harmonics
│   │   ├── elliptic.py          # elliptic integrals
│   │   ├── constants.py         # physical constants
│   │   ├── fdutils.py           # frequency-domain helpers
│   │   ├── citations.py         # per-module references
│   │   ├── config.py, globals.py, exceptions.py
│   │   └── mappings/
│   │       ├── kerrecceq.py     # Kerr eccentric equatorial parameter maps
│   │       ├── schwarzecc.py    # Schwarzschild eccentric maps
│   │       ├── pn.py            # post-Newtonian maps
│   │       ├── jacobian.py      # Jacobians between parametrizations
│   │       └── common.py
│   ├── files/
│   │   ├── manager.py           # data file fetching and caching
│   │   └── registry.py          # known data files
│   ├── cutils/wrappers.py       # compiled-backend wrappers, CPU or CUDA
│   └── cmd/
│       ├── files.py             # CLI for data files
│       └── citations.py         # CLI for citations
├── dataset-preprocessing/       # scripts that built the shipped datasets
├── docs/
└── README.md
```

## Module guide

### `waveform/waveform.py` — the models
`GenerateEMRIWaveform` is a generic wrapper fixing one signature across models. The
five concrete classes are `FastKerrEccentricEquatorialFlux`,
`FastSchwarzschildEccentricFlux`, `FastSchwarzschildEccentricFluxBicubic`,
`SlowSchwarzschildEccentricFlux` and `Pn5AAKWaveform`. Each takes
`inspiral_kwargs`, `amplitude_kwargs` and `sum_kwargs`, which is how the four pipeline
stages are configured.

### `trajectory/` — stage one
`inspiral.py` drives the integration; `integrate.py` and `dopr853.py` supply the
stepper. The physics is in `ode/`: `ODEBase` is the interface, `flux.py` holds the
flux-driven right-hand sides (`SchwarzEccFlux`, `KerrEccEqFlux`,
`KerrEccEqFluxLegacy`) and `pn5.py` the 5PN kludge.

**Swapping the ODE class is how you change the physics** without touching the rest of
the pipeline.

### `amplitude/` — stage two
Two strategies for the same job: `ampinterp2d.py` interpolates tabulated amplitudes,
`romannet.py` evaluates a trained network. Both satisfy the `base.py` interface, so
either can be selected through `amplitude_kwargs`.

### `utils/modeselector.py` — stage three
Discards modes whose power falls below a tolerance. **This is an accuracy control, not
a performance detail.**

### `summation/` — stage four
`directmodesum.py` sums modes explicitly; `interpolatedmodesum.py` interpolates for
speed; `fdinterp.py` works in the frequency domain; `aakwave.py` assembles the AAK
waveform. Frequency-domain output matters for LISA analysis, where the response is
applied in frequency.

### `utils/mappings/` — parameter conversions
`kerrecceq.py`, `schwarzecc.py` and `pn.py` map between the parametrizations the
different models use, with `jacobian.py` supplying the Jacobians. **Any comparison
between two models must go through these**, since their natural coordinates differ.

### `files/` — data management
`registry.py` lists known data files, `manager.py` fetches and caches them. The flux
and amplitude models depend on this; a first run may download.

### `cutils/wrappers.py` — the compiled backend
Wraps the CPU or CUDA implementations. **This is why GPU support is a separate wheel**:
the backend is compiled, not selected at runtime.

### `utils/citations.py`, `cmd/citations.py` — per-module references
Different modules carry different papers. The CLI exists so a user can extract the
right set for the configuration actually used.

## Verified behaviour

**None.** This map was built by reading the repository, not by executing it, and the
package is not installed in this repository's environments. It also has compiled and
optionally CUDA components whose behaviour cannot be determined from source at all.
Every statement above is a reading of source.
