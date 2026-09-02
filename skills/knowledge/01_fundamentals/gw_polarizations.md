---
id: gw-polarizations
title: The two polarizations, h-plus and h-cross
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["2.22", "2.23"]
requires: [transverse-traceless-gauge]
used_by: [geodesic-deviation-and-detector-response, spherical-harmonic-modes]
checks: scripts/check_linearized_theory.py
---

## Purpose

Reduce the transverse-traceless perturbation to its two independent components and
say precisely what they are defined relative to.

## Core equations

For a wave propagating along `z`, so that `h^TT_ij = h^TT_ij(t - z)`:

```
h^TT_xx = -h^TT_yy = h+(t - z)                                [FH Eq. (2.22)]
h^TT_xy =  h^TT_yx = hx(t - z)                                [FH Eq. (2.23)]
```

all other components zero. In matrix form, in the transverse plane,

```
h^TT_ij = [  h+   hx  ]
          [  hx  -h+  ]
```

## How the count gets to two

1. `box h^TT_ij = 0` admits `h^TT_ij = h^TT_ij(t - z)`.
2. The Lorenz condition `d_z h^TT_zj = 0` makes `h^TT_zj` constant in `z`.
3. Asymptotic flatness, `h_ab -> 0` as `r -> infinity`, forces that constant to
   zero. [`FH` Sec. 2.1]
4. Only `h^TT_xx`, `h^TT_xy`, `h^TT_yx`, `h^TT_yy` survive.
5. Symmetry and tracelessness leave two independent. [`FH` Eq. (2.19)]

Step 3 is a boundary condition, not algebra. A calculation that omits it keeps a
spurious constant.

## What the labels mean

The `+` and `x` polarizations act tidally, squeezing along one transverse axis
while stretching along the other. `x` is `+` rotated by **45 degrees** in the
transverse plane. [`FH` Sec. 3 and Fig. 1] The 45 degrees, rather than 90, is the
signature of a spin-2 field, and it is why the antenna pattern of a detector
depends on `2 psi` rather than `psi`.

## Assumptions and domain of validity

- Flat background, TT gauge, so everything in
  [[transverse-traceless-gauge]] applies, including global vacuum and asymptotic
  flatness.
- Propagation along `z`. For a general direction, replace the transverse plane by
  the plane orthogonal to `n` and see [[tt-projection-operator]].

## Conventions

**`h+` and `hx` are not basis free.** They are fixed only after choosing

1. a propagation direction `n`, and
2. a pair of orthonormal axes spanning the plane transverse to `n`.

Rotating those axes by an angle `psi` mixes `h+` and `hx` through `2 psi`. `FH`
never introduces a polarization angle and never fixes the transverse basis, so
**this paper does not settle the sign or origin of `psi`**, and treatments in the
literature differ by a sign. `ABCF` does settle it, and LALSuite follows `ABCF`
exactly: `psi_LAL = +psi_ABCF`, **[verified]** to float precision over 500 random sky
positions and angles, with the sign-flipped alternative failing by more than `0.1`.
`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md` carries that check.
**Settle the convention before passing a `psi` between codes**: the observed strain is
correct in either sign as long as they are not mixed, so the error is silent and
surfaces only as a polarization posterior mirrored about zero.

The combination `h+ - i hx` and its expansion in spin-weighted spherical harmonics
is the representation waveform models actually use, and is not in this paper. See
[[spherical-harmonic-modes]].

## Failure modes

1. **Quoting `h+` and `hx` without stating the transverse basis.** They are
   meaningless otherwise, and this is the most common way two correct calculations
   disagree.
2. **Taking a polarization-angle convention from this paper.** It has none. Any
   `psi` in an expression came from elsewhere and carries that source's sign.
3. **Assuming `x` is `+` rotated by 90 degrees.** It is 45.
4. **Dropping the asymptotic-flatness argument** and keeping a constant `h^TT_zj`.
5. **Reading `t - z` as anything other than retarded time in units `c = 1`.**
6. **Treating `h+` and `hx` as independent observables of a single detector.** One
   detector measures one weighted combination. See
   [[geodesic-deviation-and-detector-response]] and `skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md`.

## Boundary of this source

No polarization angle, no antenna patterns, no inclination dependence, no
`(l, m)` mode decomposition, and no discussion of the extra polarization states
that appear in alternative theories of gravity. `FH` Sec. 3 defers antenna
patterns to Thorne (1987), Eqs. (104a,b).

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 2.1, Eqs. (2.22),
(2.23), and Fig. 1.
