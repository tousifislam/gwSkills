---
id: cluster-formation-and-fragmentation
title: The Jeans mass, and why metallicity decides the mass of the first stars
layer: 08_black_hole_astrophysics
version: 0.1.0
maturity: provisional
primary_source: arXiv:1807.11489
source_equations: ["4.11", "4.19", "4.20", "4.21", "4.26"]
requires: []
used_by:
  - seeds-and-the-high-redshift-growth-problem
  - star-cluster-dynamics
checks:
  - scripts/check_cluster_dynamics.py
---

## Purpose

During collapse the Jeans mass scales as `M_J ~ rho^((3 gamma - 4)/2)`, whose exponent changes
sign at `gamma = 4/3`. Metal-poor gas stays adiabatic and does not fragment, giving the
top-heavy first stars and `1e2 - 1e3 M_sun` remnants assumed in
`seeds_and_the_high_redshift_growth_problem.md`; metal-rich gas fragments into the clusters
of `star_cluster_dynamics.md`.

## Core equations

Setting twice the internal kinetic energy equal to the gravitational binding energy
of a uniform sphere and eliminating the radius gives `COSM` Eq. (4.11),

```
M_J = [ 375 k_B^3 T^3 / (4 pi G^3 mu^3 m_H^3 rho_0) ]^(1/2)
    = 2.9e4 M_sun  mu^-2  (T/100 K)^(3/2)  (n/10 cm^-3)^(-1/2)
```

The collapse condition is rederived symbolically and the constant evaluated. The scaling is

```
M_J  ~  ( T^3 / rho_0 )^(1/2)                               [COSM Eq. (4.21)]
```

`COSM` Eq. (4.19) gives the same criterion a second way, by comparing the free-fall
time with the sound-crossing time `R/c_s`: collapse proceeds when sound cannot cross
the cloud before it falls in. The radius where `t_ff = R/c_s` differs from the Jeans
length of Eq. (4.20) by exactly `pi/(2 sqrt(10)) = 0.497`, a pure number with no residual
dependence on `G`, `rho` or `c_s`, so the two are the same criterion in different
normalization; the timescale form generalizes.

## The Jeans-mass exponent during collapse

During collapse the gas follows `T ~ rho^(gamma-1)`, so from
Eq. (4.21),

```
M_J  ~  rho^((3 gamma - 4)/2)                               [COSM Eq. (4.26)]
```

The exponent changes sign at `gamma = 4/3`:

| | `gamma` | `M_J` vs `rho` | Outcome |
|---|---|---|---|
| Isothermal, `Z > Z_crit` | 1 (effective) | `rho^(-1/2)`, falls | subregions cross the threshold independently: fragmentation |
| Adiabatic, `Z < Z_crit` | 5/3 | `rho^(+1/2)`, rises | the threshold outruns the collapse: monolithic |

If `M_J` falls as the cloud contracts, every
density fluctuation becomes independently unstable and the cloud shatters into many
small pieces. If `M_J` rises, the collapsing cloud becomes progressively harder to
break up and stays a single object. Whether the gas can radiate thus decides between
clusters of small stars and one very large star.

Derived here from Eq. (4.21); checked in `scripts/check_cluster_dynamics.py`:
`check_jeans_mass_is_the_virial_condition`, `check_jeans_mass_normalisation`,
`check_jeans_scalings`, `check_sound_crossing_equals_free_fall_at_the_jeans_mass`,
`check_fragmentation_exponent_changes_sign_at_four_thirds`,
`check_fragmentation_is_a_runaway_with_a_sign`, `check_popiii_ceiling_is_a_cooling_transition`.

## Metallicity sets `gamma`

At molecular cloud temperatures, `T ~ 100 K`, collisions cannot excite hydrogen or
helium, which need `T > 1e3 K`. Metals have far smaller level spacings, so they
radiate at low temperature and hold the collapse isothermal. The threshold is

```
1e-4 <~ Z_crit / Z_sun <~ 1e-3,        Z_sun = 1.34e-2
```

Primordial gas has `Z ~ 1e-4 Z_sun`, at or below the threshold, hence popIII
stars of `~1e3 M_sun`, whose remnants are the seeds in
`seeds_and_the_high_redshift_growth_problem.md`. The Jeans mass does not grow without
bound: adiabatic heating reaches `T ~ 1e2 K` where `M_J ~ 1e3
M_sun`, and there molecular hydrogen switches cooling back on and the growth stops.

## The opacity limit sets the other end

Isothermal fragmentation also stops. Once a clump is dense
enough to be opaque to its own infrared photons, cooling fails, the collapse turns
adiabatic, and `M_J` starts to rise. That halts further fragmentation and fixes
a minimum fragment mass, the opacity limit, which is why present-day protostars
come out at `0.2 - 0.5 M_sun` rather than arbitrarily small. Both ends of the stellar
mass range are thus set by the same exponent, evaluated at the density where the gas
changes its ability to radiate.

## Assumptions and domain of validity

1. **Uniform spherical cloud, virial energy balance.** Real clouds are filamentary
   and turbulent; the Jeans mass is an order-of-magnitude criterion.
2. **No magnetic fields, no rotation, no turbulent support.** All three raise the
   effective threshold.
3. **A single `gamma` through the collapse.** The real equation of state is
   piecewise, and the relevant physics is at the joins.
4. **`Z_crit` is uncertain by an order of magnitude**, `1e-4` to `1e-3 Z_sun`, and
   it is the quantity the popIII seed mass is most sensitive to.
5. `COSM` itself notes the popIII picture is contested: fragmentation is now seen
   even at primordial metallicity, so `gamma = 5/3` throughout is idealized.

## Failure modes

1. **Using `M_J ~ (T^3/rho)^(1/2)` with `T` held fixed during collapse.** The
   temperature is what changes, and the sign of the exponent depends on it.
2. **Reading `gamma = 4/3` as a coincidence.** It is the same critical index at
   which a polytrope loses gravitational stability, where pressure support scales
   exactly as gravity.
3. **Quoting `3e3 M_sun` as the Jeans-mass normalization.** The correct value at
   `mu = 1`, `T = 100 K`, `n = 10 cm^-3` is `2.9e4 M_sun`, which is `COSM`'s
   own worked example. See `references/sources.md`.
4. **Forgetting `mu`.** The dependence is `mu^-2`, so ionized versus molecular gas
   moves the answer by an order of magnitude.
5. **Treating the popIII mass ceiling as a Jeans mass.** It is set by molecular
   hydrogen cooling switching on, not by the instability criterion.
6. **Assuming low metallicity means no fragmentation at all.** It means less; the
   modern literature finds some, which is why the popIII seed masses are disputed.

## Boundary of this source

`COSM` gives the criterion and the fragmentation argument, and stops. It does not
treat turbulent or magnetic support, the detailed cooling functions that fix
`Z_crit`, radiative feedback from the forming star, the Lyman-Werner background,
or the initial mass function that these arguments are ultimately meant to predict.
The stellar initial mass function is used elsewhere in `COSM`, Salpeter's form, but
never derived from anything here.

## Source

Celoria, M., Oliveri, R., Sesana, A. and Mapelli, M. (2018). "Lecture notes on
black hole binary astrophysics." arXiv:1807.11489. Sec. 4.1, Eqs. (4.6)-(4.26).
