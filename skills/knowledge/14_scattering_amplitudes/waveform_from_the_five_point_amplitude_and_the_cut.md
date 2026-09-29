---
id: waveform-from-the-five-point-amplitude-and-the-cut
title: The two-massive-particle cut is a change of frame, and the infrared divergence is a time shift
layer: 14_scattering_amplitudes
version: 0.1.0
maturity: provisional
primary_source: arXiv:2312.07452
secondary_sources: ["arXiv:2210.04696", "arXiv:2402.06361", "arXiv:2309.14925"]
source_equations: ["2.30", "2.31", "3.11", "3.14", "3.31", "3.45", "3.46", "3.50", "3.54"]
requires:
  - amplitudes-to-classical-observables
  - scattering-observables-and-the-pm-programme
used_by:
  - soft-expansion-fixes-memory-and-tails-from-momenta-alone
  - amplitude-and-mpm-waveforms-agree-once-frames-match
checks:
  - scripts/check_waveform_frame.py
---

## Purpose

`amplitudes_to_classical_observables.md` says the programme produces the waveform as an
expectation value. At one loop two new features appear: the KMOC waveform contains a
cut term outside the amplitude, `GHR1` Eq. (3.31), and the amplitude is infrared
divergent. The cut is a change of frame to the averaged momenta plus a time shift, and
the divergence is a time shift, `GHR2` Eq. (30).

## The waveform as an expectation value

`ACIK` Eq. (2.2) and `GHR1` Eqs. (3.1) to (3.4): the waveform is the expectation value
of the field operator in the out-state `S |in>`, and at leading order it is the
interference of the two-point and three-point amplitudes on the background, or in flat
space the five-point amplitude `2 -> 2 + graviton`. The physical waveform is, `GHR1`
Eq. (3.11),

```
h_munu  ~  ( 4 G / r )  INT_0^oo  e^(-i omega U)  [ W~_munu( omega n ) / sqrt( 8 pi G ) ]  domega / 2pi  +  c.c.
```

Counting in `G` depends on what is called the waveform. With
`h ~ kappa x A_5` and `A_5 ~ kappa^(3 + 2L)` at `L` loops, `h` is `O(G^2)` at tree
level, `O(G^3)` at one loop and `O(G^4)` at two loops. `GHR1`'s `W~_0` is `O(G^(3/2))`
and `BDG1` Eq. (1.3) calls the same tree-level object `O(G)` in their rescaled
`W = (c^4 / 4G) R h`. `GGHP`'s `w = h r / 4G` counts the same way as `BDG1`.
A statement "the waveform at `O(G^3)`" means one loop in `h` and two loops in `W`, and
the sources use both.

Checked in `scripts/check_waveform_frame.py`: `check_pm_counting_of_the_waveform`.

## The cut

`GHR1` Eq. (3.14): the one-loop kernel is

```
A_1  =  B_1  +  (i/2) ( s + s' )  +  (i/2) ( c_1 + c_2 )
```

with `B_1` the real part, `s`, `s'` the cuts through two massive intermediate
particles, and `c_1`, `c_2` the Compton or rescattering cuts. What arXiv:2308.02125
pointed out, and `GHR1` Eq. (3.31) implements, is that the KMOC prescription is not
"take the classical part of `A_1`": it is `W~_1 = FT[A_1 - i s']`, and the difference
`(i/2)(s - s')` has a classical piece.

That piece is a change of frame. Take the tree waveform as a function of the
incoming momentum `p`. With `pbar = p + Delta p / 2` and `Delta p = O(G)`,

```
W( pbar ) - W( p )  =  ( Delta p / 2 )  dW/dp  +  O( G^2 )
```

an `O(G^3)` term in `h`, the same order as the one-loop waveform, and half the shift by
the full impulse. `GHR1` Eqs. (3.45), (3.46) state this,
`delta W~_0 = W~_0(p~_1, p~_2; b_e; k) - W~_0(-p_1, -p_2; b_J; k) = Q_1PM d-bar W~_0 + O(G^(7/2))`,
with the eikonal variables of Eqs. (2.30), (2.31): momenta shifted by half the impulse
and the impact parameter rotated to stay orthogonal to them. `GHR1` Eq. (3.50) then
shows that the cut term is this frame change plus a term proportional to
`i omega x W~_0`, a time shift. The cut therefore rotates the frame by half the
scattering angle and moves the origin of retarded time, and does nothing else.

`BDG1` had reached the same frame from the other side: their Sec. III argues that the
comparison with the multipolar waveform works only with the "classical averaged momenta
`pbar_a = (p_a + p_a')/2`", symmetric between in and out, and their
Eq. (6.12) shows that using the incoming momenta instead produces a difference already
at Newtonian order, "a rotation by half the scattering angle" that "is NOT removable".
The cut puts the amplitude into the multipolar frame.

Checked in `scripts/check_waveform_frame.py`: `check_cut_is_a_change_of_frame`,
`check_averaged_momentum_is_symmetric_between_in_and_out`.

## The infrared divergence

The rescattering cuts carry a pole, `GHR2` Eq. (22): `(i/2) c_1 = i G m_1 omega_1 (-1/eps + log(omega_1^2 / mu^2)) A_0 + ...`,
and with `m_1 omega_1 + m_2 omega_2 = E omega` the total is `-(i / eps) G E omega A_0`.
A pole times `omega` in the exponent is a phase linear in `omega`, and multiplying a
transform by `exp(i omega T)` translates the waveform by `T` and leaves its modulus
unchanged. `GHR2` Eq. (30) absorbs it as `U -> U - G E / eps`, and
`GHR1` Eq. (3.54) adds the finite `U_0 = G E [1 + sigma(sigma^2 - 3/2)/(sigma^2 - 1)^(3/2)]`
from the cut. The divergence is an infinite, unobservable delay in the arrival time.

What is left is the tail. `GHR2` Eq. (33): `2 i G E omega log(omega / mu) A_0 + C^reg`.
`omega log omega` is not a translation, because its group delay depends on frequency,
and `G M omega ~ v^3` for a scattering
encounter with finite deflection, so the rescattering cut is the 1.5PN tail of
`skills/knowledge/02_binary_dynamics/tails_and_hereditary_integrals.md`. `GHR2` calls
the log "the hallmark of the tail effect", and its Eq. (79a) is Blanchet's tail formula
with the same `-i pi / 2` that the odd part of `B_1` supplies to all orders, Eq. (17b).

Checked in `scripts/check_waveform_frame.py`: `check_linear_phase_is_a_time_shift`,
`check_log_phase_is_not_a_time_shift`, `check_tail_phase_is_1_5pn`.

## Strong-field backgrounds

`ACIK` does the same construction with the background treated exactly: a gravitational
plane wave in Brinkmann form, Eq. (2.4), with the three-point amplitude dressed by the
background, Eqs. (4.1) to (4.4). Because the dressed momentum and the phase `V-bar` are
non-polynomial in the coupling, the first-order waveform on the background contains
every order in `G` of the flat-space expansion, Eq. (4.8), and Appendix C shows that
its weak-field limit is the flat-space Compton amplitude, Eq. (C.4). Two cautions the
paper itself gives: the higher orders recovered are only the multicollinear pieces of the
PM waveform, and the "tail" in this paper is the failure of Huygens' principle on the
background, Eqs. (4.7), (4.8), not the PN hereditary tail. The gravitational
waveform diverges as `1 / theta^2` along the wave direction, Eq. (4.10), because the
plane wave is not asymptotically flat there.

## Assumptions and domain of validity

1. Scalar, non-spinning bodies, and in `ACIK` a single scalar on a fixed
   background with no back-reaction.
2. Positive frequency only. The static `omega = 0` part of the supertranslation is
   dropped in `GHR1` and `GHR2`.
3. The frame-change statement is to `O(G^3)` in `h`. `GHR1` gives `O(G^(7/2))` for
   the remainder of Eq. (3.46).
4. Dimensional regularisation with a `D`-dimensional tree. `GHR2` Eq. (28) keeps
   `eps / eps` terms from the trace subtraction, absent in `N = 8` supergravity.
5. `ACIK`'s memory is neglected in the main text and treated for an impulsive wave
   in its Appendix B.

## Failure modes

1. **Taking the classical part of the one-loop amplitude as the waveform.** The KMOC
   prescription subtracts a cut with a classical piece.
2. **Comparing an amplitude waveform in the incoming frame with a multipolar one.** They
   differ at Newtonian order by a rotation of half the scattering angle.
3. **Treating the infrared pole as physical.** It is a time shift.
4. **Treating the remaining `omega log omega` as a time shift.** It is the tail.
5. **Reading "the `O(G^3)` waveform" without asking which normalisation.** One loop in
   `h`, two loops in `W`.
6. **Reading `ACIK`'s "tail" as the hereditary tail.** It is non-Huygens propagation on
   a plane wave.
7. **Expecting the plane-wave result to reproduce the full higher-order PM waveform.**
   Only the multicollinear parts.

## Boundary of this source

`GHR1` is a 40-page paper. This file takes its Secs. 2 and 3: the KMOC formula, the
cut, the eikonal variables and the frame statement, the divergence and the time shifts.
Its soft-expansion Secs. 4 and 5 are used in
`skills/knowledge/14_scattering_amplitudes/soft_expansion_fixes_memory_and_tails_from_momenta_alone.md`.
`ACIK` is used for the construction and the strong-field statement; its explicit
waveforms Eqs. (3.4), (4.8), (B.6) are not transcribed. The multipole decomposition and
the PN comparison are in
`amplitude_and_mpm_waveforms_agree_once_frames_match.md`. Nothing here covers spin,
tides, or two loops.

## Source

`GHR1`: Georgoudis, A., Heissenberg, C. and Russo, R. (2024). "An eikonal-inspired
approach to the gravitational scattering waveform." *JHEP* **03**, 089.
arXiv:2312.07452v2. Open access. Secs. 2, 3, Eqs. (2.30), (2.31), (3.11), (3.14),
(3.31), (3.45), (3.46), (3.50), (3.54).

`ACIK`: Adamo, T., Cristofoli, A., Ilderton, A. and Klisch, S. (2023). "All order
gravitational waveforms from scattering amplitudes." *Phys. Rev. Lett.* **131**, 011601.
arXiv:2210.04696v2. Open access. Eqs. (2.2), (2.4), (4.1) to (4.10), Appendix C.

`GHR2`: Georgoudis, A., Heissenberg, C. and Russo, R. (2024). *Phys. Rev. D*.
arXiv:2402.06361v3. Open access. Eqs. (17b), (22), (28), (30), (33), (79a).

`BDG1`: Bini, D., Damour, T. and Geralico, A. (2024). *Phys. Rev. D* **108**, 124052.
arXiv:2309.14925v3. Open access. Sec. III, Eqs. (3.4), (6.12), (6.13).
