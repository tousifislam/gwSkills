---
id: geometric-optics-regime
title: The geometric optics regime, and the only fundamental definition of a GW
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["5.19-5.25"]
requires: [curved-background-perturbations, local-definition-of-gws]
used_by: [effective-stress-energy-tensor]
checks: null
---

## Purpose

Supply the missing ingredient: a *unique*, locally measurable split of a metric
into background plus gravitational wave. This is the only circumstance in which
`FH` regards a gravitational wave as being defined at all.

## The definition

In general the split of `g_ab` into background plus perturbation is a mathematical
device with no unique choice. It becomes unique when the wavelength `lambda` is
much smaller than the lengthscale `L` of the background curvature:

```
g^B_ab = < g_ab >                                             [FH Eq. (5.19)]
eps h_ab = g_ab - g^B_ab                                      [FH Eq. (5.20)]
```

The angular brackets denote an average over lengthscales **large compared to
`lambda` and small compared to `L`**. A covariant definition of such averaging is
due to Brill and Hartle. [`FH` Eq. (5.19) and Ref. 53]

`FH` offers the analogy of an orange: an overall roughly spherical curvature,
which is the background, and a dimpled texture on small scales, which is the wave.

The regime `lambda << L` is the **geometric optics regime**.

## The amplitude bound

The short-wavelength perturbation carries an effective stress tensor of order
`eps^2 h^2 / lambda^2`, which contributes curvature to the background of order
`1/L^2` at most. Hence

```
eps h <~ lambda / L                                           [FH Eq. (5.21)]
```

Since `lambda << L`, the perturbation is automatically small compared to the
background, which is what licenses using the linear formalism of
[[curved-background-perturbations]]. **The smallness of `h` is a consequence of
the scale separation, not an independent assumption.**

## The GW Riemann tensor

The same averaging applies to curvature. Since `g^B_ab` and `R^B_abcd` vary only
on scales `>~ L`,

```
< R^B_abcd > = R^B_abcd                                       [FH Eq. (5.23)]
eps delta R_abcd = R_abcd - < R_abcd >                        [FH Eq. (5.24)]
```

This is the **GW Riemann tensor**, obtained by the same unique and local procedure
as the metric perturbation itself.

Its operational meaning follows from the equivalence principle. At a point `P`,
choosing coordinates with `g^B_ab = eta_ab` and `Gamma^B = 0`,

```
g_ab = eta_ab + O(x^2 / L^2) + eps h_ab + O(eps^2)            [FH Eq. (5.25)]
```

so within a region `x << L` the flat-space analysis of Secs. 2 and 3 applies
directly. **The waveform an observer measures is just the components of the GW
Riemann tensor in that observer's local proper reference frame.** [`FH` Sec. 5.2]
That is what connects this section to
[[geodesic-deviation-and-detector-response]].

## When `lambda ~ L`

The split can still be uniquely defined in some cases, for instance when the
background is static, as for perturbations of a star, or homogeneous, as for FRW.
**But the perturbations are then not gravitational waves**, even though their
evolution is computed with the same linearized Einstein equation. [`FH` Sec. 5.2]

`FH` gives the inflationary example, and it is the sharpest statement in the
section:

- Early in inflation a mode has `lambda` smaller than the Hubble scale `L`. It is
  inside the horizon, excitations are locally measurable, and it **is** a
  gravitational wave.
- As inflation proceeds the wavelength redshifts past `L`. The mode is outside the
  horizon, excitations are **not** locally measurable, and it is **not** a
  gravitational wave.
- After inflation the mode re-enters the horizon and becomes a gravitational wave
  again.

## Relation to the flat-space definition

For perturbations of flat spacetime, this definition and the TT-piece definition of
[[gauge-invariant-metric-decomposition]] do **not** always coincide. Far from
sources they do. [`FH` Sec. 5.2] The reason is that the TT piece varies on the
scale `lambda`, which is short compared with the scale `~ r` on which the other
pieces vary, apart from other dynamic pieces that are smaller by `lambda^2/r^2` or
more.

## Failure modes

1. **Calling a super-horizon cosmological mode a gravitational wave.** It is not,
   by the only definition available.
2. **Assuming the background-plus-perturbation split is always physical.** Outside
   `lambda << L` it is a choice, not a measurement.
3. **Averaging on the wrong scale.** The averaging scale must lie between
   `lambda` and `L`. There is no such scale when `lambda ~ L`, which is precisely
   why the definition fails there.
4. **Treating `eps h <~ lambda/L` as an assumption to be checked separately.** It
   follows from the scale separation.
5. **Applying the flat-space TT-piece definition close to a source**, where it does
   not coincide with this one.
6. **Assuming geometric optics holds everywhere.** It holds sufficiently far from
   all radiating sources, which is a statement about where, not a universal
   licence.

## Boundary of this source

`FH` sketches geometric optics and refers to Ref. [31] for the full formalism,
including the transport equations that evolve amplitude and polarization along
null geodesics. Gravitational lensing of waves, wave-optics diffraction when the
wavelength is comparable to the lens scale, and cosmological propagation effects
are not in this paper.

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 5.2, Eqs. (5.19)-(5.25).
The averaging procedure is Brill & Hartle, `FH` Ref. [53].
