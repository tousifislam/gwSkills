---
id: scattering-observables-and-the-pm-programme
title: Two post-Minkowskian orders per self-force order, and it follows from the masses alone
layer: 14_scattering_amplitudes
version: 0.1.0
maturity: provisional
primary_source: arXiv:2204.05194
secondary_sources: ["arXiv:2010.01641", "arXiv:2506.20665", "arXiv:2409.05860"]
source_equations: ["5.2", "5.3", "5.4"]
requires:
  - post-minkowskian-expansion
  - amplitudes-to-classical-observables
used_by:
  - test-body-scattering-angle-and-the-pm-coefficients
  - boundary-to-bound-map
checks:
  - scripts/check_mass_polynomiality.py
---

## Purpose

`skills/knowledge/02_binary_dynamics/post_minkowskian_expansion.md` says what a
post-Minkowskian order is and
`skills/knowledge/02_binary_dynamics/amplitudes_to_classical_observables.md` says how one is
computed. The programme produces the impulse, the scattering angle and the radiated
momentum, and mass polynomiality alone makes the `nPM` impulse over `m1 m2` a polynomial
in `nu` of degree `floor((n-1)/2)`: two PM orders per self-force order.

## The observables, and the counting

`SNOW` frames the programme around three quantities computed for an unbound encounter:
the impulse `Delta p_a^mu`, the change in a body's momentum from the far past to the
far future; the scattering angle, the impulse re-expressed as a deflection; and the
radiated momentum `P_rad^mu`, the momentum carried off by the field. All three are
expectation values in the sense of `KMOC`, and `SNOW` Sec. 6 defines them in words
rather than formulas: the impulse is "the change in the expectation value of the momentum
operator", the radiated momentum is the expectation value of the field's momentum.

Two conventions to fix before reading any coefficient:

**Loops.** `nPM` is `O(G^n)`, and `L` loops probes `(L+1)PM`, `SNOW` footnote 3 and
Sec. 6: the one-loop four-point amplitude is 2PM and the three-loop amplitude is 4PM.

**Expansion parameter.** It is `G E / b`, not `G M / b`, once the two bodies are of
comparable mass. `D20` Eq. (5.6):

```
G E / b  =  G M h / b  =  p_infinity / j ,     h = E / M = sqrt( 1 + 2 nu ( gamma - 1 ) )
```

This follows exactly from `J = P b` and `P = m1 m2 p_infinity / E`, so the expansions
in `1/b` and in `1/j` are the same series, and `h` is where the mass ratio enters.

## The rule: floor((n-1)/2)

At order `G^n` the impulse is `G^n / b^n` times a polynomial in the masses of degree
`n + 1`, symmetric under exchange, with every monomial containing both `m1` and `m2`.
This is the only input, the mass polynomiality `SNOW` Sec. 5 traces to
"Lorentz invariance and dimensional analysis". Divide by `m1 m2`, write the masses in
terms of `M` and `nu`, and

```
Delta p^(nPM) / ( m1 m2 )  is a polynomial in nu of degree floor( (n-1)/2 )
```

for `n = 1` to `7`, from the general symmetric polynomial with
`m1 = M(1+d)/2`, `m2 = M(1-d)/2`, `d^2 = 1 - 4 nu`. Exchange symmetry removes the odd
powers of `d` and so halves the count; without the symmetry the degree would be `n - 1`.

| PM order | degree in `nu` | fixed by |
|---|---|---|
| 1PM, 2PM | `0` | the test-body limit |
| 3PM, 4PM | `1` | first-order self-force |
| 5PM, 6PM | `2` | second-order self-force |

`SNOW` states the same rule as "the `n`-loop scattering amplitude contains contributions
of the form `G^(n+1) (m1/m2)^floor(n/2)`", which is this table with `n` counting loops.
`D20` Eq. (6.7) states it for the angle: "`h^2 chi_3` is a linear function of `nu`", and
`h^2 = 1 + 2 nu (gamma - 1)` is itself linear in `nu`, so the rule
for the angle in terms of `j` is the same rule with the powers of `h` supplying the
conversion.

Checked in `scripts/check_mass_polynomiality.py`: `check_degree_rule`,
`check_symmetry_is_what_removes_half_the_orders`, `check_two_orders_per_self_force_order`,
`check_test_body_limit_is_the_nu_zero_term`, `check_damour_h_scaling_is_the_same_statement`.

The title of `DKLP5` reads "Fifth Post-Minkowskian and First Self-Force Orders" for this
reason: 5PM is the first order at which first-order self-force data cannot fix
everything, so a 5PM result can be complete at 1SF and open at 2SF, which is what
`DKLP5` delivers.

## What the rule constrains, and what it does not

The rule is a statement about the conservative sector, the one defined by the
Feynman prescription of
`skills/knowledge/14_scattering_amplitudes/in_in_formalism_and_the_conservative_dissipative_split.md`.
`PRY` makes this concrete at 4PM. The `O(nu^2)` coefficients of the even-in-velocity
angle, in units of `pi nu^2 v^6`, are (`PRY` Eqs. (6.5), (6.20)):

| contribution | conservative | total |
|---|---|---|
| potential plus tail | `-8919/1400` | `-8919/1400` |
| failed tail | `69/80` | `23/16` |
| memory | `-477/560` | `-529/280` |
| radiation reaction squared | `159/25` | `211/20` |
| sum | `0` | `1491/400` |

Both sums hold as exact rationals. The conservative `nu^2` vanishes, as a degree-one
polynomial in `nu` at 4PM requires. The total does not, and `PRY` traces every part of
the `1491/400` to radiation: the same number is the `v^3` coefficient of the
perpendicular radiated momentum in `DKLNP` Eq. (10). The rule holds for the
Feynman-defined conservative angle and fails for the total angle, so a comparison that
mixes the two finds a spurious violation.

Checked in `scripts/check_mass_polynomiality.py`: `check_conservative_nu_squared_vanishes_at_4pm`.

## The state of the art, as of the sources

| sector | reached | source in this layer |
|---|---|---|
| conservative, non-spinning | 4PM complete; 5PM at 1SF | `DKLP4`, `DKLP5` |
| radiation reaction, non-spinning | 4PM complete, including hereditary terms | `DKLNP` |
| radiated energy and momentum | 4PM | `DKLNP` Eqs. (8) to (10) |
| waveform, generic frequency | one loop, `O(G^3)` in `h`, agreeing with MPM to 3PN | `GHR2` |
| waveform, soft limit | universal terms to all orders; `omega log omega` at one loop | `ADV`, `GHR1` |
| nonlinear memory | leading order, exact in velocity | `GGHP` |

`SNOW`'s own table stopped at 4PM conservative with "assumptions that require further
investigation", and its Fig. 2 places the detector requirement at "up to `O(G^7)` and/or
`O(v^12)`". Every row above postdates it.

## Assumptions and domain of validity

1. Mass polynomiality is an input, not derived here. `SNOW` attributes it to
   Lorentz invariance and dimensional analysis; only its consequence is derived here.
2. The degree rule is for the impulse, or for the angle rescaled by `h^(n-1)`. The
   unrescaled angle in `j` carries extra `nu` dependence through `h`.
3. Conservative sector only. Radiative contributions violate the rule, and `PRY`'s
   table is the demonstration.
4. Non-spinning point particles. Spin and finite size add mass structures of their
   own.
5. `nPM` counts powers of `G` at fixed `b` and `gamma`. Re-expanding in the
   Newtonian deflection `G M / (b v^2)` reorders everything.

## Failure modes

1. **Reading "5PM" as "complete at 5PM".** It is complete at 1SF and open at 2SF, and
   the title says so.
2. **Expecting 2PM to carry mass-ratio information beyond the test body.** It does not,
   once the single factor of `1/h` is accounted for.
3. **Testing mass polynomiality on the total scattering angle.** The radiative `nu^2`
   term at 4PM is `1491/400` and is not a violation.
4. **Expanding in `G M / b` with `E` and `M` confused.** The natural parameter is
   `G E / b = p_infinity / j`.
5. **Counting loops as PM orders.** One loop is 2PM.
6. **Taking `SNOW`'s state-of-the-art table as current.** It is a 2022 snapshot and
   every sector has moved.

## Boundary of this source

`SNOW` is a 28-page white paper with six numbered equations and no explicit PM
coefficient. This file takes its framing, its counting conventions, and its statement of
the mass rule; the coefficients come from `D20` and the 2024 and 2025 papers in
`references/sources.md`. Not used: the eikonal exponentiation `SNOW` Eq. (5.2), the amplitude-action
relation Eq. (5.3), the impetus formula Eq. (5.4), the spin and tidal sectors, and the
discussion of integration technology. The test-body coefficients themselves are in
`skills/knowledge/14_scattering_amplitudes/test_body_scattering_angle_and_the_pm_coefficients.md`.

## Source

`SNOW`: Buonanno, A., Khalil, M., O'Connell, D., Roiban, R., Solon, M. P. and Zeng, M.
(2022). "Snowmass White Paper: Gravitational Waves and Scattering Amplitudes."
arXiv:2204.05194v1. Open access. Secs. 3, 4, 5, 6, footnote 3.

`D20`: Damour, T. (2020). "Radiative contribution to classical gravitational scattering
at the third order in G." *Phys. Rev. D* **102**, 124008. arXiv:2010.01641v1. Open
access. Eqs. (5.6), (6.7).

`DKLP5`: Dlapa, C., Kälin, G., Liu, Z. and Porto, R. A. (2025). "Local-in-Time
Conservative Binary Dynamics at Fifth Post-Minkowskian and First Self-Force Orders."
arXiv:2506.20665v1. Open access.

`PRY`: Porto, R. A., Riva, M. M. and Yang, Z. (2025). "Nonlinear Gravitational Radiation
Reaction: Failed Tail, Memories & Squares." *JHEP*. arXiv:2409.05860v2. Open access.
Eqs. (6.5), (6.18) to (6.21).
