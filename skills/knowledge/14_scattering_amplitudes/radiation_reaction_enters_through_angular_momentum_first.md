---
id: radiation-reaction-enters-through-angular-momentum-first
title: A straight line has a second derivative but no third, so angular momentum is lost at G^2 and energy at G^3
layer: 14_scattering_amplitudes
version: 0.1.0
maturity: provisional
primary_source: arXiv:2210.05541
secondary_sources: ["arXiv:2010.01641", "arXiv:2402.06361"]
source_equations: ["3", "4", "8", "9", "10", "19", "20", "24"]
requires:
  - scattering-observables-and-the-pm-programme
  - quadrupole-luminosity
used_by:
  - in-in-formalism-and-the-conservative-dissipative-split
  - tails-make-the-conservative-dynamics-nonlocal-at-4pm
checks:
  - scripts/check_radiated_energy_and_angular_momentum.py
---

## Purpose

`skills/knowledge/02_binary_dynamics/quadrupole_luminosity.md` gives the fluxes of energy
and angular momentum. In a scattering encounter angular momentum is lost at `G^2`,
`Delta J = (16/5) G^2 mu^2 M v^2 / b`, and energy only at `G^3`, so radiation reaction
first enters the scattering angle at 3PM through `J_rad`, `D20` Eq. (5.2).

## Two derived numbers

Along the straight line `x = (b, v t, 0)` deflected at first order in `G`, the third
derivative of the quadrupole of the unperturbed line vanishes, because `x_i x_j` is
quadratic in `t`, while the second derivative does not. Integrating the
Einstein fluxes along the deflected line, with `Q'''` at `O(G)` and `Q''` at `O(G^0)`:

```
Delta E  =  ( 37 pi / 15 )  G^3 mu^2 M^2 v / b^3               [verified]
Delta J  =  ( 16 / 5 )      G^2 mu^2 M   v^2 / b                [verified]
```

Energy loss starts at `G^3` and angular-momentum loss at `G^2`. The first is the
leading term of the 3PM radiated energy, and `GHR2` Eq. (57) prints it in the same
normalisation, `E_rad / (m nu^2) = (G^3 m^3 / b^3) pi p_infinity (37/15 + ...)`. The second
is the low-velocity limit of `D20` Eqs. (4.6) to (4.9), which give it exactly in
velocity:

```
J_rad / J  =  2 ( 2 gamma^2 - 1 ) / sqrt( gamma^2 - 1 )  x  ( G^2 m1 m2 / b^2 )  x  I(v)

I(v)  =  -16/3  +  2 / v^2  +  2 ( 3 v^2 - 1 ) / v^3  artanh( v )
```

Expanding, `I(v) = (8/5) v^2 + O(v^4)`, and inserting it with `J = mu b v` reproduces
`16/5` exactly. `D20` calls `I(v)` "positive", and it is the `O(G^2)` angular-momentum
loss that has no energy counterpart.

Checked in `scripts/check_radiated_energy_and_angular_momentum.py`:
`check_straight_line_has_no_third_derivative`, `check_radiated_energy_is_37_pi_over_15`,
`check_radiated_angular_momentum_is_16_over_5`, `check_against_damour_exact_in_velocity`.

## Why the ordering matters

The radiative correction to the scattering angle follows from linear response, `D20`
Eq. (5.1):

```
chi_rad( E, J )  =  - (1/2) ( d chi_cons / d E ) E_rad  -  (1/2) ( d chi_cons / d J ) J_rad
```

With `chi_cons` starting at `G / J` and `E_rad` one order higher in `G` than `J_rad`,
the leading radiative angle is

```
chi_rad  =  + (1/2) chi_LO  J_rad / J  =  O( G^3 )
```

`D20` Eq. (5.2), and setting `E_rad = 0` changes nothing at this order. Radiation
reaction enters the scattering angle at 3PM through the angular momentum radiated at
2PM. A calculation that keeps the energy loss and drops the angular-momentum loss misses
the leading radiative angle entirely.

Checked in `scripts/check_radiated_energy_and_angular_momentum.py`:
`check_linear_response_picks_angular_momentum_first`,
`check_energy_loss_would_enter_one_order_later`.

This ordering is also why `D20` could cure the high-energy divergence of the conservative 3PM
angle: the radiative piece is odd in `p_infinity` and its logarithm has the opposite
sign.

## The 4PM completion

`DKLNP` extends this to `O(G^4)` for the total impulse, "including linear, nonlinear,
and hereditary radiation-reaction effects". Their decomposition, Eqs. (19), (20):

```
chi^(4)  =  chi^(4)_cons  +  chi^(4)_1rad  +  chi^(4)_2rad
```

with "1rad" one on-shell radiation mode, instantaneous and odd under time reversal, and
"2rad" two on-shell modes, the hereditary and nonlinear pieces. The radiated energy at
4PM, `DKLNP` Eq. (9), starts as

```
b^4 Delta E^(4PM) / ( G^4 M^5 nu^2 )  =  1568 / ( 45 v )  +  ...
```

growing as `1/v` at low velocity. At fixed `b` and small `v` the expansion parameter is the Newtonian deflection `G M / (b v^2)`, and the 4PM
term beats the 3PM one exactly when the deflection is not small. `GHR2` Eq. (57) prints
the same `1568/45` from the one-loop waveform, an independent route.

The radiated momentum, `DKLNP` Eq. (10), acquires at 4PM a component along the
impact parameter, coefficient `1491/400` at `v^3`: "the emergence of a total recoil
along the perpendicular direction". The same rational is the `O(nu^2 v^6)` term of the
4PM angle in Eq. (24), the term that disagreed with the earlier PN literature and that
`PRY` later accounted for; see
`skills/knowledge/14_scattering_amplitudes/in_in_formalism_and_the_conservative_dissipative_split.md`.

## Assumptions and domain of validity

1. The derived numbers are leading order in `v` and use the Newtonian quadrupole
   fluxes. `D20` and `DKLNP` are exact in velocity.
2. The angular-momentum result uses the static `Q''` of the unperturbed line, which
   makes `Delta J` lower order than `Delta E`.
3. Linear response is first order in the radiative corrections. `D20` footnote 4
   notes the formula "has a general validity" as a first-order statement.
4. Non-spinning point particles, no absorption. `DKLNP` says so explicitly.
5. `Delta J` is the loss of the mechanical angular momentum of the binary. Where it
   goes, radiation or the static field, is a separate question `D20` discusses.

## Failure modes

1. **Assuming radiation reaction first appears where energy is first radiated.** It
   appears one order earlier, through angular momentum.
2. **Dropping `J_rad` because "the leading loss is energy".** At `O(G^3)` in the angle,
   `E_rad` contributes nothing.
3. **Reading the `1/v` growth of the 4PM radiated energy as a divergence.** It is the
   PM series reorganising into the deflection angle.
4. **Expecting the radiated momentum to point along the motion only.** At 4PM it has
   a component along `b`.
5. **Treating "1rad" and "2rad" as dissipative versus conservative.** `DKLNP` footnote 1
   says the 2rad terms cannot be separated into "second order in linear radiation
   reaction" and "truly nonlinear"; the split is by radiation modes, not by parity.
6. **Comparing the 4PM angle's `nu^2 v^6` term with a PN calculation that lacks the
   radiative squares.** It will disagree, and did.

## Boundary of this source

`DKLNP` is a six-page letter with a supplement carrying sixty-eight polynomials `h_i`
and the full 4PM impulse; none of that is transcribed here, and the ancillary file is
the authority. This file takes the decomposition Eqs. (19), (20), the leading terms of
Eqs. (9), (10), and Eq. (24)'s `1491/400`. The in-in machinery that produced them is in
`in_in_formalism_and_the_conservative_dissipative_split.md`. `D20` supplies the exact-in-velocity `Delta J` and the linear-response
formula. The radiated energy's role in the tail logarithm is in the nonlocal file.

## Source

`DKLNP`: Dlapa, C., Kälin, G., Liu, Z., Neef, J. and Porto, R. A. (2023). "Radiation
Reaction and Gravitational Waves at Fourth Post-Minkowskian Order." *Phys. Rev. Lett.*
**130**, 101401. arXiv:2210.05541v1. Open access. Eqs. (3), (4), (8) to (10), (19),
(20), (24), footnote 1.

`D20`: Damour, T. (2020). "Radiative contribution to classical gravitational scattering
at the third order in G." *Phys. Rev. D* **102**, 124008. arXiv:2010.01641v1. Open
access. Eqs. (4.6) to (4.9), (5.1), (5.2), (6.8).

`GHR2`: Georgoudis, A., Heissenberg, C. and Russo, R. (2024). *Phys. Rev. D*.
arXiv:2402.06361v3. Open access. Eq. (57).

`B`: Blanchet, L. (2014). *Living Rev. Rel.* **17**, 2. arXiv:1310.1528. Eqs. (5), (6),
for the fluxes.
