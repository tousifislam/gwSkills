---
id: equatorial-asymmetry-and-the-recoil
title: A model that imposes the mode-symmetry relation predicts exactly zero out-of-plane recoil
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Estellés et al. (2026), arXiv:2506.19911; Albanesi (2025), arXiv:2411.04024
source_equations: []
requires:
  - effective-one-body-foundations
used_by: []
checks:
  - scripts/check_modes.py
---

## Purpose

Waveform models build the modes `h_lm` and then, almost universally, fill in the
negative-`m` modes with a symmetry relation instead of computing them. **That relation
is an exact consequence of a symmetry the system may not have, and imposing it forces
one physical observable to vanish identically.** This file derives which one, and gives
what computing the modes honestly was worth. The same theme, an assumption baked into
mode construction, covers the `m = 0` modes at the end.

## The relation and what it assumes

For a binary whose orbital plane is a symmetry plane, reflection gives

```
h_{l,-m}  =  (-1)^l  conj( h_{lm} )
```

This holds exactly for non-precessing binaries and is used to halve the number of modes
that must be modelled. **For a precessing binary the orbital plane is not a symmetry
plane**, and in the co-precessing frame the relation is violated. `EBEFP` call the
violation *equatorial asymmetry*.

## What imposing it forces to zero

The linear momentum carried away has flux `dP^i/dt` proportional to
`Int |hdot|^2 n^i dOmega`. Taking `z` along the orbital angular momentum,

```
dP_z/dt  ~  Int  |hdot|^2  cos(theta)  dOmega
```

**If the mode relation holds, the radiated energy per solid angle is symmetric about
the equator**, `dE/dOmega(pi - theta) = dE/dOmega(theta)`, **[verified]** to `1.9e-15`
by direct summation of spin-weighted harmonics. The integrand of `dP_z/dt` is then an
odd function about the equator, and the integral vanishes.

**[verified]** numerically over five mode pairs: with the relation imposed,

```
P_z / E  =  7.6e-17
```

zero to machine precision. **This is not an approximation the model makes well or
badly. It is an identity.** A model that fills in negative-`m` modes by the symmetry
relation predicts *exactly* no recoil along the orbital angular momentum, at any mass
ratio, any spin, and any calibration quality.

## The response is first order in the asymmetry

Breaking the relation by a fractional amount `eps` in each mode pair **[verified]**:

| `eps` | `P_z / E` |
|---|---|
| `0` | `7.6e-17` |
| `1e-3` | `-4.3e-4` |
| `1e-2` | `-4.3e-3` |
| `1e-1` | `-4.1e-2` |

**Linear in `eps` over three decades.** So the out-of-plane recoil is a first-order
probe of a quantity that symmetric models set to zero: it is the most sensitive
observable available for the asymmetry, and simultaneously the one such models cannot
produce at all.

## What computing them buys

`EBEFP` add equatorial-asymmetric contributions to the `l = m <= 4` co-precessing modes
of `SEOBNRv5PHM`, calibrated against `1523` precessing numerical-relativity waveforms
and single-spin precessing test-body plunging geodesics:

| Quantity | `SEOBNRv5PHM` | with asymmetry |
|---|---|---|
| **median relative recoil error** | **`70 %`** | **`1 %`** |
| median unfaithfulness | baseline | up to `50 %` lower |

**A factor of `70` in the recoil** **[verified]** arithmetic, which is what the section
above predicts: the observable was structurally absent, not merely mismodelled. The
unfaithfulness gain is real but ordinary; the recoil gain is categorical.

Downstream, a reanalysis of GW200129 gives a **threefold increase in the spin-precessing
Bayes factor**. An observable the model could not produce was being marginalized over.

## The other symmetry assumption: `m = 0`

The `m = 0` modes are **real**, not complex, which is why the standard machinery does
not apply to them: amplitude-and-phase decomposition, factorized resummation and
ringdown attachment all assume a complex mode with a well-defined phase. `A25` observes
that state-of-the-art EOB models simply omit them from the co-precessing frame, and
supplies the missing construction by **complexifying the real mode with a Hilbert
transform**, applying the standard complex-mode treatment, and taking the real part at
the end.

The `(2,0)` mode is also where the **displacement memory** lives, which `A25` adds
through the Bondi-van der Burg-Metzner-Sachs balance laws. Against the
`NRHybSur3dq8_CCE` surrogate, the equal-mass non-spinning quadrupole reaches a mismatch
of `6e-4` at `50 M_sun` **at the inclination that maximizes the `(2,0)` contribution**,
which is the honest way to quote it: the mode is invisible face-on and matters near edge
on.

`m = 0` modes matter most **when the radial acceleration is large**, so on eccentric
orbits and during plunge, which is why they were tolerable to omit for quasi-circular
inspiral and are not for the generic-orbit models of
[[eccentric-eob-and-generic-orbits]].

## Inputs and output

Input: the co-precessing-frame modes and a choice of whether to model negative `m`
independently. Output: a mode set. **The recoil is an integral of the flux over the
whole coalescence**, so an asymmetry present only near merger still dominates it, and a
model accurate in unfaithfulness can be badly wrong in recoil.

## Assumptions and domain of validity

The vanishing argument is exact for the mode relation as stated and for the leading
momentum-flux expression; subleading terms do not rescue it, because they inherit the
same symmetry. The numerical demonstration uses five mode pairs with random amplitudes,
which establishes the identity rather than any particular waveform's recoil. `EBEFP`
model asymmetry only for `l = m <= 4`, so asymmetric contributions in other modes remain
absent.

## Conventions

Modes in the co-precessing frame, `-2` spin-weighted spherical harmonics in the
Goldberg convention. `z` along the orbital angular momentum. `EBEFP` denotes Estellés,
Buonanno, Enficiaud, Foo & Pompili; `A25` denotes Albanesi.

## Failure modes

1. **Quoting a recoil from a model that imposes the symmetry relation.** It is zero out
   of plane by construction, and whatever the model reports came from a separate fit,
   not from the waveform.
2. **Judging the fix by unfaithfulness.** The mismatch improved by up to `50 %`; the
   recoil improved by a factor of `70`. Unfaithfulness is insensitive to exactly the
   thing that was missing.
3. **Assuming a well-calibrated precessing model has the asymmetry.** `SEOBNRv5PHM` is
   calibrated to hundreds of simulations and still had a `70 %` median recoil error,
   because calibration cannot supply a structurally absent degree of freedom.
4. **Applying the relation in the inertial frame.** It is a co-precessing-frame
   statement; the inertial-frame modes mix under the rotation.
5. **Omitting `m = 0` modes on an eccentric orbit.** They scale with radial
   acceleration, which is what eccentricity makes large.
6. **Treating an `m = 0` mode with complex-mode machinery.** It is real, so its "phase"
   is not defined until it is complexified.
7. **Reading the `6e-4` memory mismatch as a typical number.** It is quoted at the
   inclination that maximizes the `(2,0)` contribution, which is the hardest case, and
   the mode contributes nothing face-on.

## Boundary of this source

`EBEFP` supply the asymmetric mode construction and the measured improvements; `A25`
supplies the `m = 0` construction and the memory. **Neither states that the symmetry
relation forces the out-of-plane recoil to vanish identically, and neither exhibits the
linear response to the asymmetry**; both are derived here. `EBEFP` cover `l = m <= 4`
quasi-circular precessing systems only. Neither treats the recoil's astrophysical
consequences, which are
`skills/knowledge/08_black_hole_astrophysics/` territory, nor the numerical-relativity recoil
fits that models otherwise rely on.

## Source

Estellés, H., Buonanno, A., Enficiaud, R., Foo, C. and Pompili, L. (2026). "Adding
equatorial-asymmetric effects for spin-precessing binaries into the SEOBNRv5PHM waveform
model." arXiv:2506.19911v2. **Open access.**

Albanesi, S. (2025). "Real modes and null memory contributions in effective-one-body
models." arXiv:2411.04024v2. **Open access.** See `references/sources.md`.
