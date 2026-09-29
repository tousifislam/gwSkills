---
id: conventions-and-units
title: Index conventions, signature, and geometric units
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["Sec. 1.1", "2.1"]
requires: []
used_by: [metric-perturbation-and-linearization, quadrupole-formula]
checks: scripts/check_units.py
---

## Purpose

Signature `(-,+,+,+)`, MTW curvature, symmetrization with weight `1/2`, `G = c = 1`,
and `1 M_sun = 4.92549e-6 seconds = 1476.63 metres`.

## Conventions

**Signature** `eta_ab = diag(-1, +1, +1, +1)`. [`FH` text following Eq. (2.1)]
Curvature conventions follow Misner, Thorne & Wheeler.

**Indices.** `a, b, c ... h` are spacetime indices running over `0, 1, 2, 3` or
`t, x, y, z`. `i, j, k ... n` are spatial indices running over `1, 2, 3`. `FH`
calls this the Fortran convention, after Baumgarte & Shapiro. [`FH` Sec. 1.1]

**Symmetrization** carries the weight:

```
A_(ab) = (1/2) (A_ab + A_ba)
```

so that Eq. (2.8), `h'_ab = h_ab - 2 d_(a xi_b)`, means
`h_ab - (d_a xi_b + d_b xi_a)`. A convention that omits the `1/2` changes the
factor of 2 in every gauge transformation.

**Spatial index position is immaterial** in linearized theory and in Cartesian
coordinates only:

```
u_i v_i = u^i v_i = u_i v^i
```

Raising or lowering a time index flips the sign:

```
f^t = -f_t          f^x = f_x
```

[`FH` text following Eq. (2.2)]

**Units.** `G = c = 1` throughout, restored only where a number is wanted. Mass,
length and time then share a unit.

## Conversions

```
1 second   = 299,792,458 metres
1 M_sun    = 1476.63 metres    = 1.5 km       (G M_sun / c^2)
1 M_sun    = 4.92549e-6 seconds = 5 microsec  (G M_sun / c^3)
```

[`FH` Sec. 1.1]

These are two different conversions of the same mass and are not interchangeable.
The length form `G M / c^2` is half the Schwarzschild radius. The time form
`G M / c^3` is what appears in every frequency-domain waveform expression, and is
`lal.MTSUN_SI` in LALSuite, which agrees with `FH` to the digits `FH` quotes.
`skills/knowledge/02_binary_dynamics/chirp_mass.md` uses this constant to express
`M_c` in seconds; the geometric-unit frequency-domain expressions of
[[taylor-approximants]] convert to SI through it.

Checked in `scripts/check_units.py`: `check_msun_in_metres`, `check_msun_in_seconds`,
`check_msun_is_half_the_schwarzschild_radius`, `check_lal_mtsun_agrees`.

## Failure modes

1. **Raising and lowering spatial indices freely outside linearized theory.** The
   freedom comes from `eta_ij = delta_ij` in Cartesian coordinates and disappears
   when indices are moved with a curved background metric, as in
   [[curved-background-perturbations]], or in spherical coordinates.
2. **Missing the sign on a raised time index.** `f^t = -f_t`, a source of sign
   errors in expressions mixing `T^tt` and `T_tt`.
3. **Confusing the two `M_sun` conversions.** Using `1476.63` where
   `4.92549e-6` is meant is an error of `3e8`, which is large enough to be caught,
   and using `1.5 km` as if it were the Schwarzschild radius is an error of 2,
   which is not.
4. **Reading `||h_ab|| << 1` as a statement about the field alone.** It also
   constrains the coordinates to be approximately Cartesian. See
   [[metric-perturbation-and-linearization]].
5. **Assuming a symmetrization convention without the `1/2`.**

## Boundary of this source

`FH` does not fix a Fourier transform sign convention beyond the plane-wave form
in Eq. (2.17), does not define a polarization angle, and does not adopt a
`(l, m)` mode convention. Each is settled in the file that uses it.

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 1.1 and Eq. (2.1).
