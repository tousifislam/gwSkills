---
id: photon-orbits-and-the-black-hole-shadow
title: The light ring splits, and the shadow is not centred on the black hole
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: Ezquiaga and van de Meent (2026), NBI lecture notes
source_equations: ["2.8.1", "2.8.2", "2.8.3"]
requires:
  - kerr-geodesics-and-the-carter-constant
  - light-ring-and-the-eikonal-correspondence
used_by: []
checks:
  - scripts/check_kerr_geodesics.py
---

## Purpose

In Kerr the equatorial light ring splits into prograde and retrograde branches, and
the shadow shifts by up to `2.5M` while its width changes by only 13%. This continues
the boundary stated in `light_ring_and_the_eikonal_correspondence.md`: "in Kerr the
light ring splits into prograde and retrograde branches... the equality
`lambda = Omega_LR` does not survive." The shadow is the one black hole observable
that is neither a waveform nor a spectrum.

## Null geodesics have one parameter

Setting `mu = 0` in the radial equation of
`kerr_geodesics_and_the_carter_constant.md` and dividing by `E^2`, the equatorial
case becomes `EvdM` Eq. (2.8.2):

```
Ptilde(r) = ( r^2 + a^2 - a b )^2  -  Delta ( b - a )^2 ,        b = L / E
```

The timelike problem had two parameters, `E` and `L`; the null problem has one.
`E` scales out because null geodesics have no rest mass to compare it against, and
`Ptilde` depends on `E` and `L` only through `b`.

`b` is the **impact parameter**: the perpendicular distance from the centre of the
straight line a ray follows near infinity, extended inward. It differs from the
closest approach of the actual geodesic, as `EvdM` states explicitly.

Checked in `scripts/check_kerr_geodesics.py`: `check_null_problem_has_one_parameter`.

## The light ring splits

Circular photon orbits require `Ptilde = Ptilde' = 0`. Solving both to
`|Ptilde| < 1e-13`:

| `a/M` | prograde `r/M` | prograde `b/M` | retrograde `r/M` | retrograde `b/M` |
|---|---|---|---|---|
| 0 | 3 | `+3 sqrt(3) = 5.196` | 3 | `-5.196` |
| 0.3 | 2.630 | `+4.565` | 3.329 | `-5.774` |
| 0.7 | 2.013 | `+3.557` | 3.725 | `-6.490` |
| 0.9 | 1.558 | `+2.844` | 3.910 | `-6.832` |
| 0.998 | 1.074 | `+2.111` | 3.998 | `-6.997` |
| 1 | 1 | `+2` | 4 | `-7` |

At `a = 0` both branches collapse to `r = 3M`, `|b| = 3 sqrt(3) M`, recovering the
single Schwarzschild light ring and the capture impact parameter that
`skills/knowledge/05_environmental_effects/dynamical_friction_and_accretion.md` uses as its
Coulomb cutoff.

The split is strongly asymmetric. From `a = 0` to `a = M` the prograde impact
parameter falls from `5.196M` to `2M`, a change of `3.2M`, while the retrograde one
grows only from `5.196M` to `7M`, a change of `1.8M`. Rotation drags the prograde
orbit inward far more than it pushes the retrograde orbit outward.

Checked in `scripts/check_kerr_geodesics.py`: `check_photon_orbits_solve_both_conditions`, `check_schwarzschild_limit_recovers_the_single_light_ring`, `check_the_split_is_asymmetric`.

## The shadow, and its displacement

Tracing rays backward, `EvdM` Sec. 2.8 identifies two fates: a ray either scatters
and reaches the celestial sphere, or it emerges from the past horizon. Rays with
`b` between the two critical values came from the horizon and carry no light, so
that range of impact parameters appears dark: the shadow.

Its two observables are

```
width   = b_+ - b_-                offset = ( b_+ + b_- ) / 2
```

| `a/M` | width `/M` | offset `/M` |
|---|---|---|
| 0 | 10.392 | 0 |
| 0.7 | 10.047 | `-1.467` |
| 1 | 9 | `-2.5` |

Width changes by 13% across the whole spin range, while the centroid moves by
`2.5M`. The displacement measures spin and the size essentially measures mass, so
shadow imaging constrains mass far better than spin.

Checked in `scripts/check_kerr_geodesics.py`: `check_shadow_moves_more_than_it_shrinks`.

## What survives from Schwarzschild, and what does not

`light_ring_and_the_eikonal_correspondence.md` records that for Schwarzschild
`lambda = Omega_LR` exactly, which makes the quality factor `O(1)`. In Kerr there
are two light rings with different frequencies and different instability rates, so
no such identity holds, and the eikonal quasinormal spectrum requires the full set
of spherical photon orbit quantities rather than a single pair.

The interpretation survives: the shadow boundary, the capture cross section, and the
eikonal ringdown all trace the same photon orbits. A shadow image and a ringdown
measurement probe the same region of spacetime by different means, which is why
they are quoted together as tests of the Kerr hypothesis.

## Assumptions and domain of validity

1. **Equatorial photon orbits only.** The general case is a two-parameter family of
   spherical photon orbits at constant `r` but oscillating in `theta`, which
   `EvdM` sets up but does not solve. The true shadow boundary needs those.
2. **Observer at infinity, in the equatorial plane.** The shadow's shape depends on
   inclination, and is circular when viewed on the axis for any spin.
3. **Vacuum Kerr, geometric optics.** No plasma dispersion, no emission model.
4. **A shadow is a statement about ray fates**, not about brightness; the observed
   image also depends on where the emitting material is.
5. **Sub-extremal.** At `a = M` the prograde orbit's coordinate radius meets the
   horizon.

## Failure modes

1. **Reading the prograde `r -> M` at extremality as the orbit touching the
   horizon.** Boyer-Lindquist `r` degenerates there; the proper distance between
   them stays finite, and `b -> 2M` is finite. Use `b`, an observable, not `r`, a
   coordinate.
2. **Quoting one light-ring radius for Kerr.** There are two in the equatorial
   plane and a continuum off it.
3. **Confusing `b` with the closest approach.** They differ, increasingly so at high
   spin.
4. **Expecting the shadow to be centred.** It is displaced by up to `2.5M`.
5. **Inferring spin from the shadow size.** The width changes by 13% over the full
   spin range while the offset changes by `2.5M`; the offset carries the spin.
6. **Using the equatorial critical impact parameters as the shadow boundary for a
   general observer.** That needs spherical photon orbits.
7. **Carrying `lambda = Omega_LR` into Kerr.** It holds only in Schwarzschild.

## Boundary of this source

`EvdM` treats the equatorial case and classifies ray fates. It does not solve for the
spherical photon orbits, does not construct the shadow boundary curve on the observer
sky, does not treat inclination dependence, and does not discuss the photon ring
substructure or its interferometric signature. The connection between shadow
observables and black hole parameters is left qualitative.

## Source

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen. Sec. 2.8,
Eqs. (2.8.1)-(2.8.3). Version dated 3 March 2026.

Photon orbit radii and impact parameters are computed in
`scripts/check_kerr_geodesics.py`, not transcribed; `EvdM` gives no table.
