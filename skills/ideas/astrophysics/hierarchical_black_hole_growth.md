---
id: hierarchical-black-hole-growth
title: The maximum recoil from a non-spinning merger exceeds a globular cluster's escape velocity by three and a half
domain: astrophysics
version: 0.1.0
status: partially-addressed
maturity: active-research
origin_type: white-paper
statement_strength: community-identified-opportunity
question: Where can a black hole merge twice, given that the recoil from a generic merger exceeds the escape velocity of most environments that host one?
requires: [equatorial-asymmetry-and-the-recoil, star-cluster-dynamics, cluster-formation-and-fragmentation, final-mass-and-spin, formation-channels, merger-rate-densities, bob-validation-and-the-superkick-disagreement]
possible_routes: [nuclear star clusters and active galactic nucleus discs, spin alignment reducing the recoil, mass ratio selection, measuring the retention fraction from the mass function]
software: [Rapster, fastcluster_open, cBHBd, gw_remnant, precession]
sources: [arXiv:2203.06016]
checks: scripts/check_retention.py
---

## Question

Second-generation black holes require retention. Which environments retain?

## Why it matters

Hierarchical merger is the leading explanation for black holes in the pair-instability
mass gap, and it is a kinematic claim before it is an astrophysical one: the remnant has
to stay. The kinematics rule out most candidate environments before any astrophysics is
discussed.

## The size of the gap

Start with the case without spins. The recoil from a non-spinning unequal-mass merger is
given by the standard fit `v = A eta^2 sqrt(1 - 4 eta)(1 + B eta)`, with `A = 1.2e4` km/s
and `B = -0.93`. Its maximum is

```
v_max  =  175 km/s   at  eta = 0.195,  mass ratio 0.36
```

Against escape velocities:

| environment | `v_esc` | non-spinning maximum recoil |
|---|---|---|
| Globular cluster | `50` km/s | escapes, by `3.5` |
| Young or open cluster | `10` km/s | escapes, by `18` |
| Small nuclear star cluster | `100` km/s | escapes, by `1.8` |
| Nuclear star cluster | `300` km/s | retained |
| Massive galaxy | `600` km/s | retained |

A non-spinning merger at the mass ratio that maximises the kick escapes a globular
cluster. Spin raises the kick further: [[equatorial-asymmetry-and-the-recoil]] establishes
that the superkick configuration reaches thousands of km/s, above every entry in the
table.

Hierarchical growth therefore requires one of three things:

1. **A deeper potential**, meaning nuclear star clusters or active galactic nucleus discs
   rather than globular clusters.
2. **Aligned spins**, which suppress the in-plane kick and are predicted by disc-assisted
   formation, not by dynamical formation. Dynamical formation both produces repeated
   mergers and randomises spins, so the channel that supplies repeated mergers is the
   channel that maximises the recoil. This is a physical conflict, not a modelling gap.
3. **Mass ratios near unity**, which suppress the kick as `sqrt(1 - 4 eta)`. Solving
   `v(eta) = 50` km/s gives a mass ratio of `0.84`, so a globular cluster retains a
   non-spinning remnant only if the two black holes were within `16 %` of each other in
   mass. Mass segregation pushes clusters that way, which makes this the least contrived
   of the three, and the window is narrow.

Checked in `scripts/check_retention.py`: `check_the_maximum_and_where_it_occurs`,
`check_the_non_spinning_maximum_escapes_a_globular_cluster`,
`check_the_superkick_escapes_everything`, `check_retention_requires_masses_within_sixteen_percent`.

## What is established

- [[equatorial-asymmetry-and-the-recoil]]: where the kick comes from, and the superkick.
- [[bob-validation-and-the-superkick-disagreement]]: the recoil is at the edge of what
  models agree on, so a retention fraction inherits a live modelling disagreement.
- [[star-cluster-dynamics]] and [[cluster-formation-and-fragmentation]]: what the hosts
  are and how deep they are.
- [[final-mass-and-spin]]: the remnant spin, which sets whether the *next* merger kicks.

## What is missing

1. **A retention fraction with the recoil uncertainty propagated.** Population synthesis
   codes apply a kick prescription; [[bob-validation-and-the-superkick-disagreement]]
   records that the superkick is disputed, and no published retention fraction carries that
   as an error bar.
2. **The spin distribution of second-generation black holes.**
   [[final-mass-and-spin]] gives `a ~ 0.7` for the remnant of an equal-mass merger, so a
   second-generation black hole is predicted to spin near `0.7`, a sharp signature that
   does not depend on the host.
3. **Where the mass gap population is.** The kinematics exclude globular clusters; the
   observed population says the mergers happen. The resolution is not established.

Item 2 does not require solving items 1 or 3, and it is measurable from the spin
posteriors of gap-mass events.

## How you would know you succeeded

A measured excess of black holes with spin near `0.7` at masses above the pair-instability
gap, in a population whose host environments have escape velocities consistent with the
recoil distribution. The second clause makes it a test rather than an observation.

## Epistemic status

Hierarchical growth and dense cluster dynamics are named by the LISA astrophysics white
paper [community-identified-opportunity]. The recoil fit is standard. Derived here, not in
the source: the `175` km/s maximum and the mass ratio at which it occurs, the comparisons
against each escape velocity, the `0.84` mass ratio a globular cluster can retain, the
three escapes from the constraint, and the conflict between the channel supplying repeated
mergers and the one maximising the recoil. Escape velocities are representative values,
not measurements of specific systems, so the table's conclusions hold for typical objects
of each class.

## Sources

Amaro-Seoane, P. *et al.* (2023). arXiv:2203.06016. Open access.
