---
id: post-adiabatic-hereditary-integrals
title: Evaluating the tail integrals, and when the adiabatic approximation fails
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["459", "460", "461"]
requires: [tails-and-hereditary-integrals, circular-orbital-decay]
used_by: [circular-orbit-energy-and-flux]
checks: scripts/check_spin_contributions.py
---

## Purpose

The tail of [[tails-and-hereditary-integrals]] integrates over the source's entire
past. Evaluating it with constant orbital elements suffices for a 3.5PN waveform;
at 4PN the first post-adiabatic correction, of relative order
`xi = Omegadot / Omega^2 = O(1/c^5)` [`B` Eq. (460)], is required.

## The problem

`B` states it directly: to compute the tail integrals "one needs to specify the
orbit's behaviour of the compact binary system in the remote past, as the effect is
not localized in time, but integrates over the whole past history of the
source."

For quasi-circular orbits the integrals reduce to

```
I_{a,n}(U) = INT_0^inf dtau  x(U - tau)^a  exp(-i n phi(U - tau))  ln(tau / tau_0)
                                                              [B Eq. (459)]
```

with `U` the current time, `n` a non-zero integer, `a` any power (`a = 5` for the
leading tail), and `tau_0` equal to `2 r_0/c` or `2 b_0/c`, the same conventional
constants that appear in [[tails-and-hereditary-integrals]].

## The adiabatic approximation, and where it breaks

The adiabatic shortcut treats the orbital elements `r` and `Omega` as constant
while integrating over the past. `B` records that this is sufficient up to 3.5PN
precision in the moments, and fails at relative 2.5PN precision:

```
tail enters the moments at        1.5PN
first post-adiabatic correction    2.5PN relative
                                  -------
affects the moments at             4.0PN
```

The adiabatic approximation therefore suffices for a 3.5PN waveform and not for a
4PN one. A code that computes tails adiabatically and is correct at 3.5PN is wrong
at 4PN, with the error in the flux and in the `(2,2)` mode
(`check_post_adiabatic_correction_lands_at_four_pn`).

`B` notes that only the dominant 1.5PN tail needs the post-adiabatic
treatment at 4PN; the other hereditary integrals, such as those in the
tails-of-memory, can still be computed in the adiabatic limit.

## The adiabatic parameter

The expansion parameter is

```
xi(U) = Omegadot(U) / Omega^2(U)  =  O(1/c^5)                 [B Eq. (460)]
```

From energy balance at leading order,

```
xi = (96/5) nu x^(5/2)
```

which is `x^(5/2)`, that is 2.5PN, as `B` states.

Up to a factor, this is the adiabaticity ratio of [[circular-orbital-decay]]: since
`Omega ~ a^(-3/2)`,

```
xi = (3/2) * ( |adot| / a ) / Omega                           **[verified]**
```

The ratio that file uses to say "the inspiral is adiabatic" also controls whether
the tail integrals may be evaluated adiabatically.

Numerically, with `nu = 1/4`: `xi = 4.8e-5` at `a = 100 M`, `1.5e-2` at `a = 10 M`,
`5.4e-2` near the innermost stable circular orbit.

Checked in `scripts/check_spin_contributions.py`: `check_adiabatic_parameter_is_two_and_a_half_pn`,
`check_adiabatic_parameter_matches_the_layer_two_ratio`,
`check_adiabaticity_is_not_small_near_the_isco`.

## Why it is an asymptotic series and not a Taylor series

The integrand of Eq. (459) contains a fast oscillating exponential, which `B`
exploits: the integral "is derivable in the form of an
asymptotic series which is nothing but the post-adiabatic approximation."

The change of variable is

```
phi(U) - phi(U - tau) = lambda / xi(U)                        [B Eq. (461)]
```

which works because the phase difference between now and the past scales as the
inverse of the radiation-reaction scale, `O(c^5)`.

The series is asymptotic, not convergent: adding post-adiabatic orders improves the
result only up to a point. `B` takes only the first correction, which is all 4PN
requires.

## Failure modes

1. **Evaluating tails adiabatically in a 4PN calculation.** Correct at 3.5PN, wrong at 4PN, and no warning is raised.
2. **Assuming the post-adiabatic series converges.** It is asymptotic.
3. **Applying the post-adiabatic treatment to every hereditary integral.** At 4PN only the dominant 1.5PN tail needs it.
4. **Truncating the past history.** The integral runs to `-infinity`; convergence comes from the `tau^-3` falloff established in [[tails-and-hereditary-integrals]], not from truncation.
5. **Treating `tau_0` as physical.** It is `2r_0/c` or `2b_0/c`, conventional, and trades against the logarithm.
6. **Assuming adiabaticity because the inspiral is slow.** `xi` reaches `5e-2` near the ISCO, which is not small at 4PN precision.
7. **Using this for eccentric or precessing orbits.** Eq. (459) is derived for quasi-circular orbits.

## Boundary of this source

`B` Sec. 3.4.2 carries the derivation and the explicit asymptotic expansion. The
corresponding treatment for eccentric orbits, where the past history is far richer,
is out of scope.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Sec. 3.4.2,
Eqs. (459)-(461). The method is attributed there to Blanchet & Schäfer (1993) and
Arun et al. (2004).
