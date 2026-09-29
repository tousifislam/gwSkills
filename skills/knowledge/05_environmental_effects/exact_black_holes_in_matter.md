---
id: exact-black-holes-in-matter
title: A black hole inside a halo, and the redshift that hides it
layer: 05_environmental_effects
version: 0.1.0
maturity: provisional
primary_source: arXiv:2511.14841
source_equations: ["4.8.59", "4.8.60", "4.8.61", "4.8.62", "4.8.63", "4.8.64", "4.8.67", "4.8.68", "4.8.69", "4.8.70", "4.8.71"]
requires:
  - dynamical-friction-and-accretion
  - light-ring-and-the-eikonal-correspondence
  - spectral-instability-and-echoes
used_by: []
checks:
  - scripts/check_strong_field_environments.py
---

## Purpose

`CG` constructs an exact stationary solution of the Einstein equations for a black
hole inside an arbitrarily heavy matter distribution. At leading order the halo only
redshifts the light-ring frequency and damping rate by the same factor, so a
matter-dressed black hole is degenerate in the ringdown with a heavier vacuum one;
the ratio `Omega_LR / lambda = 1 + 3 M M_BH / a_0^2` breaks the degeneracy at second
order. The other environmental treatments place matter on a vacuum background by
hand.

## The construction

Take matter on circular orbits in all directions and average. The result is the
**Einstein cluster**: an anisotropic fluid with zero radial pressure,

```
T_mu_nu = diag( -rho, 0, P_t, P_t )
```

With the ansatz `ds^2 = -f dt^2 + dr^2/(1 - 2m(r)/r) + r^2 dOmega^2`, the field
equations close, `CG` Eqs. (4.8.60)-(4.8.62):

```
r f' / (2 f) = m(r) / (r - 2 m(r))
2 P_t = m(r) rho / (r - 2 m(r))
m'(r) = 4 pi r^2 rho
```

Given a density profile, the geometry is determined, with no approximation and no
back-reaction neglected. For a Hernquist-type halo of mass `M` and scale `a_0`
around a hole of mass `M_BH`, `CG` Eqs. (4.8.63)-(4.8.66) give `f` in closed form
through an arctangent.

Checked in `scripts/check_strong_field_environments.py`: `check_einstein_cluster_closes_the_system`.

## The general structure

`CG` Eq. (4.8.67):

```
f = ( 1 - 2 M_BH / r ) e^(2U)
```

with `U` the Newtonian potential of the matter, valid whenever the external matter
is not strongly gravitating. In the exact solution, the closed-form exponent
`Upsilon` satisfies `Upsilon(0) -> -2M/a_0` as `a_0 -> infinity`, which is exactly
`2U(0)` for a Hernquist potential `U = -M/(r + a_0)`.

At leading order the entire effect of the halo is a conformal redshift factor on the
vacuum lapse. Near the horizon the geometry is the black hole's; far away it is the
halo's; in between a redshift carries the halo's imprint.

Checked in `scripts/check_strong_field_environments.py`: `check_exponent_is_twice_the_newtonian_potential`.

## The light ring, and the degeneracy

Expanding for low halo compactness, `CG` Eqs. (4.8.68)-(4.8.70):

```
r_LR       = 3 M_BH [ 1 + M M_BH / a_0^2 + ... ]
M_BH Omega_LR = (1/(3 sqrt 3)) [ 1 - M/a_0 + M (M + 18 M_BH) / (6 a_0^2) ]
M_BH lambda   = (1/(3 sqrt 3)) [ 1 - M/a_0 + M^2 / (6 a_0^2) ]
```

To leading order both reduce to `CG` Eq. (4.8.71),

```
M_BH Omega_LR = (1 + U_LR)/(3 sqrt 3)        M_BH lambda = (1 + U_LR)/(3 sqrt 3)
```

Frequency and damping rate shift by the same factor. At leading order a halo
produces only a redshift, and a redshifted ringdown is what a heavier vacuum black
hole produces, so a matter-dressed black hole and a bare heavier one are degenerate
in the ringdown.

In the inspiral, `environmental_dephasing.md` finds the environment at a distinctive
PN order, separable in principle. Here it is degenerate with the mass, the parameter
a ringdown measures best.

Checked in `scripts/check_strong_field_environments.py`: `check_redshift_is_the_whole_leading_effect`.

## Where the degeneracy breaks, and how to use it

`light_ring_and_the_eikonal_correspondence.md` establishes that in vacuum
Schwarzschild `lambda = Omega_LR` exactly. Taking the ratio of the two expansions
above, by series expansion (derived here, not in `CG`):

```
Omega_LR / lambda  =  1 + 3 M M_BH / a_0^2  +  O(a_0^-3)
```

The `1/a_0` redshift cancels identically in the ratio, and the first surviving term
is second order.

The ratio is therefore a clean environmental observable. In vacuum it is exactly 1, for
any mass. Any measured departure from 1 is matter, and the departure is `3 M M_BH /
a_0^2`, independent of the redshift that hides everything else. Since
`Omega/lambda` is essentially the quality factor of the ringdown, the quality factor
breaks the degeneracy that the frequency cannot.

The light-ring radius has no first-order shift, the frequency shifts at first order,
and the ratio only at second order.

Checked in `scripts/check_strong_field_environments.py`: `check_quality_factor_breaks_the_degeneracy`, `check_light_ring_radius_has_no_first_order_shift`.

## Assumptions and domain of validity

1. **Stationarity.** `CG` states that nothing in the cosmos is stationary, and
   that the absence of better solutions reflects "our ignorance of how to find
   interesting slow-evolving solutions" rather than the physics.
2. **Spherical symmetry**, and an isotropic average over circular orbits. Real
   halos are triaxial and rotating, and real accretion disks are nothing like this.
3. **Zero radial pressure.** This closes the system; it is a property of the
   Einstein cluster, not of real matter.
4. **A factor `(1 - 2 M_BH/r)^2` inserted by hand** into the Hernquist mass profile,
   `CG` Eq. (4.8.63), to obtain a closed-form solution. The profile is engineered
   for solvability, not derived.
5. **`f -> 1` at infinity**, so the halo is finite and asymptotically flat.
6. **Low compactness `M/a_0`** for the expansions; the exact solution itself needs no
   such assumption.
7. **No rotation**, for either the hole or the halo.

## Failure modes

1. **Concluding a measured ringdown frequency gives the remnant mass.** In matter it
   gives a redshifted mass, and the two are degenerate at leading order.
2. **Claiming a deviation from the Kerr ringdown is new physics.** A halo produces
   one. Bound the environment first, as in `environmental_dephasing.md` and
   `spectral_instability_and_echoes.md`, here from an exact solution rather than a
   toy potential.
3. **Expecting the ratio `Omega/lambda` to deviate at first order.** The redshift
   cancels and the signal is `O(a_0^-2)`.
4. **Using the Einstein cluster as a model of an accretion disk.** It is an
   isotropic average of circular orbits with no radial pressure.
5. **Taking the Hernquist profile of Eq. (4.8.63) as observationally motivated.** The
   `(1 - 2 M_BH/r)^2` factor is inserted for solvability.
6. **Assuming stationarity is harmless.** It is the assumption that most obviously
   fails, and `CG` says so first.
7. **Reading `f = (1 - 2M_BH/r) e^(2U)` as exact for any matter.** It holds when the
   matter is not strongly gravitating.

## Boundary of this source

`CG` gives the construction, one closed-form family, and the light-ring expansion,
then explicitly declines to explore the geometry further, pointing to an active
literature for the ringdown and the inspiral in such spacetimes. It does not compute
the quasinormal modes of these solutions, treat rotation, or address stability. The
question of which density profiles admit black holes at all under stationarity is
raised and left open.

## Source

Cardoso, V., Biswas, S. and Sarkar, S. (2025). "The Physics of Black Holes and
Their Environments: Consequences for Gravitational Wave Science."
arXiv:2511.14841. Open access. Sec. 4.8.2, Eqs. (4.8.59)-(4.8.71).
Einstein, A. (1939), *Ann. Math.* **40**, 922. Hernquist, L. (1990),
*ApJ* **356**, 359.
