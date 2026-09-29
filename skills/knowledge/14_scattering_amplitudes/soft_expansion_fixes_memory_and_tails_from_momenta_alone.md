---
id: soft-expansion-fixes-memory-and-tails-from-momenta-alone
title: The late-time tail of any collision is fixed by the asymptotic momenta, and the 1/u^2 term is not
layer: 14_scattering_amplitudes
version: 0.1.0
maturity: provisional
primary_source: arXiv:2408.08851
secondary_sources: ["arXiv:2402.06533", "arXiv:2312.07452", "arXiv:2506.20733"]
source_equations: ["2.7", "2.8", "2.9", "2.11", "2.13", "2.14", "2.17"]
requires:
  - waveform-from-the-five-point-amplitude-and-the-cut
  - nonlinear-memory
  - tails-and-hereditary-integrals
used_by:
  - amplitude-and-mpm-waveforms-agree-once-frames-match
checks:
  - scripts/check_soft_expansion.py
---

## Purpose

`skills/knowledge/02_binary_dynamics/nonlinear_memory.md` and
`tails_and_hereditary_integrals.md` describe memory and tails as features of a
post-Newtonian waveform. More strongly, for any process in which objects come in from
infinity and go out to infinity, the constant, the `1/u` and the `log u / u^2` terms of
the late-time waveform are fixed by the incoming and outgoing momenta alone, `SEN`
Eq. (2.7). Universality stops at the `1/u^2` (`omega log omega`) term.

## The dictionary between frequency and time

`SEN` Eq. (2.7), at large positive retarded time `u`:

```
e  =  A  +  B / u  +  F  log u / u^2  +  O( 1 / u^2 )
```

and at large negative `u`, `C / u + G log|u| / u^2`. In frequency space, `SEN` Eq. (2.17):

```
e~( omega )  =  i A / ( omega + i eps )  -  B log( omega + i eps )  +  C log( omega - i eps )
               +  ( i / 2 ) F omega log^2( omega + i eps )  -  ( i / 2 ) G omega log^2( omega - i eps )  +  ...
```

Every entry of that dictionary is derived here from the integrals: a
step in `u` transforms to `i / omega`; `INT_1^oo cos(omega u) / u du = -Ci(omega) = -gamma_E - log omega + O(omega^2)`;
`INT_1^oo sin(omega u) / u^2 du = sin omega - omega Ci(omega) = omega (1 - gamma_E - log omega) + ...`;
and `INT_1^oo sin(omega u) log u / u^2 du = omega [ (1/2) log^2 omega + ... ]`, with the
one half extracted by a second difference in `log omega`. Thus `1/omega` is memory,
`log omega` is a `1/u` tail, `omega log^2 omega` is `log u / u^2`, and `omega log omega`
is `1/u^2`. `SEN`'s footnote 4 gives the general rule, `omega^(k-1) log^k omega` for
`u^(-k) log^(k-1) u`.

Checked in `scripts/check_soft_expansion.py`: `check_step_gives_a_pole`,
`check_one_over_u_gives_log_omega`, `check_one_over_u_squared_gives_omega_log_omega`,
`check_log_u_over_u_squared_gives_half_omega_log_squared`.

## What is universal

`SEN` remark 1: `A`, `B`, `C`, `F`, `G` "depend only on in/out momenta". `A` is
Weinberg's factor, `SEN` Eq. (2.8),

```
A^munu  =  ( 2 G / R )  [  sum_out p^mu p^nu / ( n . p )  -  sum_in p'^mu p'^nu / ( n . p' )  ]
```

Contracting `sum_a eta_a p_a^mu p_a^nu / (p_a . k)` with `k_mu` gives
`sum_a eta_a p_a^nu = 0` by momentum conservation alone, so the factor is gauge
invariant. It starts at first order in the impulse, so the memory of a scattering is
`O(G^2)` in `h`. With `k = omega (1, n)` the residue `omega S^ij` is
`sum eta p^i p^j / (E - p . n)`, Thorne's memory formula with no `omega` left in it.

Checked in `scripts/check_soft_expansion.py`: `check_weinberg_factor_is_gauge_invariant`,
`check_memory_is_linear_in_the_impulse`, `check_residue_is_thornes_memory`.

`B` and `F` involve pair sums over the outgoing particles with the factor
`p_a . p_b (3/2 m_a^2 m_b^2 - (p_a . p_b)^2) / [(p_a . p_b)^2 - m_a^2 m_b^2]^(3/2)`, `SEN`
Eqs. (2.9), (2.11): the late-time tail is the Coulomb drag of each outgoing body on
the others' radiation, and it is late-time because the outgoing particles produce it; `C` and `G` are the same with the incoming ones. `ADV` Eq. (5.8) derives the same
ladder from the eikonal: the soft factors act on `e^(2 i delta)`, and the logarithms of
`omega` pair with the logarithm of `b` in the eikonal phase to give `log(omega b)`, so
that the `1/omega`, `log omega` and `omega log^2 omega` terms are universal at every
PM order once the impulse is known, `ADV` Eqs. (5.16), (5.17). `GHR1` Eqs. (4.10) to
(4.12) confirm each from the explicit one-loop waveform, and their Eq. (4.12) is the
statement `W^[omega log^2] = 2 i G E omega W_0^[log omega] log omega`: the double
logarithm at one loop is the tail phase acting on the tree logarithm.

## Where universality stops

`omega log omega` is the first non-universal term. `GHR1` Sec. 4.3 and `ADV`'s
abstract agree: it has a universal part, fixed by the soft operators and computed in
`ADV` Eqs. (6.8) to (6.13), and a remainder that "needs the full one-loop computation".
In the time domain this is `SEN` remark 4: the coefficient of `1/u^2` "is NOT
universal", and it shifts under `u -> u + const` by an amount proportional to `B`. A
time-origin convention is therefore part of what the non-universal term encodes, which is why
`amplitude_and_mpm_waveforms_agree_once_frames_match.md` needs a time shift.

## Two consequences

**Merger.** A binary black hole merger has memory and no late-time tail. `SEN` remark 7: for a
bound binary the incoming state is one object, so `C = G = 0`, and with a single
massive outgoing object, after moving the radiation out of the sums by Eqs. (2.13),
(2.14), `B = F = 0`. The memory `A` survives because the radiated energy enters it and
cannot be removed. Ejecta make `B` and `F` nonzero, so the tail distinguishes a merger
with ejecta from one without.

**Nonlinear memory.** It is two orders down. `GGHP` Eq. (4) splits the Weinberg sum into
the massive bodies, `f`, and the emitted gravitons, `delta F = INT dk rho(k) k^mu k^nu / (k . n)`:
the soft gravitons emitted by the hard gravitons. With the linear
memory at `G x Delta p ~ G^2` and the radiated energy at `G^3`, the nonlinear memory is
`G^4` in `h`, two orders above the linear one. `GGHP` counts in `w = h r / 4G` and says
"`O(G^3)`", the same statement. Their result, Eq. (23), is exact in velocity,
`delta F^lm = (G^3 pi^2 m_1^2 m_2^2 / b^3 (sigma^2 - 1)^(3/2)) i^l N_2^lm F^lm(sigma)`,
with `F^lm` a combination of a polynomial, a `log((sigma+1)/2)` and an
`arccosh sigma / sqrt(sigma^2 - 1)`, and it is checked against the velocity-expanded
PN multipoles to `O(v^19)`. With it, `GGHP` claim the non-analytic-in-frequency part
of the `O(G^3)` multipolar waveform complete: the linear memory from the impulses,
the logarithms from the soft theorems, and now the nonlinear memory pole.

Checked in `scripts/check_soft_expansion.py`: `check_nonlinear_memory_is_one_order_higher`.

## Assumptions and domain of validity

1. Four dimensions, neutral objects, gravity the only long-range force. `SEN`
   Sec. 1; charged bodies add terms, Sec. 5.
2. Only the `1/R` part of the field, and only the leading non-analytic terms;
   `u^(-k-1) log^k u` for `k >= 2` is a conjecture, `SEN` Sec. 5.2.
3. The soft-theorem derivation needs an infrared cutoff at `omega` and a separate
   phase; `SEN` Sec. 3 lists both as weak points and Sec. 4 gives the classical
   derivation that has neither.
4. The Fourier checks are for the profiles `theta(u)`, `1/u`, `1/u^2`, `log u / u^2`
   on `u > 1`. The coefficients' values are the sources' and are not derived here.
5. `GGHP` is at leading order in `G` for the nonlinear memory, `l = 2` to `5`, in
   the rest frame of body 1.

## Failure modes

1. **Reading a time-domain `1/u^2` coefficient as physical without a time-origin
   convention.** It shifts with the origin.
2. **Expecting a late-time `1/u` tail from a binary black hole merger.** One massive
   outgoing object gives none; the tail is a signature of ejecta.
3. **Assuming the nonlinear memory is the same order as the linear one.** Two orders
   higher in `h`.
4. **Reading `GGHP`'s "`O(G^3)`" and `GHR1`'s "`O(G^3)`" as the same order.** One is in
   `w`, the other in `h`; the memory pole they discuss is two loops in `h`.
5. **Treating the `omega log omega` term as universal because the terms around it
   are.** Only its `ADV` part is.
6. **Dropping the massless outgoing states from `A`.** They are the nonlinear memory
   and cannot be removed; from `B` and `F` they can.

## Boundary of this source

`SEN` is a 27-page review. This file takes Eqs. (2.7) to (2.17) as structure and
remarks 1, 4, 5, 7; the explicit coefficients `B`, `C`, `F`, `G` with their pair sums
are cited, not transcribed, and the spin extension Eq. (5.1) and the all-order
conjecture Eqs. (5.11) to (5.13) are not used. `ADV` is used for the eikonal ladder
and the universality statements; its explicit 2PM expressions Eqs. (6.6) to (6.11) are
not. `GHR1` Secs. 4 and 5 are used for the one-loop confirmation. `GGHP` is used for
the definition and order of the nonlinear memory; its `f^lm` polynomials, Table I and
Eqs. (49) to (56), are in the ancillary file and not here. The comparison of all this
with the multipolar waveform is in `amplitude_and_mpm_waveforms_agree_once_frames_match.md`.

## Source

`SEN`: Sen, A. (2025). "Gravitational Wave Tails from Soft Theorem: A Short Review."
arXiv:2408.08851v2. Open access. Sec. 2, Eqs. (2.7) to (2.17), remarks 1 to 9,
footnote 4.

`ADV`: Alessio, F. and Di Vecchia, P. (2024). "2PM waveform from loop corrected soft
theorems." arXiv:2402.06533v2. Open access. Eqs. (2.4), (2.8), (5.8), (5.16) to
(5.18), Sec. 6.

`GHR1`: Georgoudis, A., Heissenberg, C. and Russo, R. (2024). *JHEP* **03**, 089.
arXiv:2312.07452v2. Open access. Secs. 4, 5, Eqs. (4.1), (4.10) to (4.12).

`GGHP`: Georgoudis, A., Gonçalves, V., Heissenberg, C. and Parra-Martinez, J. (2025).
"Nonlinear Gravitational Memory in the Post-Minkowskian Expansion." arXiv:2506.20733v1.
Open access. Eqs. (1) to (7), (14), (23), (24).
