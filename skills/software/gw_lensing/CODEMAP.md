# gw_lensing: code map

**Provenance.** Mapped against gw_lensing at commit c37fac2, dated 2026-07-13, read 2026-09-02. Paths are relative to the repository root. Where the installed code disagrees with this map, the code wins; see the `Falling back to exploration` section of `SKILL.md`.

## Directory structure

```
gw_lensing/
├── optical_depth/
│   ├── sis_optical_depth.py         # singular isothermal sphere
│   ├── sie_optical_depth.py         # singular isothermal ellipsoid
│   └── point_mass_optical_depth.py
├── lens_population/
│   └── number_halos.py              # the halo mass function and counting
└── utils/
    ├── lensutils.py, gwutils.py, jutils.py, utils.py, constants.py
examples/
├── fiducial_universe_gwtc3.py
└── fiducial_universe_gwtc4.py
setup.py
```

## Module guide

### `optical_depth/`: one module per lens model
Three models with materially different cross-sections. The spread between them is the
lens-model uncertainty on any lensed-event rate, and the ellipticity in `sie` changes image
multiplicity as well as the cross-section.

### `lens_population/number_halos.py`
Halo counting from a mass function and a cosmology. Changing either changes the optical
depth without changing anything about gravitational waves, so a lensing rate quoted as a
gravitational-wave result carries these astrophysical inputs.

### `examples/`
Two complete calculations against real catalogues, GWTC-3 and GWTC-4, with every
assumption visible; start here.

### `utils/jutils.py`
JAX helpers, so parts of the calculation are differentiable or vectorised.

## Magnification bias

A lensed source is magnified and therefore detectable from further away, so the lensed
population is drawn from a larger volume. The observed lensed fraction is not the intrinsic
lensing probability, and the ratio depends on the steepness of the
source population from
`skills/knowledge/08_black_hole_astrophysics/merger_rate_densities.md`.

A magnified source also has a biased luminosity distance, by `sqrt(mu)`, which propagates
into siren cosmology; `skills/ideas/cosmology/standard_sirens.md` covers the error budget
that lands in.

## Dependencies

`numpy`, `scipy`, `astropy`, `jax`, `matplotlib`.
