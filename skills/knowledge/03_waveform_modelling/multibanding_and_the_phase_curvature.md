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

Multibanding evaluates a model on a coarse adapted grid and interpolates onto the uniform
`df = 1/T` grid of the likelihood. The adapted spacing grows as `h(f) ~ f^(11/6)`, so the
point count is set by `f_low`, and for `Mc = 30 M_sun` over `20` to `1000 Hz` the speedup
is `48` at a `1e-4` rad budget.

## The criterion

`GHMB` set the local spacing by a local interpolation error rather than by the
heuristic used in earlier work. Linear interpolation of a function with second derivative
`Psi''` over a spacing `h` has error `~ (1/8) |Psi''| h^2`, so a phase error budget
`eps` gives

```
h(f)  =  sqrt( 8 eps / |Psi''(f)| )
```

and the number of points needed is `Int df / h(f)`.

## The eleven-sixths scaling

For the leading stationary-phase chirp phase `Psi ~ f^(-5/3)`,

```
Psi''  ~  f^(-11/3)        so        h(f)  ~  f^(11/6)
```

The spacing at `1000 Hz` exceeds that at `20 Hz` by `1302.5`, and
`(1000/20)^(11/6) = 1302.5` exactly. The grid thins as the eleven-sixths power of
frequency, so almost all the points sit at the low-frequency end.

Integrating, the point count goes as `f^(-5/6)`, so it is dominated by `f_low` and almost
independent of `f_max`. Extending a search to lower frequency therefore costs less than
proportionally: halving `f_low` from `20` to `10 Hz` takes the adapted grid from `650` to
`1179` points, a factor of `1.8` rather than `2`, and `2^(5/6) = 1.78`.

## The size of the gain

For `Mc = 30 M_sun` over `20` to `1000 Hz` with a `32`-second segment:

| grid | points | speedup |
|---|---|---|
| uniform, `df = 1/32 Hz` | `31360` | `1` |
| adapted, `1e-4` rad budget | `650` | `48` |
| adapted, `1e-3` rad budget | `206` | `153` |

By the accuracy criterion of [[waveform-accuracy-requirements]], a phase error of `1e-4`
rad corresponds to a mismatch of order `1e-8`, four orders below anything the models
themselves achieve ([[seobnrv5-construction]]). The interpolation error cannot be the
limiting error at any sensible budget, so the speedup costs no accuracy.

Checked in `scripts/check_phenom.py`: `check_the_grid_thins_as_the_eleven_sixths_power`,
`check_the_speedup_is_about_fifty`,
`check_the_point_count_is_dominated_by_the_low_frequency_end`,
`check_the_interpolation_error_is_never_the_limiting_error`.

## Why the merger is the hard part

The scaling above is the inspiral's. `GHMB` extend multibanding through merger and
ringdown and to modes beyond the quadrupole, where `Psi''` no longer follows a power law
and the phenomenology has to be understood case by case. The ringdown is a Lorentzian, so
its phase curvature peaks at the ringdown frequency rather than decaying, and a grid built
on the inspiral scaling would be too coarse where the signal ends.

The `(3,2)` mode needs its own routine. `lalsimulation` 6.2.0 exposes both
`SimIMRPhenomXHMMultiBandOneMode` and `SimIMRPhenomXHMMultiBandOneModeMixing`, the second
for the mode-mixing case. This is the API-level trace of [[ringdown-mode-mixing]]: a mode
built from two spheroidal contributions with different ringdown frequencies has two
Lorentzians and therefore two regions of high curvature, which a single-mode grid does
not anticipate. Checked in `scripts/check_mixing.py`:
`check_lalsuite_has_a_separate_routine_for_the_mixing_case`.

## Where else it applies

`CRJ` apply the same technique to the binary neutron star models
`IMRPhenomXAS_NRTidalv2` and `IMRPhenomXP_NRTidalv2`, where it gains more: a binary
neutron star signal starts lower and lasts longer, so the uniform grid is larger while the
adapted one grows only as `f_low^(-5/6)`. The technique was also extended to the
precessing Euler angles in `IMRPhenomXPHM`, which are smooth functions of frequency and
interpolate at least as well as the phase.

## Inputs and output

Input: a model, a frequency range, a uniform output grid, and an error budget. Output:
the waveform on the uniform grid. The budget is on the interpolation error alone and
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
   interpolation error is `1e-8` in mismatch, far below the model error, so a looser
   budget still costs no accuracy.
2. **Assuming the speedup transfers between systems.** It scales with the uniform grid
   size, which grows with segment length, and with `Mc^(-5/8)`; a long low-mass signal
   gains more.
3. **Using an inspiral-derived grid through ringdown.** The curvature peaks there rather
   than decaying.
4. **Applying a single-mode grid to `(3,2)`.** Two spheroidal contributions means two
   Lorentzians; `lalsimulation` has a separate routine for this case.
5. **Interpolating the complex waveform rather than the amplitude and phase.** The
   waveform oscillates on the scale of `1/T`; the amplitude and phase do not, which makes
   the technique possible.
6. **Assuming lower `f_low` is proportionally expensive.** The adapted grid grows as
   `f_low^(-5/6)`.
7. **Reading the technique as specific to Phenom.** It applies to any model that returns
   a smooth amplitude and phase pointwise, which excludes anything that must be
   integrated.

## Boundary of this source

`GHMB` give the algorithm, the error criterion and measured accelerations across the
parameter space. They do not give the `f^(11/6)` scaling in closed form, nor the
`f_low^(-5/6)` dependence of the total point count; both are derived here, and both
make the measured speedups predictable. The paper does not treat the interaction with the
region boundaries, where the phase is only C1.

## Source

García-Quirós, C., Husa, S., Mateu-Lucena, M. and Borchers, A. (2020). "Accelerating the
evaluation of inspiral-merger-ringdown waveforms with adapted grids." arXiv:2001.10897v1.
Open access.

Colleoni, M., Ramis Vidal, F. A., Johnson-McDaniel, N. K., Dietrich, T., Haney, M. and
Pratten, G. (2025). arXiv:2311.15978v2, for the binary neutron star application.
Open access. Routine names verified against `lalsimulation` 6.2.0.
See `references/sources.md`.
