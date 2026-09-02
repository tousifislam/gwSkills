---
id: massive-black-hole-mass-measurements
title: The mass ladder, and the factor of three underneath every quoted MBH mass
layer: 08_black_hole_astrophysics
version: 0.1.0
maturity: provisional
primary_source: arXiv:1807.11489
source_equations: ["5.27", "5.28", "5.29"]
requires:
  - bondi-accretion-and-nuclear-length-scales
used_by: []
checks:
  - scripts/check_bh_astrophysics.py
---

## Purpose

Every massive black hole mass in every population model, every seeding constraint in
`seeds_and_the_high_redshift_growth_problem.md`, and every LISA rate forecast rests
on a mass measurement. Almost none of those measurements are direct. This file
records what the ladder is built from and what the accumulated error actually is,
because **the answer, a factor of three, is large enough to matter and is routinely
omitted when masses are quoted.**

## Why a ladder is needed at all

From `bondi_accretion_and_nuclear_length_scales.md`, the influence radius is
`1e-6` to `1e-3` of the host galaxy. Resolving it requires `~1 pc`, which at HST's
1 mas resolution reaches only `~100 Mpc`. **Direct dynamical masses are therefore
available for about 100 objects.** Everything else is calibrated against those.

## The four rungs

**1. Resolved stellar orbits.** Applicable to exactly one object, Sgr A*. The star
S2 has `P ~ 15 yr` and `e = 0.88` with periastron at `~2000 r_s`. Imaging gives two
position and two velocity components, spectroscopy gives the radial velocity, and
the sixth degree of freedom is fixed by requiring Sgr A* to sit at the focus. The
result is `M ~ 4e6 M_sun`. **[verified]**: the quoted period, eccentricity,
periastron and mass are mutually consistent through Kepler's third law, which is a
real constraint on the set and not a restatement of it.

**2. Megamasers.** Water masers at 22 GHz, from a rotational transition, amplified
exponentially along the line of sight, `COSM` Eq. (5.27),

```
I_nu = I_nu0 exp( - Int_0^L k_nu dL ),      k_nu < 0
```

the negative absorption coefficient being stimulated emission from a population
inversion. Doppler shifts across an edge-on molecular disk give the rotation curve
and hence the enclosed mass. **Geometrically the cleanest method there is**, and
limited only by how rarely the required edge-on maser disk occurs.

**3. Spatially resolved ensemble motions.** For a virialized stellar distribution
the dispersion inside radius `r` reflects the enclosed mass, `COSM` Eq. (5.28):

```
sigma(r) = sqrt( 2 G M(<r) / r )
```

The **diagnostic is the limiting behaviour, not the value**. For a stellar cusp
`rho ~ r^-gamma` with `gamma < 2`, `M(<r) -> 0` faster than `r`, so `sigma -> 0`:
no central mass. With a point mass, `M(<r) -> M_BH` and `sigma ~ r^(-1/2)`, rising
inward. **[verified]** for both branches. **A rising central dispersion profile is
the signature**; the mass then follows from its normalization. This is the source of
the `~70` measurements within 100 Mpc.

**4. Reverberation mapping and single-epoch estimates.** Time the response of broad
line emission to continuum variability to get `R_BLR = c dt`, combine with the line
width, and apply the virial relation

```
M = f v^2 R_BLR / G
```

where `f` is an unknown geometric factor absorbing the unknown orbital structure of
the broad line region. Because `R_BLR ~ L^0.5`, a **single** spectrum then suffices:
`L` gives `R_BLR`, the line width gives `v`, and masses follow for tens of thousands
of quasars.

## The ladder, and where the error comes from

The rungs are not independent. Each is calibrated on the one before:

```
~100 dynamical masses  ->  M-sigma, M-M*  ->  the factor f  ->  R_BLR-L  ->  millions of AGN
     (0.3 dex)              (0.3 dex)         (0.5 dex)        (0.4 dex)
```

**[verified]**: 0.3 dex is a factor of 2.0, 0.5 dex a factor of 3.2, 0.4 dex a factor
of 2.5, which are `COSM`'s own parenthetical "factor of two" and "factor of three".

**Note what `f` is.** It is not measured; it is *chosen* so that reverberation masses
reproduce the `M-sigma` relation. **Reverberation masses therefore cannot be used as
independent evidence for `M-sigma`**, because the relation was assumed in setting
their normalization. This is the one place where the ladder's structure changes what
a result can be used to argue.

`COSM`'s verdict: indirect masses of individual objects are good to **a factor of
three at most**. Two further cautions it raises: the calibrations are derived at
`z ~ 0` and applied at all redshifts, and the scatter quoted is intrinsic, on top of
measurement error.

## What this means for gravitational waves

LISA measures massive black hole masses from the waveform, with no calibration
ladder and no assumption about the state of the gas. **A LISA mass is a direct
measurement of a quantity for which electromagnetic astronomy has, for all but about
a hundred objects, only a factor-of-three estimate.** That is why the mass function
at high redshift is the discriminant between seeding models in
`seeds_and_the_high_redshift_growth_problem.md`, and it is the strongest statement
in these notes about what a gravitational-wave detection adds.

## Assumptions and domain of validity

1. **Virial equilibrium** for rungs 3 and 4. Outflows and radiation pressure in the
   broad line region violate it, and this is the leading systematic in `f`.
2. **Spherical symmetry and isotropic orbits** in Eq. (5.28). Anisotropy is
   degenerate with the central mass and is the leading systematic in rung 3.
3. **An edge-on, Keplerian, thin maser disk** for rung 2.
4. **`R_BLR ~ L^0.5`** is empirical, fitted locally, with 0.4 dex intrinsic scatter.
5. **A single geometric `f` for all objects.** It almost certainly depends on
   inclination and on line species.
6. Rung 1 assumes S2's orbit is Keplerian; relativistic corrections are now measured
   but do not change the mass at this precision.

## Failure modes

1. **Quoting a single-epoch mass without the factor of three.** It is the dominant
   uncertainty and it is systematic, so it does not average down over a sample.
2. **Using reverberation masses to test `M-sigma`.** Circular: `f` was set by it.
3. **Treating `0.3 dex` as small.** It is a factor of two, per rung, and the rungs
   compound.
4. **Applying local calibrations at high redshift** without evidence they hold, in
   exactly the regime where the seeding constraints are tightest.
5. **Inferring a central mass from a high dispersion value.** The signature is the
   `r^(-1/2)` *rise* inward; a high but flat `sigma` is a massive bulge.
6. **Assuming a non-detection means no black hole.** It means `r_i` was unresolved,
   which for anything beyond `~100 Mpc` is the default.
7. **Counting the rungs as independent measurements** when combining them. They
   share a calibration and their errors are correlated.

## Boundary of this source

`COSM` sketches the ladder and gives the scatter, without the modelling that
underlies any rung: no Schwarzschild or Jeans orbit modelling, no velocity
dispersion tensor, no broad-line-region physics that would predict `f` rather than
fit it, no treatment of selection effects in the calibrating samples, and no
discussion of intermediate-mass black holes, where the whole ladder fails because
`r_i` is never resolved. The `M-sigma` relation is quoted, never derived; the
energetic argument for why one should exist is in `massive_black_hole_growth.md`.

## Source

Celoria, M., Oliveri, R., Sesana, A. and Mapelli, M. (2018). "Lecture notes on
black hole binary astrophysics." arXiv:1807.11489. Sec. 5.3, Eqs. (5.27)-(5.29).
