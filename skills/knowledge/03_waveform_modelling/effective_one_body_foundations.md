---
id: effective-one-body-foundations
title: The effective-one-body map, and why it works where the PN series fails
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: buonanno-damour-1999
source_equations: ["4.22", "4.23", "4.24", "4.25", "4.26", "5.6"]
requires: [modelling-approach-domains, orbital-stability-criterion, innermost-circular-orbit]
used_by: []
checks: scripts/check_eob.py
---

## Purpose

The bridge this repository has been missing. Layer 02 ends with a post-Newtonian
series that visibly breaks near merger; layer 04 begins with a remnant already
settled into stationary Kerr. **Effective-one-body is what spans them**, and this
file is the construction it rests on.

## The idea

Map the general relativistic **two-body** problem onto a **test particle** moving
in an effective external metric. The point is that the resulting description is
**non-perturbative**: once the map is made, the dynamics is defined by a metric,
not by a truncated series, so it continues to say something where the series stops
converging.

`BD` builds the map from two requirements:

1. **Identify the action variables**, `N = N_0` and `J = J_0` [`BD` Eq. (4.1)].
   These are quantised in units of `hbar`, so the identification is natural.
2. **The linearised effective metric coincides with linearised Schwarzschild**,
   `bhat_1 = 2` [`BD` Eq. (4.22)].

## The energy map cannot be trivial

The naive rule, `E_0 = E_real - constant`, does **not** work. `BD` states it
directly: the constraint system "would admit no solution ... if we were to impose
`alpha_1 = alpha_2 = 0`. **This proves ... that one needs a non trivial energy
mapping** `E_0 = f(E_real)`."

The reason is physical. The real two-body energy levels accumulate at the total
rest mass `M c^2`; the effective ones accumulate at `m_0 c^2 ~ mu c^2`. Those
reference levels are completely different, so no constant shift can reconcile them.

With the two free parameters restored, the solution is **unique**:

```
alpha_1 = nu/2 ,   alpha_2 = 0                                [BD Eq. (4.23)]
```

giving the map

```
E_0^NR / (m_0 c^2) = (E_real^NR / (mu c^2)) [ 1 + (nu/2) E_real^NR / (mu c^2) ]
                                                              [BD Eq. (4.24)]

E_0 / (m_0 c^2) = ( E_real^2 - m_1^2 c^4 - m_2^2 c^4 ) / ( 2 m_1 m_2 c^4 )
                                                              [BD Eq. (4.25)]
```

**[verified]** that (4.24) is exactly (4.25) minus one, and that both are equivalent
to the familiar square-root form

```
E_real = M sqrt( 1 + 2 nu ( E_eff/mu - 1 ) )
```

## Why that particular map

`BD` gives two motivations and then notes they are not really independent.

**It is the natural symmetric function of the momenta.** Writing the Mandelstam
invariant `s = E_real^2`,

```
phi(s) = (s - m_1^2 - m_2^2)/(2 m_1 m_2) = - p_1 . p_2 / (m_1 m_2)
                                                              [BD Eq. (4.26)]
```

**[verified]**: in the rest frame of `m_1` this is exactly `E_2/m_2`, the energy of
the second body per unit mass. So the effective interaction is *what one particle
feels in the rest frame of the other*.

**The same map appears in quantum electrodynamics.** `BD` notes it "coincides with
the one introduced by Brézin, Itzykson and Zinn-Justin, which maps the one-body
relativistic Balmer formula onto the two-body one." The construction was not
invented for gravity.

## The effective metric

With the map fixed, the metric coefficients follow uniquely
[`BD` Eq. (5.5)]: `ahat_2 = 0`, `ahat_3 = 2 nu`, `bhat_2 = 4 - 6 nu`. In
Schwarzschild-like coordinates, with `u = G M / (c^2 R)`,

```
A(u) = 1 - 2 u + 2 nu u^3 + ...                               [BD Eq. (5.6)]
```

**This is a deformation of Schwarzschild with `nu` as the deformation parameter.**
At `nu = 0` it *is* Schwarzschild. The whole two-body problem has been packed into
one function of one variable, and the mass ratio enters as a deformation rather
than as an expansion.

That is the structural difference from post-Newtonian theory. PN expands in `v/c`
and every mass ratio gets its own series; EOB deforms a metric and the test-mass
limit is exact by construction.

## Where it pays off

Solving for the innermost stable circular orbit of `A(u)` and converting to the
gauge-invariant frequency variable `x = (G M Omega/c^3)^(2/3)`: **[verified]**

| `nu` | **EOB** `x_ISCO` | 2PN PN | 3PN PN |
|---|---|---|---|
| 0.00 | 0.16667 | 0.1667 | 0.1667 |
| 0.10 | 0.16990 | 0.1737 | 0.1885 |
| 0.20 | 0.17342 | 0.1822 | **none** |
| **0.25** | **0.17531** | 0.1871 | **none** |

**EOB returns a finite, smooth, mildly mass-ratio-dependent ISCO at every mass
ratio, including exactly where the 3PN post-Newtonian criterion reports that no
ISCO exists at all.** That failure is documented in
[[orbital-stability-criterion]]: for `nu > 0.183` the truncated 3PN criterion
finds every circular orbit stable, which is wrong.

Two further things the table shows:

- **EOB recovers the Schwarzschild value exactly at `nu = 0`.** **[verified]**
  `u_ISCO = 1/6`, by construction rather than by luck.
- **EOB's mass-ratio dependence is much milder than PN's.** At equal mass EOB moves
  the ISCO in by 5 percent from Schwarzschild where the 2PN prediction moves it 12
  percent.

### The correction is tiny, and that is the point

It is tempting to assume EOB wins because its deformation term is doing a lot of
work near merger. It is not. At the equal-mass ISCO: **[verified]**

| Term | Size relative to leading |
|---|---|
| **EOB deformation, `2 nu u^3` against `2u`** | **0.76 percent** |
| PN 2PN term, `14 nu x^2` | 10.8 percent |
| PN 3PN term, `29.78 x^3` | **16.0 percent** |

**The EOB correction is 21 times smaller than the PN term at the order that
destroys the answer**, and the coefficients differ by a factor of 60: `2 nu = 0.5`
against the 3PN stability coefficient's `29.78`.

Notice also that the PN terms are **growing** with order, 10.8 percent then 16.0
percent, which is the series telling you it has stopped converging at this
separation.

**So EOB is not better because its correction is bigger. It is better because the
correction is small and the answer is still right.** The gain is in how the
dynamics is solved, a finite function of `u` solved exactly, not in the magnitude
of any term.

## What EOB is and is not

**It is a resummation, not new information.** EOB takes the same PN results and
repackages them into a metric, so it cannot know anything the input series did not.
What it changes is the **behaviour outside the region where the series converges**:
a finite function of `u` continues to return finite answers where a truncated
polynomial goes wrong.

**It is calibrated.** Modern EOB models are tuned to numerical relativity, which is
where their strong-field accuracy actually comes from. See
[[modelling-approach-domains]]: outside the calibration region a calibrated model
extrapolates, and its quoted accuracy does not transfer.

## Assumptions and domain of validity

1. `BD` works at **2PN** and without spin. Modern models carry far more, but the
   structure above is unchanged.
2. The ISCO results are for the **conservative** dynamics; radiation reaction is
   superposed separately, `BD` Sec. VII.
3. The uniqueness of the map rests on the two requirements above. Different
   requirements give a different, equally consistent, effective problem.
4. `u = GM/(c^2 R)` is a **coordinate**, not gauge invariant. The comparison table
   uses the frequency variable `x` for exactly this reason.

## Failure modes

1. **Assuming EOB adds physics.** It resums; the information is the PN input plus
   whatever calibration was applied.
2. **Using a trivial energy shift.** `BD` proves no such map exists.
3. **Comparing an EOB `u_ISCO` with a PN `x_ISCO`.** Different variables. Convert
   to a gauge invariant first; the numbers differ by more than the effect being
   discussed.
4. **Treating `A(u) = 1 - 2u + 2 nu u^3` as final.** It is the 2PN result; higher
   orders add terms, and modern models Padé-resum it.
5. **Assuming EOB works because its deformation term is large near merger.** It is
   under 1 percent of the leading term at the equal-mass ISCO. The gain comes from
   solving a finite function exactly, not from the size of the correction.
6. **Quoting EOB strong-field accuracy without saying what it was calibrated
   against.**

## Boundary of this source

`BD` is the 1999 founding paper: 2PN, non-spinning, conservative dynamics plus a
first treatment of radiation reaction and the transition to plunge. Everything that
makes EOB a production waveform model, spin, higher multipoles, precession,
numerical-relativity calibration and the ringdown attachment, came later. Those are
the modern SEOBNR and TEOBResumS lineages.

## Source

Buonanno, A. and Damour, T. (1999). "Effective one-body approach to general
relativistic two-body dynamics." *Phys. Rev. D* **59**, 084006.
arXiv:gr-qc/9811091. Open access. Secs. IV, V, Eqs. (4.1), (4.22)-(4.26), (5.5),
(5.6). The energy map is attributed there to Brézin, Itzykson & Zinn-Justin.
