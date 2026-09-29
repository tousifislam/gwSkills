---
id: in-in-formalism-and-the-conservative-dissipative-split
title: Conservative is a prescription, not a parity, and the square of a dissipative force is even
layer: 14_scattering_amplitudes
version: 0.1.0
maturity: provisional
primary_source: arXiv:2409.05860
secondary_sources: ["arXiv:2210.05541", "arXiv:2010.01641"]
source_equations: ["2.10", "2.11", "2.16", "5.1", "5.2", "5.12", "6.19", "6.21", "7.1", "7.2", "C.31"]
requires:
  - radiation-reaction-enters-through-angular-momentum-first
  - tails-make-the-conservative-dynamics-nonlocal-at-4pm
  - amplitudes-to-classical-observables
used_by: []
checks:
  - scripts/check_in_in_split.py
---

## Purpose

`amplitudes_to_classical_observables.md` computes an expectation value with an
`S`-matrix. Radiation reaction needs the in-in (Keldysh) construction instead, because
an in-out amplitude has the wrong boundary conditions for a system that radiates: the
field in the far future is not the vacuum. The consequence that reorganised the 5PN
literature is that a term second order in the dissipative force has the parity of a
conservative one, `PRY` Eq. (5.12).

## The in-in construction

`PRY` Eq. (2.10) doubles every field and worldline, `S^c = S_1 - S_2`, and Eq. (2.11)
takes the Keldysh combinations `Phi_+ = (Phi_1 + Phi_2)/2`, `Phi_- = Phi_1 - Phi_2`. The
propagator between `h_+` and `h_-` is retarded, `PRY` Eq. (2.16), `DKLNP` Eq. (2),
and the impulse is a variation with respect to the `-` worldline followed by the physical
limit `x_- -> 0`, `x_+ -> x`, `DKLNP` Eq. (3). The doubling is required even for the
conserved quantities: `PRY` insists that `M_pm` and `L_pm` both enter, and traces one
of the earlier discrepancies to the omission of the `L_-` term, Eq. (4.4).

## Retarded is symmetric plus odd

The retarded Green's function decomposes as

```
G_ret  =  ( G_ret + G_adv ) / 2   +   ( G_ret - G_adv ) / 2
```

The first piece is even under `t -> -t` and the second odd; the square of the odd piece
is even while its product with the even piece stays odd. This is the "squares" argument.
`PRY` Sec. 5.3 and Appendix C: the leading
radiation-reaction action in the in-out formalism is imaginary, so the linear force is
purely dissipative; inserting that force into itself gives `i x i`, real, and a
conservative-like action, `PRY` Eq. (5.12). The electromagnetic demonstration,
`PRY` Eq. (C.31), finds the same acceleration from the in-in and in-out routes, with all
reactive terms cancelling at that order.

Checked in `scripts/check_in_in_split.py`: `check_retarded_is_symmetric_plus_odd`,
`check_square_of_odd_is_even`.

## What "conservative" means here

`PRY` Sec. 5: a conservative-like contribution "can be obtained by using the in-out
boundary conditions with Feynman propagators and retaining the real part of the
answer". `DKLNP` uses the same definition, `Delta p_cons = Re Delta p_F`.

This differs from time-symmetric. In frequency space, with a finite regulator, the
retarded and Feynman propagators share their principal-value part off shell, and on
shell the imaginary part of the retarded propagator is odd in `omega` while that of the
Feynman propagator is even. `PRY` Eq. (5.1) is this statement at the worldline: the
Feynman propagator carries `|omega|`, Eq. (5.2) the sign function. The difference
between the Feynman propagator and the time-symmetric average is a nonzero even spike
on shell, so the Feynman-defined conservative sector keeps something the time-symmetric propagator drops,
and `PRY` footnote 8 records when the two coincide: "the (real part of the) product of
(two) Feynman propagators yields a conservative contribution that coincides with the
product of (two) time-symmetric Green's functions."

Checked in `scripts/check_in_in_split.py`: `check_feynman_and_retarded_share_the_principal_part`,
`check_feynman_is_not_time_symmetric`.

The definition matters from 4PM on. `PRY` Sec. 7 warns that the
Feynman prescription introduces nonlocality from `O(G^5)` that cancels against the
dissipative sector in the total, and that the conservative part defined this way need
not obey the mass polynomiality of
`scattering_observables_and_the_pm_programme.md` beyond 4PM: "only total values may be
immune to different choices".

## The 4PM demonstration

`PRY` computes the `O(nu^2)` even-in-velocity 4PM angle from the failed tail, the
memory, and the radiation-reaction square, and compares with `DKLNP`. In units of
`pi nu^2 v^6`, `PRY` Eqs. (6.18) to (6.21):

| piece | total | conservative |
|---|---|---|
| potential plus tail | `-8919/1400` | `-8919/1400` |
| failed tail | `23/16` | `69/80` |
| memory | `-529/280` | `-477/560` |
| radiation reaction squared | `211/20` | `159/25` |
| sum | `1491/400` | `0` |

The total reproduces `DKLNP` Eq. (24), the term that had
disagreed with the earlier PN effective-field-theory values, and the conservative sum
vanishes as it must. `PRY` lists five sources of the earlier discrepancy: the coupling
of the locally-flat multipoles to the field, the doubling of the conserved quantities,
the nonlocal boundary terms, the principal-value identification of the conservative
part, and the radiation-reaction squares. The last had not been included before `PRY`.

Checked in `scripts/check_mass_polynomiality.py`: `check_conservative_nu_squared_vanishes_at_4pm`.

The 3PM radiative angle of `D20` Eq. (6.8) shows the parity directly: it carries one
factor of `p_infinity` times a function of `gamma`, odd under
`p_infinity -> -p_infinity`, and its square is even.

Checked in `scripts/check_in_in_split.py`: `check_dissipative_angle_is_odd_in_p_infinity`.

## Memory as a boundary term

`PRY` Sec. 4.2.2 finds the nonlocal-in-time memory effect in the soft-frequency limit
as a total time derivative in the effective action, Eq. (4.19), "a boundary term in the
action that does not explicitly contribute to the equations of motion". A total
derivative integrates to the difference of its endpoints. What it changes
is the canonical angular momentum, `PRY` Eq. (4.40), so that the total change matches
the flux, Eq. (3.30): "the loss of (canonical) angular momentum is directly associated
with Noether's charge, `r x p`, while the particle's angular momentum, `r x v`, is not
affected." The failed tail radiates no energy, Eq. (3.23), only angular momentum,
Eq. (3.25).

Checked in `scripts/check_in_in_split.py`: `check_boundary_term_is_a_total_derivative`.

## Assumptions and domain of validity

1. Non-spinning, relative dynamics, no recoil. `PRY` footnote 12 says the
   centre-of-mass motion is not included.
2. 5PN and `O(G^4)` for the demonstration. At `O(G^5)` new conservative nonlocal
   memory terms appear, `PRY` Sec. 5.1, and are not in Eq. (7.2).
3. The parity checks are about time reversal of the propagator. They say nothing
   about which parity a given physical effect has until the propagators are assigned.
4. "Conservative" is defined by the Feynman prescription throughout `14_scattering_amplitudes`, and
   the alternatives `PRY` mentions, time-symmetric constructions, give different splits.
5. The EM demonstration is Abraham-Lorentz, so the coupling structure differs from
   gravity even though the parity argument does not.

## Failure modes

1. **Equating "conservative" with "even under time reversal".** The Feynman prescription
   keeps an even on-shell piece the time-symmetric one drops.
2. **Discarding a term because it is second order in a dissipative force.** Its square
   has conservative parity and contributes to the even-in-velocity angle.
3. **Comparing a PN conservative Hamiltonian with a PM Feynman result beyond 4PM without
   saying which definition each uses.** `PRY` says only totals are safe.
4. **Dropping the `L_-` and `M_-` couplings because the charges are conserved.** Their
   absence is one of the five sources of the earlier discrepancy.
5. **Reading a memory term's absence from the equations of motion as its absence from
   the physics.** It is a boundary term and it shifts the canonical angular momentum.
6. **Expecting the failed tail to radiate energy.** It does not, at this order.

## Boundary of this source

`PRY` is a 48-page paper. This file takes the in-in setup Eqs. (2.10), (2.11), (2.16),
the conservative definition of Sec. 5 with Eqs. (5.1), (5.2), the squares argument
Eq. (5.12) and Eq. (C.31), the boundary-term statement Eq. (4.19), and the 4PM table
Eqs. (6.18) to (6.21). Not used: the explicit accelerations Eqs. (4.23), (4.24), (4.26),
(4.27), the Ward-identity analysis of Sec. 3.2 and Appendix A, the master integrals,
the tail action Eq. (6.4), and the full 5PN actions Eqs. (7.1), (7.2). `PRY` defers the
complete conservative 5PN dynamics "elsewhere". The MPM form of the memory in the
one-point function, which `PRY` says does not formally agree with theirs, is the
subject of
`skills/knowledge/14_scattering_amplitudes/amplitude_and_mpm_waveforms_agree_once_frames_match.md`
from the waveform side.

## Source

`PRY`: Porto, R. A., Riva, M. M. and Yang, Z. (2025). "Nonlinear Gravitational Radiation
Reaction: Failed Tail, Memories & Squares." *JHEP*. arXiv:2409.05860v2. Open access.
Secs. 2, 4.2.2, 4.4.2, 5, 6, 7, Appendix C.

`DKLNP`: Dlapa, C., Kälin, G., Liu, Z., Neef, J. and Porto, R. A. (2023). *Phys. Rev.
Lett.* **130**, 101401. arXiv:2210.05541v1. Open access. Eqs. (1) to (3), (24).

`D20`: Damour, T. (2020). *Phys. Rev. D* **102**, 124008. arXiv:2010.01641v1. Open
access. Eq. (6.8).
