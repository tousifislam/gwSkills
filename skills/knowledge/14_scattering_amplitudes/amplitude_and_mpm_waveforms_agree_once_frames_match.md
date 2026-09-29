---
id: amplitude-and-mpm-waveforms-agree-once-frames-match
title: A 2.5PN disagreement between two correct waveforms was a frame, a clock and a supertranslation
layer: 14_scattering_amplitudes
version: 0.1.0
maturity: provisional
primary_source: arXiv:2402.06361
secondary_sources: ["arXiv:2309.14925", "arXiv:2312.07452", "arXiv:2407.02076"]
source_equations: ["26", "28", "33", "50", "52", "57", "61", "63", "64", "66"]
requires:
  - waveform-from-the-five-point-amplitude-and-the-cut
  - soft-expansion-fixes-memory-and-tails-from-momenta-alone
  - multipolar-post-minkowskian-construction
  - quadrupole-luminosity
used_by: []
checks:
  - scripts/check_bremsstrahlung_multipoles.py
---

## Purpose

Two formalisms compute the waveform of a gravitational scattering: the amplitude route
of `waveform_from_the_five_point_amplitude_and_the_cut.md` and the multipolar
post-Minkowskian route of
`skills/knowledge/02_binary_dynamics/multipolar_post_minkowskian_construction.md`. In
2023 they disagreed at 2.5PN; in 2024, after matching the frame, the clock and the BMS
supertranslation, they agreed to 3PN. The common object is the Newtonian bremsstrahlung
quadrupole in `K_0(u)`, `K_1(u)` of `u = omega b / p_infinity`, `GHR2` Eq. (50).

## The object: Bessel functions of one variable

The leading waveform of a scattering is the Newtonian quadrupole of the deflected
straight line, Fourier transformed. `GHR2` Eq. (26) names the variable that does not
scale in the PN limit, `u = omega b / p_infinity`, and Eq. (50) prints the answer in the
centre-of-mass frame with `1` along `b` and `2` along the motion:

```
U_11  ~  K_0(u) + 3 u K_1(u)
U_12  ~  3 i ( u K_0(u) + K_1(u) )
U_22  ~  - ( 2 K_0(u) + 3 u K_1(u) )
U_33  ~  K_0(u)
```

up to a common prefactor. Transforming the derived `Q'''` of the deflected line
numerically reproduces the three ratios to the `33` component at `u = 0.5`, `1`, `2`, to
one part in a million, and rescaling `v` and `omega` together leaves them unchanged.
`BDG1` Eq. (6.8) is the same function on the equatorial plane. The transform identity
behind it, `GHR2` Eq. (66),
`INT e^(i omega t) dt / [1 + (p t / b)^2]^alpha = 2^(3/2 - alpha) sqrt(pi) u^(alpha - 1/2) K_(alpha - 1/2)(u) (b/p) / Gamma(alpha)`,
is checked at two orders and two frequencies.

The `12` component carries the memory pole: `u K_0 + K_1 -> 1/u` while `K_0` is only
logarithmic. The velocity kick is along `b` and the velocity along the motion, so the
product carries the `1/omega`.

The one-loop odd kernel is the tree times a number. `GHR2` Eq. (17a):
`B_1O^(i) = -[sigma(sigma^2 - 3/2)/(sigma^2 - 1)^(3/2)] pi G E omega A_0`. At low
velocity the bracket is `-1/(2 v^3)`, so the multiplier is
`pi G m u / (2 b v^2)`, `GHR2` Eq. (52) and `BDG1` Eq. (6.10). `BDG1` checked this
"real Newtonian amplification factor" on the MPM side up to `l = 7`. It is Newtonian
order, because `G m / (b v^2)` is the deflection angle.

Checked in `scripts/check_bremsstrahlung_multipoles.py`: `check_component_ratios_match_the_bessel_form`,
`check_u_is_the_pn_invariant_variable`, `check_transform_identity`,
`check_memory_pole_sits_in_the_12_component`, `check_one_loop_odd_kernel_low_velocity`.

## The disagreement

`BDG1` compared the one-loop amplitude waveform with the MPM one and found agreement at
Newtonian, 1PN and 1.5PN order, the last being the leading tail with the scale
identification `log(2 b_0 mu_IR) + gamma_E = 1/2`, Eq. (8.8), and then a residual at
`O(G^2 / c^5)` in their `W`, parametrised by fifteen coefficients, Eqs. (8.11) to (8.13),
of which the ones linear in `nu` were the surprise: a difference in the 1PN correction
to the quadrupole tail, visible in the probe limit. In the soft expansion the residual
was an `omega log omega` term, Eq. (9.14). The v3 of `BDG1` corrected Eqs. (8.11) to
(8.13) and (9.14), and the corrected (9.14) agrees with `GHR1` Eq. (5.25).

## The resolution, in three parts

**The frame.** `BDG1` Sec. III had already found that the comparison needs the averaged
momenta `pbar_a`. `GHR1` derived that the KMOC cut supplies exactly that frame,
`waveform_from_the_five_point_amplitude_and_the_cut.md`.

**The clock.** The `O(nu)` mismatch in the soft limit is a time shift, `GHR1` Eqs. (5.17),
(5.18): `U -> U + 2 G m p_infinity^2`. That is allowed because the `omega log omega`
coefficient is not universal, `soft_expansion_fixes_memory_and_tails_from_momenta_alone.md`.

**The supertranslation.** The `O(nu^2)` mismatch is a change of BMS frame, `GHR1`
Eqs. (5.22) to (5.24): the amplitude lives in the "canonical" frame where the shear
vanishes in the far past, the PN literature in the "intrinsic" frame where the shear has
an `O(G)` constant fixed by the incoming velocities. The map is
`U -> U - T(n)`, `T(n) = 2 G (m_1 alpha_1 log alpha_1 + m_2 alpha_2 log alpha_2)`, and
`GHR2` Eq. (61) implements it at generic frequency by doubling one term of the
rescattering remainder: "multiplying the first term on the right-hand side of (34) by
two". The `O(G)` static term the PN waveform carries and the amplitude does not is
this constant shear.

With those, and with the infrared subtraction done using the `D`-dimensional tree so
that `eps / eps` terms survive, `GHR2` Eq. (28), the comparison closes: `GHR2` finds the
tree, the odd and even one-loop kernels agreeing with MPM to their third subleading PN
order, and the rescattering remainder `C^reg` agreeing for every multipole to 2.5PN,
Eq. (63), with the amplitude side reaching 3PN. `GHR2` Sec. VI: no remaining
disagreement. `GHR2` calls the 2.5PN quadrupole "an extremely nontrivial test of both
formalisms".

## Two things each side learned

`GHR2` records them. All the integer-PN `K_0`, `K_1` terms at one loop are the tree
times the factor in Eq. (17a), which is "surprising for MPM", where they arise from
the quasi-Keplerian expansion. The tail formula fixes the `O(nu)` half-integer terms
as the tree times a harmonic number, `GHR2` Eqs. (79a), (81), `kappa_2 = 11/12`,
`kappa_3 = 97/60`, `kappa_4 = 59/30`, which is "surprising for amplitudes".

And the radiated energy and momentum computed from the multipoles, `GHR2` Eqs. (57),
(64), reproduce the 3PM and 4PM losses of `DKLNP`: the `37/15` of
`radiation_reaction_enters_through_angular_momentum_first.md`, the same number in both
normalisations, the `1568/45`, and the `1491/400` along `b`, which `GHR2` identifies as
"pure tail", the interference of the tree with the rescattering remainder.

Checked in `scripts/check_bremsstrahlung_multipoles.py`: `check_radiated_energy_leading_term`.

## The 4PM multipolar waveform

`BDG2` pushes the MPM side to the next order, `O(G^4)` in `h`, at fractional 2PN.
Their Eq. (1.9) lists what each multipole needs: `U_2` to `G^3 (eta^0 + eta^2 + eta^3 + eta^4)`,
down to `V_5` and `U_6` at `G^3 eta^0`. The new ingredient is the `O(1 / e_t^3)` term of
the quasi-Keplerian expansion, which generates master integrals beyond `K_0`, `K_1` and
`e^(-u)`: integrals with `arctan`, `arcsinh` and `arcsinh^2` over `(1 + T^2)^alpha`,
satisfying inhomogeneous Bessel equations with Bessel sources, `BDG2` Eqs. (4.26) to
(4.29), expressible as Meijer G functions, Eqs. (A14), (A20). The 1.5PN piece is the
tail factor times the 2PM waveform, Eq. (3.3), and the low-frequency expansion matches
the soft theorems at `eta^0`, `eta^2`, `eta^4`, Eq. (6.2). There is no two-loop
amplitude to compare with yet, and `BDG2` positions itself as the benchmark for one.
`BDG2` Appendix D also gives the `O(G^3)` energy spectrum in the rest frame of one body
to thirtieth order in velocity, whose leading row is the Newtonian quadrupole spectrum
and whose integral is `(37 pi / 15) v + (2393 pi / 840) v^3 + ...`, Eq. (D15).

## Assumptions and domain of validity

1. Scalar, non-spinning bodies, positive frequencies, no static term.
2. The derived transform is the Newtonian quadrupole of the `O(G)`-deflected line;
   ratios only, so the prefactor conventions of the sources are not tested.
3. `GHR2`'s agreement is to 2.5PN for `C^reg` and 3PN on the amplitude side, with
   the MPM side sampled for the other kernels.
4. `BDG1` is compared only on the even-in-`phi` sector, multipoles `2+`, `3-`, `4+`.
5. `BDG2` is fractional 2PN, so radiation reaction and cubic terms at 2.5PN are
   outside it.

## Failure modes

1. **Reading the 2023 disagreement as an error in either formalism.** It was a frame, a
   clock and a supertranslation.
2. **Comparing waveforms in different BMS frames.** The `O(G)` static shear differs and
   the `omega log omega` terms with it.
3. **Subtracting the infrared pole with the four-dimensional tree.** The `eps / eps`
   terms are finite and needed.
4. **Using `BDG1` v1 or v2 for Eqs. (8.11) to (8.13) or (9.14).** They were corrected
   in v3.
5. **Expecting the one-loop `K_0`, `K_1` terms to carry new information.** They are the
   tree times a known factor.
6. **Expecting the 4PM waveform to be Bessel functions.** It needs three new master
   integrals.
7. **Reading `u` as a physical frequency.** It is `omega b / p_infinity`, and it is the
   variable in which the PN limit is taken.

## Boundary of this source

`GHR2` is a 17-page paper with two ancillary files that carry every multipole; this
file takes Eqs. (17a), (26), (28), (33), (50), (52), (57), (61), (63), (64), (66), (79a),
(81) and the Sec. VI verdict. The explicit 1PN, 2PN and 2.5PN multipoles Eqs. (51), (53),
(55), (56), (62), (63) are not transcribed. `BDG1` is used for the frame argument, the
list of four sources of the 2.5PN difference, the version history, and Eq. (6.8);
`BDG2` for the structure of the 4PM waveform and Eq. (D15). The soft-limit reconciliation
itself is `GHR1` Sec. 5 and is cited through the soft file. Nothing here covers spin,
tides, bound orbits, or the two-loop amplitude.

## Source

`GHR2`: Georgoudis, A., Heissenberg, C. and Russo, R. (2024). "Post-Newtonian Multipoles
from the Next-to-Leading Post-Minkowskian Gravitational Waveform." *Phys. Rev. D*.
arXiv:2402.06361v3. Open access. Eqs. (17a), (26), (28), (33), (50), (52), (57),
(61), (63), (64), (66), (79a), (81), Sec. VI.

`BDG1`: Bini, D., Damour, T. and Geralico, A. (2024). "Comparing One-loop Gravitational
Bremsstrahlung Amplitudes to the Multipolar-Post-Minkowskian Waveform." *Phys. Rev. D*
**108**, 124052. arXiv:2309.14925v3. Open access. Secs. III, VI, VIII, IX,
Eqs. (6.8), (6.10), (8.8), (8.11) to (8.13), (9.14). Use v3.

`GHR1`: Georgoudis, A., Heissenberg, C. and Russo, R. (2024). *JHEP* **03**, 089.
arXiv:2312.07452v2. Open access. Eqs. (5.17), (5.18), (5.22) to (5.25).

`BDG2`: Bini, D., Damour, T. and Geralico, A. (2024). "Gravitational Bremsstrahlung
Waveform at the fourth Post-Minkowskian order and the second Post-Newtonian level."
arXiv:2407.02076v1. Open access. Eqs. (1.9), (3.3), (4.26) to (4.29), (6.2), (D15),
Appendices A, D.
