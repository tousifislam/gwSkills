---
id: teukolsky-asymptotics-and-boundary-conditions
title: Why the waveform is read off psi_4, and where superradiance comes from
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: Ezquiaga and van de Meent (2026), NBI lecture notes
source_equations: ["3.5.13", "3.5.14", "3.5.15", "3.5.16", "3.5.19", "3.5.21", "3.5.22", "3.5.23", "3.5.26", "3.5.28", "3.5.29"]
requires:
  - teukolsky-equation
  - superradiance
  - irreducible-mass-and-energy-extraction
used_by: []
checks:
  - scripts/check_teukolsky.py
---

## Purpose

The boundary conditions of the Teukolsky radial equation in `teukolsky_equation.md`
fix two results: outgoing radiation in `psi_4` falls as `1/r` while `psi_0` falls as
`r^(-5)`, so waveforms are extracted from `psi_4`; and the horizon frequency is
`k = omega - m Omega_+`, the superradiance condition in the full Kerr problem rather
than a toy potential.

## The Kerr tortoise coordinate

Transforming with `R~ = Delta^(s/2) sqrt(r^2 + a^2) R` and

```
dr_*/dr = (r^2 + a^2)/Delta
r_* = r + (M r_+ / sqrt(M^2-a^2)) log((r-r_+)/2M)
        - (M r_- / sqrt(M^2-a^2)) log((r-r_-)/2M)
```

Differentiating the printed `r_*` reproduces `(r^2+a^2)/Delta` exactly. This turns
the radial equation into `d^2 R~/dr_*^2 + U R~ = 0`, with the horizon pushed to
`r_* -> -infinity`, so both ends look like free propagation.

Checked in `scripts/check_teukolsky.py`: `check_delta_factorizes_on_the_horizons`, `check_kerr_tortoise_coordinate`.

## At infinity: an asymmetry in `s`

`U -> omega^2 + 2 i s omega / r`, and the two asymptotic solutions are asymmetric,
`EvdM` Eq. (3.5.29):

```
R  ~  A^(I+) e^(i omega r_*) / r^(2s+1)   +   A^(I-) e^(-i omega r_*) / r
```

Outgoing carries `r^(-2s-1)`, ingoing always carries `r^(-1)`. This asymmetry is why
there are two Teukolsky variables:

| | `s` | `R` outgoing | field | field outgoing |
|---|---|---|---|---|
| `psi_0` | `+2` | `r^-5` | `Phi_2 = psi_0` | `r^-5` |
| `psi_4` | `-2` | `r^+3` | `Phi_(-2) = (r - i a cos th)^4 psi_4` | `r^-1` |

Using `EvdM`'s own definitions, `psi_4 = Phi_(-2)/(r - i a cos
theta)^4`, and `r^3 / r^4 = r^(-1)`. **So `psi_4` falls as `1/r` for outgoing
radiation and `psi_0` falls as `r^(-5)`.** A `1/r` fall-off is what a wave amplitude
at a detector means.

Numerical relativity therefore extracts waveforms from `psi_4`. `psi_0` is the
variable adapted to ingoing radiation at infinity, and by the corollary in
`teukolsky_equation.md` the two carry the same information, so nothing is lost by
choosing the one with the convenient fall-off.

Checked in `scripts/check_teukolsky.py`: `check_peeling_makes_psi_four_the_waveform_variable`.

## At the horizon: superradiance falls out

Near `r -> r_+`, `EvdM` Eqs. (3.5.22), (3.5.23):

```
U -> ( k - i s kappa )^2 ,      k = omega - m Omega_+ ,
Omega_+ = a / (2 M r_+) ,       kappa = sqrt(M^2 - a^2) / (2 M r_+)
```

`Omega_+ = a/(r_+^2 + a^2)` because `r_+^2 + a^2 = 2 M r_+` identically, and
`kappa` is the **surface gravity**, `(r_+ - r_-)/(2(r_+^2+a^2))`. The solutions are
`R ~ e^(i k r_*)` and `R ~ Delta^(-s) e^(-i k r_*)`, the `Delta^(+-s/2)` arising
because `e^(+- s kappa r_*) ~ Delta^(+- s/2)` near the horizon.

The combination that appears is `k = omega - m Omega_+`, not `omega`. This is the
quantity whose sign controls amplification in `superradiance.md`, which derived it
from a Wronskian on a model equation. Here it emerges as the natural frequency of
the horizon boundary condition in the real Kerr problem: a mode with
`omega < m Omega_+` has its group velocity reversed relative to a static observer,
so what is ingoing at the horizon is outgoing in energy.

`kappa` enters as an imaginary part, so the horizon boundary condition carries the
surface gravity alongside the rotation. `kappa` is the temperature up to `2 pi`,
and it is the same quantity that makes `irreducible_mass_and_energy_
extraction.md`'s area non-decreasing.

Checked in `scripts/check_teukolsky.py`: `check_horizon_angular_velocity`, `check_surface_gravity_and_the_extremal_degeneracy`, `check_horizon_frequency_is_the_superradiant_one`, `check_delta_powers_come_from_the_surface_gravity`.

## The extremal limit is degenerate

`kappa -> 0` as `a -> M`. This is the third law of black hole mechanics appearing
in the boundary condition: at extremality the `Delta^(+-s/2)` separation between the
two horizon solutions collapses, and the asymptotic analysis above stops
distinguishing them. Numerical Teukolsky solvers degrade near `a = M` for this
reason, not because of a code defect.

## What the amplitudes mean

`A^(I+)` is the outgoing wave at future null infinity, the one a detector sees;
`A^(I-)` is incoming from past null infinity, zero for a physical ringdown;
`A^(H+-)` are the horizon analogues. Quasinormal modes are the frequencies at which
the purely-outgoing-at-infinity, purely-ingoing-at-horizon problem has a solution,
the definition in `quasinormal_mode_definition.md` stated in terms of these
coefficients: a QNM is a zero of `A^(I-)`.

## Assumptions and domain of validity

1. **`omega != 0`.** The asymptotic split degenerates at zero frequency, which is
   where the branch cut of `black_hole_response_and_late_time_tails.md` lives.
2. **Sub-extremal Kerr**, `|a| < M`. See above.
3. **Vacuum, linear, Kinnersley tetrad**, inheriting everything from
   `teukolsky_equation.md`.
4. **The `A` coefficients are "related to" wave amplitudes**, not equal to them;
   `EvdM` is careful on this point, and the conversion carries `s`-dependent factors.
5. **`r_*` is defined up to an additive constant**, so phases of the `A` coefficients
   are convention dependent while their moduli are not.

## Failure modes

1. **Extracting a waveform from `psi_0`.** It falls as `r^-5` for outgoing
   radiation, so the extracted signal is numerical noise.
2. **Using `omega` rather than `k = omega - m Omega_+` at the horizon.** Every
   rotational effect, superradiance included, lives in that shift.
3. **Assuming the ingoing and outgoing powers of `r` are the same.** They differ by
   `r^(-2s)`.
4. **Trusting a Teukolsky solver near `a = M` without checking.** `kappa -> 0`
   degenerates the boundary condition.
5. **Comparing amplitudes across codes without fixing the `r_*` constant.** Moduli
   are safe, phases are not.
6. **Applying this near `omega = 0`.** Use the branch-cut analysis instead.
7. **Reading `Delta^(-s) e^(-i k r_*)` as a growing mode.** It is the second horizon
   solution, discarded by the ingoing boundary condition.

## Boundary of this source

`EvdM` gives the asymptotics and the interpretation of the amplitudes. It does not
give the transmission and reflection coefficients explicitly, the Teukolsky-Starobinsky
identities relating `s = +2` and `s = -2` amplitudes, the energy and angular momentum
fluxes in terms of `A^(I+)` and `A^(H+)`, the Sasaki-Nakamura transformation, or the
numerical methods used to solve the radial equation in practice.

## Source

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen. Sec. 3.5.2,
Eqs. (3.5.13)-(3.5.29). Version dated 3 March 2026.
