---
id: taylor-approximants
title: The Taylor approximants, and why identical PN information gives different waveforms
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: buonanno-iyer-ochsner-pan-sathyaprakash-2009
source_equations: ["3.3", "3.4", "3.5", "3.6", "3.8", "3.10", "3.13", "3.18"]
requires: [pn-order-counting, circular-orbital-decay, chirp-mass]
used_by: [environmental-dephasing]
checks: scripts/check_taylor_approximants.py
---

## Purpose

At least six named waveform families (TaylorT1 to T4, TaylorEt, TaylorF1/F2) carry
the same post-Newtonian information and differ beyond the truncation order. At
3.5PN for `1.4 + 1.4 M_sun` from `f_low = 40 Hz`, TaylorT1 and TaylorT4 dephase by
11.9 rad.

## Where the ambiguity comes from

The adiabatic inspiral is fixed by two PN series, the centre-of-mass energy `E(v)`
and the flux `F(v)`, through energy balance:

```
dphi/dt - v^3/M = 0                                          [BIOPS Eq. (3.3a)]
dv/dt + F(v) / (M E'(v)) = 0                                 [BIOPS Eq. (3.3b)]
```

equivalently, in integral form,

```
t(v)   = t_ref + M INT_v^vref  E'(v)/F(v)  dv                [BIOPS Eq. (3.4a)]
phi(v) = phi_ref + INT_v^vref  v^3 E'(v)/F(v)  dv            [BIOPS Eq. (3.4b)]
```

`E` and `F` are each known only as truncated series. Every way of combining,
re-expanding, inverting or integrating them is equally valid to the truncation
order, and they differ beyond it. Those differences are the approximants.

## The families

| Name | Construction | Solved |
|---|---|---|
| TaylorT1 | leave `F(v)/E'(v)` as a ratio of polynomials | numerically |
| TaylorT4 | re-expand `F(v)/E'(v)` as one polynomial to consistent order | numerically |
| TaylorT2 | expand the ratio, integrate to get parametric `phi(v)`, `t(v)` | transcendental pair |
| TaylorT3 | invert `t(v)` to `v(t)`, giving explicit `phi(t)` and `F(t)` | closed form in `theta` |
| TaylorEt | reparametrize by the energy, `zeta = -2E/nu` | numerically |
| TaylorF1 / F2 | frequency domain, stationary phase; F1 keeps the ratio, F2 truncates and integrates | F2 closed form |

[`BIOPS` Secs. III A to III F] `TaylorT3` uses
`theta = [nu(t_ref - t)/(5M)]^(-1/8)`, and `F2` gives
`h~(f) = A f^(-7/6) exp(i psi(f))` [`BIOPS` Eq. (3.17)].

T1 and T4 differ only in whether the ratio is re-expanded.

## Structural differences

T1 can have a pole; T4 cannot. In `BIOPS`, using the ratio form `F/E'`, a pole is possible where `E'(v)` vanishes, "although not necessarily in the
region of interest"; using the re-expanded polynomial, none is possible
(checked with generic coefficients). The consequence `BIOPS` draws is that
"the various PN families give different estimates of the end of the orbit", so the
waveforms can terminate at different frequencies.

T3's frequency formally diverges. As `t -> t_ref`, `F` diverges, since
`F ~ theta^3` and `theta -> infinity`. The initial condition must be set by
numerically solving for `t_ref`.

In the Et parametrization T1 and T4 coincide [`BIOPS` Sec. III E]; there is no
re-expansion ambiguity in that variable.

T2 is the most expensive, because evaluating it means solving a pair of
transcendental equations [`BIOPS` Sec. III C].

Checked in `scripts/check_taylor_approximants.py`:
`check_t1_and_t4_are_perturbatively_equivalent`,
`check_t1_can_have_a_pole_and_t4_cannot`,
`check_t3_frequency_diverges_at_the_reference_time`,
`check_taylor_et_removes_the_t1_t4_distinction`.

## Time-domain and frequency-domain coefficients

Both are called "the 3.5PN phase", but the coefficients differ. Write the TaylorT2
orbital phase and the TaylorF2 Fourier phase as

```
phi(v) = phi_ref - (1/(32 nu)) SUM_k a_k v^(k-5)             [BIOPS Eq. (3.8a)]

psi(f) = 2 pi f t_c - phi_c - pi/4
         + (3/(128 nu)) SUM_k C_k v^(k-5)                    [BIOPS Eq. (3.18)]
```

Then the stationary-phase construction, `psi = 2 pi f t - 2 phi - pi/4` with
`2 pi f = 2 v^3/M`, gives an exact transfer rule:

```
C_k = 8 a_k / (8 - k)
```

Derived here, not in `BIOPS`, by symbolic derivation, and confirmed against every
printed coefficient:

| `k` | Order | TaylorT2 `a_k` | Rule gives | TaylorF2 `C_k` as printed |
|---|---|---|---|---|
| 0 | leading | `1` | `1` | `1` |
| 2 | 1PN | `3715/1008` | `3715/756` | `(20/9)(743/336) = 3715/756` |
| 2 | 1PN `nu` | `55/12` | `55/9` | `(20/9)(11/4) = 55/9` |
| 3 | 1.5PN | `-10 pi` | `-16 pi` | `-16 pi` |
| 4 | 2PN | `15293365/1016064` | `15293365/508032` | `10 x 3058673/1016064` |
| 4 | 2PN `nu` | `27145/1008` | `27145/504` | `10 x 5429/1008` |
| 4 | 2PN `nu^2` | `3085/144` | `3085/72` | `10 x 617/144` |
| 5 | 2.5PN log | `38645/672` | `38645/252` | `3 x 38645/756` |
| 5 | 2.5PN log `nu` | `-65/8` | `-65/3` | `3 x (-65/9)` |

There is no single rescaling between the two. The factor is `4/3` at 1PN and
`8/5` at 1.5PN, because it depends on `k`. Converting one series to the other by an
overall constant gets 1PN right and every higher order wrong.

The rule is singular at `k = 8`, which is 4PN. There the stationary-phase integral
produces a logarithm rather than a power, and the rule does not apply.

Checked in `scripts/check_taylor_approximants.py`: `check_transfer_rule_form`,
`check_rule_reproduces_every_printed_coefficient`,
`check_there_is_no_single_rescaling`, `check_rule_is_singular_at_four_pn`,
`check_time_and_frequency_coefficients_differ`.

## Size of the disagreement

Measured with LALSimulation at 3.5PN, non-spinning, from `f_low = 40 Hz`. For
`1.4 + 1.4 M_sun`, the inspiral lasts 25.4 s and accumulates about 10,100 radians
of gravitational-wave phase. The approximants differ by:

| Pair | Max dephasing |
|---|---|
| TaylorT1 vs TaylorT4 | 11.9 rad |
| TaylorT2 vs TaylorT4 | 5.1 rad |
| TaylorT3 vs TaylorT4 | 4.9 rad |

The T1/T4 value is nearly two gravitational-wave cycles.

As mismatches against the Advanced LIGO design curve, `f_low = 30 Hz`:

| Pair | `1.4+1.4 M_sun` | `10+10 M_sun` |
|---|---|---|
| T1 vs T2 | `3.6e-2` | `2.4e-2` |
| T1 vs T4 | `2.4e-2` | `5.2e-2` |
| T2 vs T4 | `2.7e-3` | `1.8e-2` |
| T3 vs T4 | `6.6e-3` | `7.3e-2` |

The disagreement grows with total mass, consistent with `BIOPS`'s conclusion that
the families cease to be interchangeable above a critical mass.

## Usable SNR

Applying the single-source criterion `1 - M <~ 1/SNR^2` from
[[waveform-accuracy-requirements]]:

| Case | Best-case mismatch | Usable up to SNR |
|---|---|---|
| `1.4+1.4` | `2.7e-3` | ~19 |
| `10+10` | `1.8e-2` | ~7.6 |

At 3.5PN, the choice of approximant alone exceeds the systematic-bias threshold
for any signal louder than about SNR 20, and for loud signals it is the dominant
systematic error.

Checked in `scripts/check_taylor_approximants.py`:
`check_families_dephase_by_radians`,
`check_mismatches_exceed_the_accuracy_threshold`.

## What BIOPS concludes

Below a critical total mass `M_crit`, all families at 3.5PN except TaylorT3 and
TaylorEt are equally good for detection. `M_crit ~ 12 M_sun` for Initial,
Enhanced and Advanced LIGO. On computational cost alone they recommend 3.5PN
TaylorF2 below `M_crit`, and EOB calibrated to numerical relativity above it.
[`BIOPS` abstract and Sec. I]

That recommendation is for detection. Detection and parameter estimation have
accuracy requirements orders of magnitude apart; see
[[fitting-factor-and-detection-rate]].

## Assumptions and domain of validity

1. Adiabatic inspiral, `omega-dot / omega^2 << 1`, so that flux balances the
   orbital energy averaged over a period. See [[circular-orbital-decay]].
2. Quasi-circular orbits. `BIOPS` notes eccentric binaries exist and need
   different templates.
3. Non-spinning, in the forms quoted here.
4. Inspiral only. None of these describes merger or ringdown.
5. The mass numbers above are for the LIGO band and PSD; `M_crit` is
   detector-dependent.

## Failure modes

1. **Assuming two 3.5PN waveforms agree because both are 3.5PN.** They differ by
   about 12 radians for a binary neutron star.
2. **Converting a T2 phase series into an F2 one by an overall factor.** The
   factor is `8/(8-k)` and depends on the order.
3. **Quoting "the 1PN phase coefficient" without saying which domain.**
   `3715/1008` in the time domain, `3715/756` in the frequency domain.
4. **Comparing a waveform to numerical relativity and concluding a family is
   correct.** `BIOPS` says TaylorT4's good agreement at 3.5PN is by coincidence.
5. **Assuming all families terminate at the same frequency.** T1 can hit a pole
   where `E'` vanishes; T4 cannot.
6. **Using TaylorT3 or TaylorEt for detection near or above `M_crit`.** `BIOPS`
   excludes those two.
7. **Treating the approximant choice as free when the SNR is high.** Above about
   SNR 20 it dominates the error budget.
8. **Expecting TaylorT3 to behave near `t_ref`.** Its frequency formally diverges
   there.

## Boundary of this source

`BIOPS` is a 2009 comparison at 3.5PN with the PN series and detector curves of
that time. The series are now known further, and modern analysis uses calibrated
EOB and phenomenological families rather than pure Taylor approximants; see
[[modelling-approach-domains]]. The structural points, that the families are
perturbatively equivalent and numerically different, and why, still hold.

## Source

Buonanno, A., Iyer, B. R., Ochsner, E., Pan, Y. and Sathyaprakash, B. S. (2009).
"Comparison of post-Newtonian templates for compact binary inspiral signals in
gravitational-wave detectors." *Phys. Rev. D* **80**, 084043. arXiv:0907.0700.
Open access.

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Sec. 3.4.4 and its
footnote 89, which identifies its own phasing procedure as the TaylorT2
approximant and refers to `BIOPS` for the taxonomy.

The transfer rule `C_k = 8 a_k / (8 - k)`: derived here, not in `BIOPS` or
Blanchet.
