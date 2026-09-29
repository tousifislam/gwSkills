---
id: geodesic-deviation-and-detector-response
title: Geodesic deviation and what a detector measures
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["3.7-3.13"]
requires: [test-mass-motion-and-proper-distance, poisson-vs-wave-equations]
used_by: [antenna-patterns-and-network-geometry]
checks: scripts/check_detector_kinematics.py
---

## Purpose

A small detector measures `R_itjt` only (Eq. 3.10); in TT gauge each arm moves by
`deltaL^i = (1/2) h^TT_ij L^j_0` and the differential readout recovers `h+`.

## Core equations

For two nearby geodesics separated by `L^a`, with `L^a u_a = 0`:

```
u^b grad_b ( u^c grad_c L^a ) = -R^a_bcd u^b L^c u^d          [FH Eq. (3.7)]
```

Evaluate in the local proper reference frame of the observer on the first
geodesic, defined by

```
z^i(tau) = 0,   g_ab(t, 0) = eta_ab,   Gamma^a_bc(t, 0) = 0   [FH Eq. (3.8)]
ds^2 = -dt^2 + dx^2 + O(x^2 / R^2)                            [FH Eq. (3.9)]
```

with `R` the radius of curvature, `R^-2 ~ ||R_abcd||`. There `u = d_t`,
`L^a = (0, L^i)`, and the covariant time derivative becomes `d/dt`:

```
d^2 L^i / dt^2 = -R_itjt(t, 0) L^j                            [FH Eq. (3.10)]
```

Using Eq. (2.21) for `R_itjt` in TT gauge:

```
d^2 L^i / dt^2 = (1/2) d^2 h^TT_ij / dt^2  L^j                [FH Eq. (3.11)]
deltaL^i(t) = (1/2) h^TT_ij(t) L^j_0                          [FH Eq. (3.12)]
```

For an interferometer with arms along `x` and `y` and a wave down the `z` axis:

```
deltaL_x / L = + (1/2) h+
deltaL_y / L = - (1/2) h+                                     [FH Eq. (3.13)]
```

The wave acts tidally, squeezing one arm while stretching the other, so the
differential readout of an interferometer is the natural observable. In this
configuration the detector is sensitive only to `h+`; the `x` polarization squeezes
and stretches along axes rotated by 45 degrees.

The factor of `1/2` is per arm, not per detector. Differencing the two arms,

```
( deltaL_x - deltaL_y ) / L = h+
```

so an interferometer recovers the whole of `h+` even though each arm moves by
`h+/2`. Quoting `h/2` as the detector response double-counts the factor.

Checked in `scripts/check_detector_kinematics.py`:
`check_geodesic_deviation_gives_the_same_answer`, `check_arms_move_in_opposition`,
`check_differential_readout_recovers_the_full_strain`,
`check_cross_polarization_is_at_45_degrees`.

## The one thing a detector measures

`R_itjt`, and nothing else. [`FH` Eq. (3.10)] It is gauge invariant in linearized
theory, so it can be evaluated in whatever coordinates are convenient.
[`FH` text following Eq. (3.10)]

By [`FH` Eq. (2.70)],

```
R_itjt = -(1/2) hddot^TT_ij + Phi_,ij + Xidot_(i,j) - (1/2) Thetaddot delta_ij
```

so `R_itjt` contains time-varying near-zone fields alongside the wave. Motions
of bedrock, air, human bodies and, in `FH`'s example, tumbleweeds all contribute
to the detector output on the same footing as a gravitational wave.
[`FH` Sec. 3, Refs. 46-48] The detector cannot separate the two contributions:
this is Newtonian noise. See [[poisson-vs-wave-equations]].

## Error budget

Two distinct approximations, with different scalings, both stated by `FH`.

| Approximation | Fractional error | Origin |
|---|---|---|
| Geodesic deviation Eq. (3.7) is linear in `L^a` | `~ L / lambda` | curvature varies on the scale `lambda` |
| Identifying `\|L\|` with proper separation | `~ h L^2 / lambda^2` | the `O(x^2/R^2)` term in Eq. (3.9) |

using `R ~ lambda / sqrt(h)`, so that the wave's curvature scale `R` is much
larger than the scale `lambda` on which it varies. [`FH` Sec. 3]

For ground-based detectors `L <~ a few km` and `lambda >~ 3000 km`, so both are
negligible against the fractional distance change `~ h` itself. For a detector
with `L >~ lambda`, LISA among them, this analysis does not apply and other
techniques are required. [`FH` Sec. 3]

Checked in `scripts/check_detector_kinematics.py`:
`check_error_budget_is_negligible_for_ground_based`,
`check_error_budget_fails_for_a_space_based_arm`, `check_curvature_scale_relation`.

## Assumptions and domain of validity

- Freely falling test masses on nearby geodesics, `L^a u_a = 0`.
- Linear order in `L^a`.
- `L << lambda`. This is the assumption that separates ground-based from
  space-based detectors.
- Linearized theory, for the gauge invariance of `R_itjt`.

## Failure modes

1. **Applying Eq. (3.12) to a detector with `L >~ lambda`.** The error is then
   not small; other techniques are required.
2. **Assuming a detector can distinguish a gravitational wave from a nearby mass
   moving.** Both enter as `R_itjt`.
3. **Forgetting that Eq. (3.13) gives sensitivity to `h+` only** for that specific
   arm orientation. A real detector sees a weighted combination of `h+` and `hx`
   set by the source's sky position and orientation, which is the antenna pattern.
   `FH` defers this to Thorne (1987), Eqs. (104a,b). See `antenna-patterns-and-network-geometry`.
4. **Using `R_itjt` from Eq. (2.21) rather than Eq. (2.70) when near-zone fields
   matter.**
5. **Dropping the factor of `1/2` in Eq. (3.12).**
6. **Treating the local proper reference frame as global.** Equation (3.9) holds
   only for `x << R`.

## Boundary of this source

No antenna patterns, no polarization angle, no detector network, no noise curves,
no time-delay interferometry. `FH` states the physics of a single small detector
and points elsewhere for the rest. Layer 06, and `antenna-patterns-and-network-geometry`,
which is anchored on Anderson, Brady, Creighton & Flanagan (2001).

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 3, Eqs. (3.7)-(3.13).
