---
id: superradiance
title: Superradiance, and why it needs rotation and dissipation but not a horizon
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: arXiv:2511.14841
source_equations: ["2.9.116", "2.9.117", "2.9.118", "2.9.119", "2.9.130", "2.9.133"]
requires:
  - irreducible-mass-and-energy-extraction
  - kerr-qnm-spectrum
used_by: []
checks:
  - scripts/check_superradiance.py
---

## Purpose

A wave scattering off a rotating absorber is amplified when `omega < m Omega_H`,
with excess proportional to the transmitted flux `|A_T|^2`. Superradiance requires
rotation and dissipation, not a horizon. `irreducible_mass_and_energy_extraction.md`
extracts energy from a spinning black hole with particles; waves are the
observationally relevant version, since a wave need not be aimed into the ergoregion
by hand.

## The condition, from a conserved Wronskian

A scalar on Kerr separates, and the radial equation takes the standard form, `CG`
Eq. (2.9.116),

```
d^2 psi / dr_*^2  +  [ (omega - m varpi)^2 - V ] psi = 0
```

with `varpi -> Omega_H` at the horizon and `V -> 0` at both ends. The boundary
conditions are purely ingoing at the horizon and a superposition at infinity:

```
psi -> A_T e^(-i(omega - m Omega_H) r_*)                 r_* -> -infinity
psi -> A_in e^(-i omega r_*) + A_out e^(i omega r_*)     r_* -> +infinity
```

Because `V` is real, `psi*` also solves the equation, so the Wronskian is constant.
Evaluating it at both ends, the cross terms cancel:

```
2 i omega ( |A_in|^2 - |A_out|^2 )  =  2 i ( omega - m Omega_H ) |A_T|^2

=>   |A_in|^2 - |A_out|^2  =  ( (omega - m Omega_H) / omega ) |A_T|^2
```

`|A_out| > |A_in|` exactly when `omega < m Omega_H`. The excess is

```
Z  =  |A_out|^2/|A_in|^2 - 1  =  ( (m Omega_H - omega)/omega ) |A_T|^2/|A_in|^2
```

The amplification is carried by `|A_T|^2`, the transmitted flux: the wave is
amplified in proportion to how much of it goes down the hole. Superradiance
requires absorption; a perfectly reflecting body does not amplify.

Checked in `scripts/check_superradiance.py`: `check_wronskian_at_infinity`, `check_wronskian_at_the_horizon`, `check_superradiance_condition`, `check_amplification_needs_transmission`.

## The thermodynamic argument for any rotating absorber

`CG` Sec. 2.9.2 gives the general version. Take any axisymmetric body rotating
rigidly at `Omega`, with entropy, rest mass and temperature, and enough internal
degrees of freedom to absorb. A wave of frequency `omega` and azimuthal number `m`
carries angular momentum at `m/omega` times its energy rate, so absorbing a fraction
`Z_m` gives, `CG` Eqs. (2.9.117), (2.9.118),

```
Edot = Z_m P_m domega        Jdot = (m/omega) Z_m P_m domega
dE_0 = dE ( 1 - m Omega / omega )
```

and the entropy increase is `CG` Eq. (2.9.119),

```
Sdot = ( (omega - m Omega) / (omega T) ) Z_m P_m domega  >=  0
```

The second law therefore demands `(omega - m Omega) Z_m > 0`. For
`omega < m Omega` this forces `Z_m < 0`: the body must give up energy, as a
consequence of the second law.

Three ingredients are required, and a horizon is not among them:

| Required | Why |
|---|---|
| Rotation | supplies `m Omega`, the reference frequency |
| Dissipation | something must absorb; `|A_T|^2` is the handle |
| A frequency below `m Omega` | the superradiant band |

A spinning conducting cylinder amplifies waves. A black hole adds that the
"absorber" is a horizon, a perfect one, and that the ergoregion makes
negative-energy states available, the particle-language version in
`irreducible_mass_and_energy_extraction.md`.

Checked in `scripts/check_superradiance.py`: `check_second_law_forces_amplification`.

## How large can the amplification be

`CG` solves a toy model exactly. For `X'' + (omega - V_0/(1+e^x))^2 X = 0`,
hypergeometric methods give `CG` Eq. (2.9.130),

```
A = [ cosh(2 pi V_0) - cosh(2 pi (V_0 - 2 omega)) ]
    / [ cos(pi sqrt(1 - 4 V_0^2)) + cosh(2 pi (V_0 - 2 omega)) ]
```

Both statements `CG` makes about it hold, and one can be sharpened:

1. **At `omega = V_0/2` and small `V_0`, `A -> 1/V_0^2`**, an exact limit,
   `A V_0^2 -> 1`. Low frequency does not mean weak amplification.
2. **As `V_0 -> infinity`, `A -> tanh(2 pi omega)`.** Derived here, not in `CG`.
   The residual falls as `1/V_0`, uniformly in frequency. The limit is `0.996`
   already at `omega = 0.5`, so `CG`'s "asymptotes to 100% from above, unless
   `omega = 0`" holds for `omega >~ 0.5`, and the `tanh` gives how the `omega = 0`
   exception switches on.

The large-coupling WKB analysis, via parabolic cylinder functions, gives
`A = 100%` exactly, `CG` Eq. (2.9.133), which `CG` calls one of its main results and
offers as support for a conjectured universal bound.

The same closed form gives `A ~ 1/V_0^2`, which is unbounded as `V_0 -> 0`, far
above 100%: `A = 401` at `V_0 = 0.05`. `CG` calls the bound a conjecture rather than
a result, and the toy model does not support it outside the large-coupling regime
where the WKB analysis applies.

Checked in `scripts/check_superradiance.py`: `check_low_frequency_amplification_is_large`, `check_large_coupling_limit_is_tanh`.

## Assumptions and domain of validity

1. **A scalar field on Kerr.** `CG` notes that electromagnetic and gravitational
   perturbations reduce to the same form, but via the Teukolsky formalism it does
   not develop.
2. **Real potential `V`.** This makes the Wronskian constant, and it is the entire
   proof.
3. **Stationary, axisymmetric background.** The thermodynamic argument needs both,
   so that frequency and azimuthal number are unchanged by the scattering.
4. **Spontaneous emission neglected.** The thermodynamic argument assumes no thermal
   emission by the body, which for a black hole means ignoring Hawking radiation.
5. **Toy model.** Eq. (2.9.130) is for a specific potential, and the `100%` result
   is a large-coupling limit, not a theorem.

## Failure modes

1. **Calling superradiance a horizon effect.** It needs rotation and dissipation;
   horizonless rotating bodies amplify, and are generically unstable because of it.
2. **Expecting amplification from a perfectly reflecting rotating body.** The
   excess is proportional to `|A_T|^2`; no transmission, no amplification.
3. **Using `omega < m Omega_H` with `m = 0`.** Axisymmetric modes never superradiate,
   since the band is empty.
4. **Assuming low frequency means small amplification.** The toy model gives
   `1/V_0^2` in that corner.
5. **Quoting `100%` as a bound.** It is the large-coupling limit and an explicitly
   labelled conjecture, and the closed form exceeds it elsewhere.
6. **Confusing the superradiant condition with the ergoregion boundary.** The
   ergoregion makes negative-energy states available; the frequency condition
   selects amplified modes.
7. **Ignoring that amplification extracts angular momentum.** The hole spins down,
   so the band `omega < m Omega_H` shrinks as the process runs, and the process
   shuts off.

Checked in `scripts/check_superradiance.py`: `check_spin_down_closes_the_band`.

## Boundary of this source

`CG` derives the condition and the thermodynamic argument, and gives one exactly
solvable model. It does not treat the Teukolsky formalism it points to, the
superradiant instability of massive fields that turns amplification into a bound
state and a black hole bomb, ergoregion instabilities of horizonless objects,
Hawking radiation as the quantum counterpart, or the observational constraints on
ultralight bosons that superradiance provides. The WKB calculation is stated to be
previously unpublished.

## Source

Cardoso, V., Biswas, S. and Sarkar, S. (2025). "The Physics of Black Holes and
Their Environments: Consequences for Gravitational Wave Science."
arXiv:2511.14841. Open access. Sec. 2.9, Eqs. (2.9.111)-(2.9.133).
