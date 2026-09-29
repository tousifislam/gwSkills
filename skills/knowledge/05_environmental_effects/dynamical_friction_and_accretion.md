---
id: dynamical-friction-and-accretion
title: Drag and accretion, and the two cutoffs that make them finite
layer: 05_environmental_effects
version: 0.1.0
maturity: provisional
primary_source: arXiv:2511.14841
source_equations: ["4.4.20", "4.4.21", "4.4.23", "4.4.25", "4.4.26", "4.4.27", "4.4.28", "4.4.29"]
requires:
  - light-ring-and-the-eikonal-correspondence
used_by:
  - environmental-dephasing
checks:
  - scripts/check_environments.py
---

## Purpose

A body moving through matter loses energy to drag,
`dE/dt = - (4 pi m_p^2 rho / v) log( R_max / R_min )`, `CG` Eq. (4.4.25), and gains
mass by accretion. Both are derived from a single two-body encounter, in the forms
`environmental_dephasing.md` converts into a gravitational-wave phase.

## Dynamical friction from one encounter

A perturber `m_p` passes a body `m_2` at rest with impact parameter `b` and speed
`v`. The transverse force integrates to `CG` Eq. (4.4.23),

```
delta v = (1/m_2) Int F_z dt = 2 m_p / (b v)          delta E = 2 m_p^2 m_2 / (b^2 v^2)
```

Summing over an annulus of impact parameters at number density `rho/m_2`, `CG`
Eq. (4.4.25):

```
dE/dt = - (4 pi m_p^2 rho / v) log( R_max / R_min )
```

In the `b` integral the `m_2` cancels: the drag depends on the medium's density,
not on what it is made of.

The physical picture is the wake. Bodies are deflected toward the perturber's path
and pile up behind it, and the overdensity pulls backward. Unlike viscous friction,
this does not require the medium to be a fluid or to have velocity gradients.

Checked in `scripts/check_environments.py`: `check_impulse_velocity_kick`, `check_coulomb_logarithm_and_the_cancellation`.

## The logarithm is a divergence, and both ends need a cutoff

`log(R_max/R_min)` diverges at both ends, as the Coulomb cross section does,
because the potential falls as `1/r`.

- **`R_max`**, the size of the environment. Beyond it there is nothing to drag on.
- **`R_min`**, the size of the perturber. `CG` takes `R_min ~ 3 sqrt(3) m_p`, the
  critical impact parameter for capture, below which particles are swallowed rather
  than deflected.

The `3 sqrt(3)` is the light ring: the same `3 sqrt(3) M` that appears in
`light_ring_and_the_eikonal_correspondence.md` as the inverse Lyapunov exponent and
the inverse orbital frequency, and the photon capture impact parameter for
Schwarzschild. The relativistic cutoff on a Newtonian drag calculation is thus set
by the light ring, the one place strong-field gravity enters this section.

`CG` also notes a second, cruder bound: within General Relativity a cutoff arises
anyway, because at `r^2 rho >~ 1` a black hole would form.

Checked in `scripts/check_environments.py`: `check_cutoff_is_the_light_ring`.

## Velocity distributions: Chandrasekhar and Ostriker

For a collisionless medium with an isotropic Maxwellian of dispersion `sigma`,
`CG` Eq. (4.4.26):

```
F = - (4 pi m_p^2 rho / v^2) log(R_max/R_min) [ erf(X) - 2 X e^(-X^2)/sqrt(pi) ],
                                                            X = v / (sqrt(2) sigma)
```

For a fluid medium of sound speed `c_s`, Ostriker's result, `CG` Eqs. (4.4.28),
(4.4.29), has the same `m_p^2 rho / v^2` prefactor with `I` replacing the bracket:

```
subsonic:    I = (1/2) log( (1 + v/c_s)/(1 - v/c_s) ) - v/c_s
supersonic:  I = (1/2) log( 1 - c_s^2/v^2 ) + log( v t / R_min )
```

Two results follow:

1. **The drag is not monotonic in velocity.** The bracket rises from zero while
   `1/v^2` falls. The collisionless force peaks at `X = 0.968`, that is at
   `v = 1.37 sigma`. A body moving much faster than the medium's dispersion feels
   almost no drag, so drag matters in the early inspiral and not the late one.
2. **Both treatments give `F ~ v` at low velocity.** The Chandrasekhar bracket goes
   as `4X^3/(3 sqrt(pi))` and the Ostriker subsonic `I` as `(v/c_s)^3/3`, and in
   both cases the `v^3` cancels the `1/v^2` to leave a linear drag. The
   collisionless and fluid pictures agree in the slow limit despite describing
   different physics, a check on both.

Checked in `scripts/check_environments.py`: `check_chandrasekhar_drag_is_not_monotonic`, `check_both_drag_laws_are_linear_at_low_velocity`, `check_supersonic_branch_is_complex_below_the_sound_speed`.

## Friction survives in full relativity

`CG` gives a kinematic argument that drag is not an artefact of the Newtonian
treatment. A photon of energy `E_i` bounces off the strong-field region of a black
hole moving toward it and returns with, `CG` Eq. (4.4.27),

```
E_f = ( (1 + v) / (1 - v) ) E_i
```

the square of the relativistic Doppler factor, the energy gain from a moving
mirror. The hole loses that energy, so it decelerates, with no fluid, wake or
Newtonian potential involved.

Checked in `scripts/check_environments.py`: `check_relativistic_mirror_gain`.

## Accretion

Two regimes, distinguished by the mean free path `lambda` against the perturber
size `R_p`:

| Regime | Rate | `CG` |
|---|---|---|
| Collisionless, `R_p << lambda` | `mdot = sigma_abs rho v = 16 pi m_p^2 rho / v` | (4.4.20) with (1.4.48) |
| Fluid, `R_p >> lambda` | `mdot = 4 pi kappa rho m_p^2 / (v^2 + c_s^2)^(3/2)` | Bondi-Hoyle |

The Bondi-Hoyle form reduces to the Bondi rate at `v -> 0`:
`4 pi kappa rho m_p^2 / c_s^3`, which with `G` and `c` restored is exactly the
`4 pi G^2 M^2 rho / c_s^3` of
`skills/knowledge/08_black_hole_astrophysics/bondi_accretion_and_nuclear_length_scales.md`.
That file derives it from steady spherical inflow onto a body at rest; here it is the
zero-velocity limit of a body ploughing through a medium.

Checked in `scripts/check_environments.py`: `check_bondi_hoyle_reduces_to_bondi`.

## Assumptions and domain of validity

1. **The impulse approximation**: straight-line motion, small deflection. It fails
   at small `b`, which is where `R_min` is needed.
2. **A homogeneous medium of constant density**, and linear motion. `CG` states
   that extension to circular motion is known only for constant density.
3. **No back-reaction on the medium**, and no self-gravity of the wake.
4. **Newtonian**, apart from the `R_min` cutoff and the mirror argument.
5. **The medium's constituents are particles**, that is their Compton wavelength is
   small. For light fields, use wave scattering instead.
6. **The Coulomb logarithm is `O(10)` and uncertain**, and it multiplies everything.
7. Chandrasekhar's formula is derived for an infinite homogeneous background, and
   `CG` flags that its suitability for real collisionless systems is debated.

## Failure modes

1. **Assuming slower means more drag.** The force peaks at `v = 1.37 sigma` and
   falls on both sides.
2. **Using the supersonic Ostriker `I` below `v = c_s`.** It contains
   `log(1 - c_s^2/v^2)`, which is complex for subsonic motion.
3. **Taking `log(R_max/R_min)` as a constant.** It is a divergence with two chosen
   cutoffs; a drag force quoted without them is undefined.
4. **Treating dynamical friction as viscosity.** It is a wake, with no velocity
   gradient and no microphysical collision.
5. **Using `mdot = 16 pi m_p^2 rho / v` in a fluid.** That is the collisionless
   cross section, and the regimes differ by which of `R_p` and `lambda` is larger.
6. **Dropping the `m_2` cancellation.** The drag depends on the medium's density,
   not on its granularity; a common error is to carry a particle mass into the
   answer.
7. **Applying any of this to a medium whose constituents are ultralight fields.**
   The particle description fails and the results change qualitatively.

## Boundary of this source

`CG` treats linear motion in a homogeneous medium and hands off. It does not derive
Chandrasekhar's or Ostriker's formulae, nor treat the wake's self-gravity, nor the
non-linear saturation of the overdensity, nor accretion of ultralight fields beyond
citing the literature, nor the Magnus and lift forces it mentions in passing for
scalar environments. The relativistic drag calculation is cited, not performed.

## Source

Cardoso, V., Biswas, S. and Sarkar, S. (2025). "The Physics of Black Holes and
Their Environments: Consequences for Gravitational Wave Science."
arXiv:2511.14841. Open access. Secs. 4.3, 4.4, Eqs. (4.4.20)-(4.4.30).
Chandrasekhar, S. (1943), *ApJ* **97**, 255. Ostriker, E. C. (1999),
*ApJ* **513**, 252.
