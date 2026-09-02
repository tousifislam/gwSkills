---
id: orbital-stability-criterion
title: The gauge-invariant stability criterion, and where it breaks
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["407", "408", "417", "418", "419", "420", "421", "422", "423"]
requires: [innermost-circular-orbit, circular-orbit-energy-and-flux]
used_by: []
checks: scripts/check_energy_and_flux.py
---

## Purpose

Give the ISCO a definition based on **dynamical stability** rather than an energy
minimum, in a form that does not depend on coordinates, and then show that at 3PN
it produces a result that cannot be right.

## The criterion

Perturbing a circular orbit and demanding the perturbation frequency be real gives
a stability condition `Chat_0 > 0`. `B` derives it twice, once by perturbing the
harmonic-coordinate equations of motion [`B` Eqs. (402)-(408)] and once by
perturbing the ADM-coordinate Hamiltonian [`B` Eqs. (409)-(418)].

**The two expressions look completely different.** The harmonic one, Eq. (408),
contains a logarithm `ln(r_0/r_0')`; the ADM one, Eq. (418), contains none. They
are reconciled by the 3PN coordinate transformation

```
R_0 = r_0 { 1 + gamma_0^2 (-1/4 - 29nu/8) + gamma_0^3 [...] }   [B Eq. (419)]
```

and `B` notes that **the difference between `R_0` and `r_0` starts at 2PN**. This
is the cleanest worked example in the review of what gauge dependence looks like in
practice: same physics, two unrecognisable formulas, one coordinate change.

## The gauge-invariant form

Rescaling by the frequency variable, `C_0 = (x_0^2/(Gm)^2) Chat_0`, gives the
criterion in invariant form [`B` Eq. (420), Blanchet and Iyer 2003]:

```
C_0 = 1 - 6 x_0 + 14 nu x_0^2
      + [ (397/2 - 123 pi^2/16) nu - 14 nu^2 ] x_0^3 + O(x_0^4)   > 0
```

## Three results, in increasing order of alarm

**1PN: the ISCO is at `x = 1/6` for every mass ratio.** **[verified]** The `1 - 6x`
truncation gives `x = 1/6` with no `nu` in it at all, exactly the Schwarzschild
test-particle value. `B` remarks on this directly: "One could have expected that
some deviations of the order of `nu` already occur at the 1PN order, but it turns
out that only from the 2PN order does one find the occurrence of some
non-Schwarzschildean corrections."

**2PN: a closed form, and the ISCO moves inward.**

```
x_ISCO^2PN = (3/(14 nu)) [ 1 - sqrt(1 - 14 nu/9) ]              [B Eq. (422)]
           = (1/6) (1 + 7 nu/18) + O(nu^2)                      [B Eq. (423)]
```

**[verified]**, both the closed form and its expansion. For equal masses,
`x_ISCO = 0.187`. Finite mass corrections **increase** the ISCO frequency, that is
move it **inward**, and `B` notes this agrees with numerical and analytic
self-force calculations.

**3PN: for near-equal masses there is no ISCO at all.**

At 3PN, `B` finds that for equal masses **all circular orbits are stable** by this
criterion, and more generally that all orbits are stable whenever
`nu > nu_c ~ 0.183`. **[verified]**: solving `C_0 = 0` numerically gives
`nu_c = 0.1834`, and for `nu = 1/4` the polynomial has no positive root, its
minimum value being `+0.17`.

| `nu` | 3PN ISCO |
|---|---|
| 0 | `x = 0.1667` |
| 0.10 | `x = 0.1885` |
| 0.18 | `x = 0.2441` |
| **0.19** | **none** |
| **0.25** | **none** |

**[verified]**

## What that means

An equal-mass binary black hole demonstrably has a last stable orbit; numerical
relativity sees the plunge. **A criterion that reports no ISCO for `nu > 0.183` is
telling you the series has failed, not telling you about the physics.**

This is the most useful thing in this file. The ISCO sits at `x ~ 0.2`, where
`v/c ~ 0.45`, and a PN series truncated at 3PN is being asked to resolve a
delicate cancellation there. It cannot. Compare
[[innermost-circular-orbit]], where the **energy-minimum** ICO does behave well
at 2PN, 3PN and 4PN: the two definitions do not fail in the same way, which is
itself a reason to keep them distinct.

## Failure modes

1. **Quoting the 3PN stability criterion for a comparable-mass binary.** It
   reports no ISCO, which is wrong.
2. **Reading `x_ISCO = 1/6` at 1PN as evidence that the mass ratio does not
   matter.** It enters from 2PN.
3. **Comparing Eq. (408) and Eq. (418) directly.** They are in different
   coordinates and differ from 2PN.
4. **Treating a criterion containing `ln(r_0/r_0')` as physical.** The gauge
   constant must cancel in an invariant.
5. **Conflating this ISCO with the ICO of [[innermost-circular-orbit]].** One is a
   stability boundary, one an energy minimum.
6. **Assuming a higher PN order is always better.** Here 3PN is qualitatively
   worse than 2PN for near-equal masses.

## Boundary of this source

`B` Sec. 3.3.2 also reports a comparison of this criterion against other
approaches. The effective-one-body treatment of the ISCO, which behaves far better
at comparable masses, is outside this file; see
[[modelling-approach-domains]].

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Sec. 3.3.2,
Eqs. (402)-(423). The criterion is attributed there to Blanchet and Iyer (2003),
building on Kidder, Will and Wiseman (1993).
