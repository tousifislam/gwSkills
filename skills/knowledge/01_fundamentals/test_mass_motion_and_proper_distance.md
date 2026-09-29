---
id: test-mass-motion-and-proper-distance
title: Test-mass motion in TT gauge and the strain
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["3.1-3.6"]
requires: [transverse-traceless-gauge, gw-polarizations]
used_by: [geodesic-deviation-and-detector-response]
checks: scripts/check_detector_kinematics.py
---

## Purpose

Free test masses stay at fixed TT coordinates, but the proper distance between
them changes by `deltaL / L ~ (1/2) h^TT_xx` (Eq. 3.6).

## Core equations

The geodesic equation [`FH` Eq. (3.1)], written for coordinate acceleration, is
[`FH` Eq. (3.2)]. For a slowly moving test body, `v^i << 1`, the velocity-dependent
terms drop:

```
d^2 x^i / dt^2 + Gamma^i_tt = 0                               [FH Eq. (3.3)]
```

In TT gauge,

```
Gamma^i_tt = (1/2) ( 2 d_t h^TT_jt - d_j h^TT_tt ) = 0        [FH Eq. (3.4)]
```

because `h^TT_at = 0` by Eq. (2.18). Hence

```
d^2 x^i / dt^2 = 0
```

A test mass at rest in TT coordinates stays at rest.

## What that does and does not mean

The TT coordinates comove with the test masses; in essence the coordinates move
with the waves. [`FH` Sec. 3]

The physical quantity is proper distance. For two masses at `z = 0` separated by
coordinate distance `L_c` along `x`:

```
L = INT_0^Lc dx sqrt(g_xx) = INT_0^Lc dx sqrt(1 + h^TT_xx)
  ~ L_c ( 1 + (1/2) h^TT_xx(t, z=0) )                         [FH Eq. (3.5)]

deltaL / L ~ (1/2) h^TT_xx(t, z=0)                            [FH Eq. (3.6)]
```

to first order in `h`. The factor of `1/2` comes from expanding the square root:
`h` is called the strain while the fractional length change is `h/2`.

Checked in `scripts/check_detector_kinematics.py`: `check_gamma_i_tt_vanishes`,
`check_a_non_tt_gauge_does_move_the_masses`, `check_proper_distance_expansion`,
`check_strain_is_half_the_metric_perturbation`.

The calculation uses the fact that the coordinate positions are fixed, so the
limits of integration are constant. In a gauge where the masses move relative to
the coordinates, the limits vary too, and the same physical answer arrives by a
different route. [`FH` Sec. 3] See
[[geodesic-deviation-and-detector-response]] for that second derivation.

## Interferometer phase

The extra phase accumulated by a photon travelling down and back an arm is

```
delta_phase = 4 pi deltaL / lambda_photon
```

with `lambda_photon` the light wavelength, not the gravitational wavelength.
[`FH` Sec. 3]

This holds only if `L << lambda_GW`, so that the metric perturbation does not
change appreciably during a light travel time. `FH` flags in a footnote that this
is violated in the high-frequency regime for space-based detectors, where a more
careful analysis is needed.

## Assumptions and domain of validity

- TT gauge, hence everything in [[transverse-traceless-gauge]].
- Non-relativistic test masses, `v^i << 1`, used to drop the velocity terms of
  Eq. (3.2). A relativistic body does not follow Eq. (3.3).
- Freely falling, that is on geodesics. A suspended mirror is free only above
  its pendulum resonance.
- First order in `h` throughout, both in Eq. (3.5) and in the phase.
- `L << lambda_GW` for the phase expression.

## Failure modes

1. **Concluding that gravitational waves have no effect** because coordinate
   positions are constant. Proper distance changes; `FH` uses this misreading to
   illustrate why observables must be coordinate invariant.
2. **Dropping the factor of `1/2` in `deltaL/L = h/2`.**
3. **Computing Eq. (3.5) in a non-TT gauge with fixed integration limits.** The
   limits are constant only because TT coordinates comove with the masses.
4. **Using `delta_phase = 4 pi deltaL / lambda` for a detector with
   `L >~ lambda_GW`**, LISA in its high-frequency band.
5. **Applying Eq. (3.3) to a relativistic body**, where the terms dropped from
   Eq. (3.2) are not small.
6. **Confusing the photon wavelength with the gravitational wavelength** in the
   phase formula. They differ by roughly twelve orders of magnitude.

## Boundary of this source

`FH` treats a single arm and a single round trip. Detector response as a function
of frequency, the transfer function that rolls off when `L` approaches
`lambda_GW`, and time-delay interferometry for space-based detectors are all
outside this paper. Layer 06.

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 3, Eqs. (3.1)-(3.6) and
the footnote on the photon phase shift.
