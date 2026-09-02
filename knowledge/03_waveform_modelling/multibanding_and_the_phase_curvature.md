---
id: multibanding-and-the-phase-curvature
title: The grid you need thins as the eleven-sixths power of frequency, which is where the factor of fifty comes from
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: García-Quirós et al. (2020), arXiv:2001.10897
source_equations: []
requires:
  - phenomenological-construction
used_by: []
checks:
  - scripts/check_phenom.py
---

## Purpose

A frequency-domain likelihood is evaluated on a uniform grid whose spacing is fixed by
the segment length, `df = 1/T`, and that grid is absurdly fine at high frequency where
the waveform is smooth. **Multibanding evaluates the model on a coarse adapted grid and
interpolates onto the uniform one.** This file derives how coarse the adapted grid can
be, which turns the speedup from a measured number into a predictable one.

## The criterion

`GHMB` set the local spacing by a **local interpolation error** rather than by the
heuristic used in earlier work. Linear interpolation of a function with second derivative
`Psi''` over a spacing `h` has error `~ (1/8) |Psi''| h^2`, so a phase error budget
`eps` gives

```
h(f)  =  sqrt( 8 eps / |Psi''(f)| )
```

and the number of points needed is `Int df / h(f)`.

## The scaling, which is the whole result

For the leading stationary-phase chirp phase `Psi ~ f^(-5/3)`,

```
Psi''  ~  f^(-11/3)        so        h(f)  ~  f^(11/6)
```

**[verified]**: the spacing at `1000 Hz` exceeds that at `20 Hz` by `1302.5`, and
`(1000/20)^(11/6) = 1302.5` exactly. **The grid thins as the eleven-sixths power of
frequency**, which is steep enough that almost all the points end up at the low-frequency
end.

Integrating, the point count goes as `f^(-5/6)`, so it is **dominated by `f_low` and
almost independent of `f_max`**. That has a practical consequence worth stating
separately: **extending a search to lower frequency costs less than proportionally**.
Halving `f_low` from `20` to `10 Hz` takes the adapted grid from `650` to `1179` points
**[verified]**, a factor of `1.8` rather than `2`, and `2^(5/6) = 1.78`.

## The size of the gain

For `Mc = 30 M_sun` over `20` to `1000 Hz` with a `32`-second segment **[verified]**:

| grid | points | speedup |
|---|---|---|
| uniform, `df = 1/32 Hz` | `31360` | `1` |
| adapted, `1e-4` rad budget | `650` | **`48`** |
| adapted, `1e-3` rad budget | `206` | `153` |

**A factor of about fifty, for a phase error budget of `1e-4` radians.** Put that against
the accuracy criterion of [[waveform-accuracy-requirements]]: a phase error of `1e-4` rad
corresponds to a mismatch of order `1e-8`, four orders below anything the models
themselves achieve ([[seobnrv5-construction]]). **The interpolation error is not the
limiting error and cannot be made so at any sensible budget**, which is why the technique
is free rather than a trade.

## Why the merger is the hard part

The scaling above is the inspiral's. `GHMB`'s contribution over earlier multibanding is
extending it **through merger and ringdown and to modes beyond the quadrupole**, where
`Psi''` no longer follows a power law and the phenomenology has to be understood
case by case. The ringdown is a Lorentzian, so its phase curvature peaks at the ringdown
frequency rather than decaying, and a grid built on the inspiral scaling would be too
coarse exactly where the signal ends.

**The `(3,2)` mode needs its own routine.** `lalsimulation` 6.2.0 exposes both
`SimIMRPhenomXHMMultiBandOneMode` and `SimIMRPhenomXHMMultiBandOneModeMixing`
**[verified]**, the second for the mode-mixing case. That is the API-level trace of the
physics in [[ringdown-mode-mixing]]: a mode built from two spheroidal contributions with
different ringdown frequencies has two Lorentzians and therefore two regions of high
curvature, which a single-mode grid does not anticipate.

## Where else it applies

`CRJ` apply the same technique to the binary neutron star models
`IMRPhenomXAS_NRTidalv2` and `IMRPhenomXP_NRTidalv2`, and it is worth more there: a
binary neutron star signal starts lower and lasts longer, so the uniform grid is larger
while the adapted one grows only as `f_low^(-5/6)`. The technique was also extended to
the precessing Euler angles in `IMRPhenomXPHM`, which are smooth functions of frequency
and interpolate at least as well as the phase.

## Inputs and output

Input: a model, a frequency range, a uniform output grid, and an error budget. Output:
the waveform on the uniform grid. **The budget is on the interpolation error alone** and
says nothing about the model's own accuracy, which is separate and larger by orders of
magnitude.

## Assumptions and domain of validity

The `f^(11/6)` scaling is the leading-order inspiral result and does not hold through
merger-ringdown, where the adapted grid is built from the known phenomenology instead.
The linear-interpolation error estimate assumes the phase is smooth on the scale of `h`,
which fails at the piecewise-region boundaries of [[phenomenological-construction]] where
the second derivative jumps. The point counts above are for one chirp mass; the scaling
`N ~ Mc^(5/8)` at fixed band follows from `Psi'' ~ Mc^(5/3)`.

## Conventions

`Psi(f)` is the frequency-domain phase in radians, `h` the local grid spacing in hertz,
`eps` the phase error budget in radians. `GHMB` denotes García-Quirós, Husa,
Mateu-Lucena & Borchers; `CRJ` Colleoni, Ramis Vidal, Johnson-McDaniel et al.

## Failure modes

1. **Setting the budget from the model's accuracy.** They are unrelated: `1e-4` rad of
   interpolation error is `1e-8` in mismatch, far below the model error, so a much
   looser budget than instinct suggests is still free.
2. **Assuming the speedup transfers between systems.** It scales with the uniform grid
   size, which grows with segment length, and with `Mc^(-5/8)`. A long low-mass signal
   gains more.
3. **Using an inspiral-derived grid through ringdown.** The curvature peaks there rather
   than decaying.
4. **Applying a single-mode grid to `(3,2)`.** Two spheroidal contributions means two
   Lorentzians; `lalsimulation` has a separate routine for exactly this.
5. **Interpolating the complex waveform rather than the amplitude and phase.** The
   waveform oscillates on the scale of `1/T`; the amplitude and phase do not, which is
   what makes the whole technique possible.
6. **Assuming lower `f_low` is proportionally expensive.** It is not, in the adapted
   grid: `f_low^(-5/6)`.
7. **Reading the technique as specific to Phenom.** It applies to any model that returns
   a smooth amplitude and phase pointwise, which excludes anything that must be
   integrated.

## Boundary of this source

`GHMB` give the algorithm, the error criterion and measured accelerations across the
parameter space. **They do not give the `f^(11/6)` scaling in closed form, nor the
`f_low^(-5/6)` dependence of the total point count**; both are derived here, and both
are what make the measured speedups predictable rather than empirical. The paper does not
treat the interaction with the region boundaries, where the phase is only C1.

## Source

García-Quirós, C., Husa, S., Mateu-Lucena, M. and Borchers, A. (2020). "Accelerating the
evaluation of inspiral-merger-ringdown waveforms with adapted grids." arXiv:2001.10897v1.
**Open access.**

Colleoni, M., Ramis Vidal, F. A., Johnson-McDaniel, N. K., Dietrich, T., Haney, M. and
Pratten, G. (2025). arXiv:2311.15978v2, for the binary neutron star application.
**Open access.** Routine names verified against `lalsimulation` 6.2.0.
See `references/sources.md`.
