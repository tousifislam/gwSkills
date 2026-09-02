# CHIMERA — Code Map

> **Provenance.** Mapped against CHIMERA 2.0.0, commit `fd35f89`, dated 2026-06-09, read
> 2026-09-02. Every path below is relative to the repository root. No path here is tied
> to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
CHIMERA/
├── __init__.py                     # metadata and the citation bibtex
├── likelihood.py                   # hyperlikelihood, the central object
├── data.py                         # event data containers, theta_pe_det
├── selection_function.py           # injection-based selection correction
├── parallel.py                     # sharding and batching over events
├── catalog/
│   ├── catalog.py                  # galaxy catalogue handling
│   └── completeness.py             # completeness correction
├── population/
│   ├── pop_wrapper.py              # composes mass, rate and cosmology into one module
│   ├── cosmo/                      # core.py, distances.py, volumes.py
│   ├── mass/
│   │   ├── core.py
│   │   ├── conditioned/            # plp, pl2p, bpl, pls: m2 conditioned on m1
│   │   └── paired/                 # plp: joint pairing function
│   └── rate/                       # madau_dickinson.py, power_law.py
└── utils/
    ├── mags.py                     # magnitudes, luminosity weighting
    ├── math.py                     # KDE and interpolation helpers
    ├── angles.py                   # sky pixelation
    ├── emcee_utils.py              # sampler helpers
    ├── numpyro_utils.py            # numpyro helpers
    ├── io.py, config.py, plotting.py
```

## Module guide

### `likelihood.py` — `hyperlikelihood`
The object everything else feeds. Constructed with the per-event detector-frame
parameters, an `equinox` population module, and optionally a selection function.

| method | does |
|---|---|
| `compute_all(**hyper_lambdas)` | every intermediate quantity |
| `compute_log_hyperlike(**hyper_lambdas)` | the log hierarchical likelihood |

The constructor is where the analysis is really configured: `z_grids_res`, `pe_neff`,
`inj_neff`, `kind_kde`, `kernel`, `kde_bw`, `cut_grid`, `binning`, `num_bins`. It
branches on `self.pixelated`, which is set from `theta_gw_det.pixels_opt_nsides`, and
in the pixelated branch **the redshift grid comes from the galaxy catalogue and
`z_int_res` is overwritten** with the catalogue's resolution.

Available KDE kinds, asserted in the constructor: `single-1d-binned`,
`single-1d-fft`, `single-1d-standard`, `many-1d-binned`, `many-1d-fft`,
`many-1d-standard`, `3d`. The kernel must be `epan` or `gaussian`.

### `population/` — composable models
Every piece is an `equinox` module, so a population is assembled rather than
configured by strings. `pop_wrapper.py` composes them.

**Mass** splits into two philosophies, which is the part worth understanding before
using it. `conditioned/` models `p(m2 | m1)`: `plp` power law plus peak, `pl2p` power
law plus two peaks, `bpl` broken power law, `pls` a spline. `paired/` instead models a
joint distribution through a pairing function. **These are different statements about
how a binary forms**, and `skills/knowledge/08_black_hole_astrophysics/formation_channels.md`
is what they are trying to distinguish.

**Rate** is `madau_dickinson.py` or `power_law.py`, connecting to
`skills/knowledge/08_black_hole_astrophysics/merger_rate_densities.md`.

**Cosmo** is `core.py` with `distances.py` and `volumes.py`, which is where the
modified propagation used to test gravity would enter, paired with
`skills/knowledge/06_propagation_and_cosmology/cosmological_propagation_and_standard_sirens.md`.

### `catalog/` — galaxies
`catalog.py` loads and queries a galaxy catalogue; `completeness.py` corrects for what
the catalogue is missing, which at the distances involved is most of it. Catalogue
incompleteness is the systematic that distinguishes the dark-siren route from the
counterpart route, as `skills/ideas/cosmology/standard_sirens.md` sets out.

### `selection_function.py`
The injection-based correction for what the search would not have found. Small file,
large consequences.

### `utils/mags.py` and `utils/math.py`
`mags.py` is the largest utility module and handles magnitudes and luminosity
weighting, which is how a galaxy's probability of hosting a merger is set. `math.py`
carries the KDE and histogram machinery the likelihood's `kind_kde` selects among.

### `parallel.py`
Sharding and batching across events, which is where the version-2 speedup lives
alongside the JAX rewrite itself.

## Dependencies

`jax`, `equinox`, `numpyro`, `numpy`, `scipy`, `healpy` for pixelation, `astropy`,
`h5py`, and `emcee` for the non-numpyro sampling path. JAX for GPU is installed first
and separately.

## Naming

**The distribution is `chimera-gw` and the import is `CHIMERA`.** The PyPI project
`CHIMERA` is an unrelated image-generation package. See `SKILL.md`.
