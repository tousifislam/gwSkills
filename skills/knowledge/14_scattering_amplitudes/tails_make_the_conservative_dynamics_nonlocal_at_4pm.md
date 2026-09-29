---
id: tails-make-the-conservative-dynamics-nonlocal-at-4pm
title: The coefficient of every tail logarithm is the energy flux one order down in G
layer: 14_scattering_amplitudes
version: 0.1.0
maturity: provisional
primary_source: arXiv:2403.04853
secondary_sources: ["arXiv:2506.20665", "arXiv:2210.05541", "arXiv:1310.1528"]
source_equations: ["1", "2", "6", "9", "10", "13", "15", "18"]
requires:
  - boundary-to-bound-map
  - radiation-reaction-enters-through-angular-momentum-first
  - tails-and-hereditary-integrals
  - post-adiabatic-hereditary-integrals
used_by:
  - in-in-formalism-and-the-conservative-dissipative-split
checks:
  - scripts/check_nonlocal_tail.py
---

## Purpose

`skills/knowledge/02_binary_dynamics/tails_and_hereditary_integrals.md` records that the
tail is an integral over the whole past, and
`skills/knowledge/02_binary_dynamics/post_adiabatic_hereditary_integrals.md` that it
enters the conservative dynamics at 4PN. For the scattering programme this means that
at 4PM the conservative Hamiltonian stops being a function of the instantaneous state, the boundary-to-bound map of
`skills/knowledge/14_scattering_amplitudes/boundary_to_bound_map.md` stops working on
the whole angle, and the cure is a split whose logarithm has coefficient `2 G M` times
the 3PM energy flux.

## Why it is G^4, and why it is 4PN

The tail is the interaction of the outgoing radiation with the binary's own mass. Its
contribution to the action is `G M` times a radiated energy, and the radiated energy
starts at `G^3` by
`skills/knowledge/14_scattering_amplitudes/radiation_reaction_enters_through_angular_momentum_first.md`.
By `1 + 3 = 4`, the first nonlocal-in-time term in the conservative dynamics is 4PM.
In the PN counting it is the 1.5PN tail factor `G M omega / c^3` times the 2.5PN
radiation reaction, `3/2 + 5/2 = 4`, and `4PM` starts at 3PN, so the term sits at `v^2`
relative within 4PM. The two countings agree.

Checked in `scripts/check_nonlocal_tail.py`: `check_first_nonlocal_order_is_g4_and_4pn`.

## The nonlocal term, and what fixes its logarithm

`DKLP4` Eq. (1) writes the nonlocal part of the radial action as

```
S_r^(nloc)  =  - ( G E / 2 pi )  INT domega/(2pi)  ( dE / domega )  log( 4 omega^2 e^(2 gamma_E) / mu^2 )
```

a weighted integral of the emitted spectrum, with the scale `mu` cancelling against
the local part. `DKLP5` Eq. (1) is the same with `mu = 1 / (G M)` and the source
spectrum. In the time domain this is Blanchet's partie-finie integral, and the structure
is derivable from that definition.

Write the tail Hamiltonian as `-(G^2 M / 5) Q'''_ij(t) Pf_s INT dtau / |tau| Q'''_ij(t + tau)`,
`B` Sec. 3.4.2. The partie finie depends on its scale `s`, and for a
Gaussian and for a Lorentzian

```
s  d/ds  Pf_s INT dtau / |tau|  f(tau)   =   - 2 f(0)
```

The scale dependence of the tail Hamiltonian is therefore `(2 G^2 M / 5) Q''' Q'''`,
which is

```
2 G M  x  F_N ,       F_N = ( G / 5 ) Q''' Q'''  the Einstein flux
```

The coefficient of the logarithm in the 4PM Hamiltonian is `2 G M` times the 3PM
energy flux. `DKLP4` Eqs. (13), (15) are this statement in their variables:
`c_4^log(nloc) / r^4 = -3 G (Gamma / nu) dE/dt|_3PM` and `f_4^log(nloc) = -8 Gamma nu chi_2eps`,
with `chi_2eps` the function of `gamma` in their Eq. (6) that is also the coefficient of
`log((gamma+1)/2)` in the 3PM radiated energy. The same relation lets `DKLP5` write
down the "SF-exact logarithmic-dependent part of the full 5PM bound Hamiltonian" from
the 4PM flux of `DKLNP`, Eqs. (10), (11): the log at `O(G^n)` needs only the flux at
`O(G^(n-1))`. `DKLP5` states the mechanism as an optical theorem together with a
cancellation between an ultraviolet `log b` and an infrared one in dimensional
regularisation.

Checked in `scripts/check_nonlocal_tail.py`: `check_scale_derivative_is_minus_twice_the_value_at_zero`,
`check_log_coefficient_is_the_flux`.

## What breaks, and the repair

A bound orbit has a discrete spectrum, a scattering orbit does not. For a periodic
source the partie-finie integral collapses:
`Pf_s INT dtau/|tau| cos(a tau) = -2 (gamma_E + log(a s))` exactly, and for two
harmonics the orbit average of the tail term is a sum over harmonics,
`sum_n (n Omega)^6 (A_n^2 / 2)(-2)(gamma_E + log(n Omega s))`, with no cross term. The
nonlocal term of an elliptic orbit is a function of the orbital constants expanded in
its harmonics, which is what `DKLP4` and `DKLP5` mean by "elliptic-like motion" and a
"small-eccentricity expansion": their `c_i(nloc)` are polynomials in `p^2` at fixed
order in `e`, Eqs. (22) to (25).

Checked in `scripts/check_nonlocal_tail.py`: `check_periodic_orbit_collapses_to_logarithms`,
`check_harmonics_add_without_cross_terms`.

For a scattering orbit there are no harmonics, the spectrum `dE/domega` is
continuous, and the continuation `j -> -j` of
`boundary_to_bound_map.md` has nothing to act on; this is the failure `SNOW` names.

The repair, `DKLP4` Eq. (9) and `DKLP5` Eq. (7): compute the nonlocal angle from Eq. (1)
with the `O(G^3)` spectrum, subtract it,

```
chi_loc^(4)  =  chi_tot,cons^(4)  -  chi_nloc^(4) ,       chi_loc^(4) log  =  - chi_nloc^(4) log
```

an exact additive split with the logarithm cancelling in the total, and continue only
the local part. The local 4PM Hamiltonian, `DKLP4` Eq. (12), is
then "valid for generic orbits"; the nonlocal part is reinstated for bound orbits from
the PN side, to 6PN and `e^8` in `DKLP4` Eq. (19), and to 6PN at 1SF in `DKLP5` Eq. (14).

Checked in `scripts/check_nonlocal_tail.py`: `check_nonlocal_part_is_not_the_whole_4pn_tail`.

## The cost of the split

`DKLP4`'s abstract records it: "Unlike the total result, the integration problem
involves two scales, velocity and mass ratio, and features multiple polylogarithms,
complete elliptic and iterated elliptic integrals, notably in the mass ratio." The
total 4PM angle has power-law mass dependence and the split does not. `DKLP4` Eq. (8)
writes the nonlocal coefficients as `h_i^(0) + sqrt(1 - 4 nu) h_i^(1) + Delta h_i(gamma, nu)`,
with `Delta h_i` nonzero in exactly three places, and warns that the non-algebraic mass
dependence "transitions into the local part". A local Hamiltonian built this way is therefore
not polynomial in `nu` even where the total is, and
`scattering_observables_and_the_pm_programme.md`'s rule applies to the total, not the
pieces.

## Assumptions and domain of validity

1. "Nonlocal" here means the `W_1` tail term only. `DKLP4` says the `W_2` piece of
   the PN literature is local and gauge dependent and is not moved.
2. The 2rad radiation-reaction terms of `DKLNP` stay on the dissipative side
   (`DKLP4` footnote 1), and `DKLP5` footnote 1 removes the 2rad region from the
   spectrum in Eq. (1) to avoid double counting.
3. The flux in Eq. (1) is the source flux, odd in velocity, per `DKLP5`.
4. The Pf scale derivative is derived for the quadrupole tail; higher multipoles add
   their own tails with their own constants, `B` Sec. 3.4.2.
5. The harmonic collapse is for strictly periodic motion. A precessing or inspiralling
   orbit is periodic only adiabatically.

## Failure modes

1. **Continuing the whole 4PM angle to bound orbits.** The tail piece does not continue,
   and the result is wrong from 4PN.
2. **Treating the 4PM logarithm as an independent coefficient.** It is `2 G M` times the
   3PM flux, and a value that is not is a transcription error.
3. **Expecting the local 4PM Hamiltonian to be polynomial in `nu`.** The split moves
   elliptic functions of the mass ratio into it.
4. **Using the nonlocal bound coefficients outside their eccentricity expansion.** They
   are `e^8` truncations of a harmonic sum.
5. **Reading `DKLP5`'s SF-exact logarithm as an SF-exact Hamiltonian.** Only the log
   part is exact in the mass ratio; the rest is 1SF.
6. **Confusing the scale `mu` with a physical frequency.** It cancels between the local
   and nonlocal parts and its choice `1 / (G M)` is a convention.

## Boundary of this source

`DKLP4` and `DKLP5` are five-page letters with supplements; their master integrals,
polylogarithm alphabets, Calabi-Yau structure and the sixty-odd polynomials `h_i` of
`DKLP5` Eq. (16) are not used, and the ancillary files are the authority for any
coefficient. This file takes Eq. (1), the split Eqs. (9), (7), the log relations
Eqs. (13), (15), (10), and the bound Hamiltonians Eqs. (18), (12) as structure. The
derivations are of the Pf identity, the harmonic collapse and the order counting, from
`B`'s definition. Tails of tails, which enter at 5.5PN and `G^5`, are not covered.

## Source

`DKLP4`: Dlapa, C., Kälin, G., Liu, Z. and Porto, R. A. (2024). "Local-in-time
Conservative Binary Dynamics at Fourth Post-Minkowskian Order." *Phys. Rev. Lett.*
**132**, 221401. arXiv:2403.04853v2. Open access. Eqs. (1), (2), (6), (8), (9),
(12), (13), (15), (18), (19), footnote 1. The v2 comment records that the ancillary
files were corrected to match Eqs. (2) and (7).

`DKLP5`: Dlapa, C., Kälin, G., Liu, Z. and Porto, R. A. (2025). "Local-in-Time
Conservative Binary Dynamics at Fifth Post-Minkowskian and First Self-Force Orders."
arXiv:2506.20665v1. Open access. Eqs. (1), (7), (10), (11), (12), (14), footnote 1.

`DKLNP`: Dlapa, C., Kälin, G., Liu, Z., Neef, J. and Porto, R. A. (2023). *Phys. Rev.
Lett.* **130**, 101401. arXiv:2210.05541v1. Open access. For the 4PM flux.

`B`: Blanchet, L. (2014). *Living Rev. Rel.* **17**, 2. arXiv:1310.1528. Sec. 3.4.2, for
the partie-finie tail Hamiltonian.
