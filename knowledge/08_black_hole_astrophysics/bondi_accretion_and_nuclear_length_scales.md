---
id: bondi-accretion-and-nuclear-length-scales
title: Bondi accretion, and why the Eddington limit is what saves the black hole
layer: 08_black_hole_astrophysics
version: 0.1.0
maturity: provisional
primary_source: arXiv:1807.11489
source_equations: ["5.7", "5.12", "5.13", "5.24", "5.25", "5.26"]
requires:
  - massive-black-hole-growth
used_by:
  - massive-black-hole-mass-measurements
checks:
  - scripts/check_bh_astrophysics.py
---

## Purpose

`massive_black_hole_growth.md` takes the Eddington limit as given. This file
supplies the accretion rate the gas supply would deliver **without** it, and shows
why the limit is not a detail but the thing that makes the problem well posed. It
also fixes the four length scales of a galactic nucleus, which
`massive_black_hole_mass_measurements.md` needs in order to say what is observable.

## Core equations

The Bondi radius, where the escape speed matches the sound speed, and the
spherically symmetric steady accretion rate that follows from it:

```
r_B = G M / c_s^2                                            [COSM Eq. (5.7)]

Mdot_B = 4 pi G^2 M^2 rho_inf / c_s^3    (lambda = 1)         [COSM Eq. (5.13)]
```

with `lambda = Mdot / (4 pi r_B^2 c_s rho_inf)` the dimensionless eigenvalue of the
transonic solution, `COSM` Eq. (5.12). **[verified]**: Eq. (5.13) is exactly
`lambda = 1` substituted into Eq. (5.12), and it is dimensionally
`4 pi r_B^2 c_s rho_inf`, a flux of gas at the sound speed through the Bondi sphere.

## The exponent is the whole story

**`Mdot_B` scales as `M^2`, not `M`.** That is a qualitatively different growth law
from Eddington, and the difference is not a factor:

| | `dM/dt` | Solution | Fate |
|---|---|---|---|
| Bondi | `k M^2` | `M_0 / (1 - k M_0 t)` | **diverges at finite `t = 1/(k M_0)`** |
| Eddington | `M / tau` | `M_0 e^(t/tau)` | exponential, finite forever |

**[verified]** by integrating both. `COSM` states the finite-time divergence; the
consequence is that **Bondi accretion cannot be the growth law of a massive black
hole**, because unchecked it would consume the universe on a schedule. Something
must cap it, and that something is radiation pressure from the accretion flow
itself, which Bondi's derivation ignores entirely.

**Which law applies is decided by mass.** Setting `Mdot_B = Mdot_Edd` gives
**[derived]**

```
M_crit = c_s^3 m_p / ( epsilon sigma_T c G rho_inf )
```

**[verified]** at about `9e5 M_sun` for `c_s = 100 km/s`, `epsilon = 0.1` and the
gas density implied by `COSM`'s own normalization of Eq. (5.13). **Below `M_crit`
the gas supply is the bottleneck and Bondi governs; above it, radiation pressure is,
and Eddington governs.** So Bondi is the right law for stellar-mass and
intermediate-mass objects in dense gas, and the wrong one for the massive black
holes whose growth `massive_black_hole_growth.md` computes. `M_crit` scales as
`c_s^3 / rho_inf`, so the crossover moves by orders of magnitude between
environments.

## Four length scales, spanning eleven decades

`COSM` Eqs. (5.24)-(5.26) plus the galaxy scale:

| Scale | Definition | `M = 1e9 M_sun` |
|---|---|---|
| `r_s = 2GM/c^2` | horizon | `~1e-4 pc` |
| `r_i = 2GM/sigma^2` | influence radius: potential beats stellar kinetic energy | `~1e2 pc` |
| `r_B = 2GM/c_s^2` | Bondi radius: same condition with gas sound speed | comparable, since `c_s ~ sigma` |
| `r_gal` | host galaxy | `~1e5 pc` |

**`r_i / r_s = (c/sigma)^2 ~ 1e6`** **[verified]**, an identity, not a coincidence:
both radii are `2GM` over a squared speed, so their ratio is a squared speed ratio
and nothing else. The black hole is felt over `1e-6` to `1e-3` of its host.

**That ratio is the entire observational difficulty.** Resolving `r_i` at 1 mas,
the best HST can do, means `~1 pc` at 100 Mpc, so direct dynamical masses stop at
roughly that distance. Everything beyond is indirect, which is why
`massive_black_hole_mass_measurements.md` is a chapter about calibration.

## Assumptions and domain of validity

1. **Spherical, steady, non-rotating, non-magnetized** flow onto a point mass at
   rest in uniform gas. Real nuclear gas has angular momentum and forms a disk;
   Bondi is then an upper bound on supply, not a rate.
2. **No radiative feedback.** This is the assumption that fails, and its failure is
   the point of the section above.
3. **Newtonian.** `r_B / r_s = (c/c_s)^2 / 2 ~ 1e6`, so relativity is irrelevant at
   the Bondi radius and essential at the horizon; the two never overlap.
4. **`lambda = 1`.** The true eigenvalue depends on `gamma`, ranging over a factor
   of a few, and is `lambda = 1/4` for `gamma = 5/3`.
5. `c_s ~ sigma` is an empirical statement about galactic nuclei, not a theorem.

## Failure modes

1. **Using Bondi to grow a massive black hole.** Above `~1e6 M_sun` in typical
   nuclear gas the Eddington cap binds, and `M^2` growth is then fiction.
2. **Reading the finite-time divergence as physical.** It is the signature of a
   missing ingredient, not a prediction.
3. **Confusing `r_B` with `r_i`.** Same form, different speed in the denominator:
   gas sound speed against stellar velocity dispersion. They agree only because
   `c_s ~ sigma` happens to hold, and in a hot or cold nucleus they will not.
4. **Quoting `r_i ~ 30 pc` at `1e9 M_sun` from Eq. (5.25).** That value requires
   `sigma ~ 540 km/s`; at the `M-sigma` value near `275 km/s` the same formula gives
   `~110 pc`. The influence radius also has a second, inequivalent definition, the
   radius enclosing twice the black hole mass in stars, which differs by a factor of
   a few. **Always state which definition is meant.**
5. **Dropping the `rho_inf` dependence.** The quoted `2.5e2 M_sun/yr` is at one
   fiducial density; the rate is linear in `rho_inf`.
6. **Assuming `Mdot_B` sets the luminosity.** It sets the supply. The radiated
   output is `epsilon Mdot c^2` only if the flow is radiatively efficient, and at
   low rates it is not.

## Boundary of this source

`COSM` derives the transonic solution and stops at the accretion rate. It does not
treat angular momentum, disk formation, viscosity, the radiatively inefficient
solutions that apply at low `Mdot`, or the feedback that actually enforces the
Eddington limit. The `M_crit` comparison above is not in `COSM`; it is assembled
here from Eq. (5.13) and the Eddington rate in `massive_black_hole_growth.md`.

## Source

Celoria, M., Oliveri, R., Sesana, A. and Mapelli, M. (2018). "Lecture notes on
black hole binary astrophysics." arXiv:1807.11489. Sec. 5.2.1 and the opening of
Sec. 5.3, Eqs. (5.3)-(5.13) and (5.24)-(5.26). Bondi, H. (1952), MNRAS 112, 195.
