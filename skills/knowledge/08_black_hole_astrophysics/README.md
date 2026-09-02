# Layer 08: Black hole astrophysics

Fifteen knowledge files, 80 checks, all passing. Anchored on Celoria, Oliveri, Sesana
& Mapelli, "Lecture notes on black hole binary astrophysics", arXiv:1807.11489,
open access.

Layers 01 to 04 describe binaries that are already close enough to merge. **This
layer is about how they got there**, and about the massive black holes that sit at
the other end of the mass range.

## Files

| File | Source | Exists to prevent |
|---|---|---|
| `chandrasekhar_limit_and_degenerate_stars.md` | EvdM 4.2.1, (4.2.1)-(4.2.10) | Expecting the limit to depend on the star |
| `tov_equation_and_maximum_masses.md` | EvdM 4.1, 4.2.2, (4.1.20) | Assuming a stiffer EoS supports any mass |
| `formation_channels.md` | COSM 3, 4.3.4, 5 | Treating aligned spins as proof of field formation |
| `dynamical_hardening_and_gw_crossover.md` | COSM 4.3, (4.115)-(4.119) | Using either shrinking rate alone |
| `seeds_and_the_high_redshift_growth_problem.md` | COSM 5.4.3-5.4.5, (5.51)-(5.54) | Quoting `epsilon = 0.42` for `a = 0.998` |
| `bondi_accretion_and_nuclear_length_scales.md` | COSM 5.2.1, (5.7)-(5.13), (5.24)-(5.26) | Using Bondi to grow a massive black hole |
| `massive_black_hole_mass_measurements.md` | COSM 5.3, (5.27)-(5.29) | Quoting a mass without its factor of three |
| `massive_black_hole_growth.md` | COSM 5.2, 5.4.2, (5.20)-(5.51) | Assuming a more efficient accretor grows faster |
| `roche_lobes_and_mass_transfer.md` | COSM 3.1, 3.2, (3.1)-(3.7) | Assuming mass transfer always widens the orbit |
| `common_envelope_and_supernova_kicks.md` | COSM 3.3-3.5, (3.8)-(3.18) | Treating `alpha_ce` and `lambda` as known |
| `massive_black_hole_binaries.md` | COSM 5.5, (5.70), (5.71) | Assuming dynamical friction carries the binary all the way in |
| `cluster_formation_and_fragmentation.md` | COSM 4.1, (4.6)-(4.26) | Holding `T` fixed during collapse |
| `star_cluster_dynamics.md` | COSM 4.2, (4.39)-(4.84) | Assuming mass segregation implies equipartition |
| `core_collapse_and_evaporation.md` | COSM 4.2.3, 4.2.4, (4.61)-(4.75) | Expecting a cluster to expand as it loses mass |

## The joins are the point

This layer's best results are not new physics; they are places where astrophysics
and the earlier layers turn out to be using the same equation.

**The radiative efficiency of an accretion disk is the ISCO binding energy.**
`epsilon = 1 - sqrt(8/9) = 0.0572` for a Schwarzschild hole. **[verified]**
identical to the extreme-mass-ratio limit of the radiated gravitational-wave energy
that anchors the remnant fits in `skills/knowledge/04_black_holes/final_mass_and_spin.md`.
A test particle spiralling to the ISCO releases 5.7 percent of its rest mass
whether that energy leaves as photons or as gravitational waves. **The ISCO does
not care which channel carries it away.**

**The GW term in the hardening equation is Peters' formula.** `COSM` Eq. (4.117)'s
`B = (64/5) M_1 M_2 M` is exactly the `(64/5) mu M^2` of
`skills/knowledge/02_binary_dynamics/eccentricity_evolution.md`. **[verified]**

**The characteristic frequency is Flanagan & Hughes Eq. (6.1).** Same relation,
different normalisation. **[verified]**

## The bottleneck

Three-body hardening shrinks a binary as `a^2`; gravitational radiation as `a^-3`.
They cross at `a* ~ 0.1 AU` for a `30 + 30 M_sun` binary in a typical cluster, and
**the binary spends essentially all its time there**: **[verified]** the ratio of
the two rates is `0.002` at `0.3 a*`, `1.000` at `a*`, and `243` at `3 a*`.

The bottleneck time falls sharply with mass: **[verified]** `5.7 Gyr` for
`10 + 10 M_sun` against `0.74 Gyr` for `300 + 300`. **A light binary is marginal
against a Hubble time and a heavy one is comfortable**, which is a selection effect
built into the dynamical channel rather than a statement about what forms.

## The isolated channel now has its trigger

`roche_lobes_and_mass_transfer.md` supplies what
`common_envelope_and_supernova_kicks.md` began after. Conservative transfer gives
`adot/a = -2(1 - M_2/M_1) Mdot_2/M_2`, **[verified]** from angular momentum
conservation, and the sign is decided by which star is the donor:

**If the donor is the heavier star the orbit shrinks, which shrinks the Roche lobe,
which drives more transfer.** That positive feedback is the origin of the common
envelope. If the donor is lighter the loop is negative and transfer shuts itself
off. **Which star is heavier at overflow selects between a self-limiting process
and a runaway.**

## Every step is forced

The layer now carries an unbroken chain, and nothing in it is a special initial
condition:

1. **Evaporation** removes `0.74%` of stars per relaxation time, **[verified]** as
   the Maxwellian fraction beyond `2 v_rms`.
2. Because escaping stars carry away less than the mean energy, `zeta < 1`, the
   cluster **contracts** as it loses mass: `(2-zeta) dM/M = dR/R`. **[verified]**
3. Contraction shortens `t_rlx`, which accelerates evaporation:
   `M(t) = M(0)(1 - t/t_0)^(2/(7-3 zeta))`, **collapse in finite time**.
   **[verified]**
4. The rising density drives **mass segregation**; black holes sink.
5. **Spitzer's criterion fails**, so they decouple into their own sub-cluster.
6. There, only three-body encounters and gravitational radiation remain.

## The dynamical channel is not an accident

`star_cluster_dynamics.md` supplies the core that
`dynamical_hardening_and_gw_crossover.md` assumes, and the join is one inequality.
Spitzer's criterion says a heavy population reaches equipartition only if
`(M_2/M_1)(m_2/m_1)^(3/2) < 0.16`. **[verified]**: that caps the black hole mass
fraction at `0.1` to `0.5` percent, while real clusters carry **one to a few
percent**. Every realistic case exceeds the threshold by **two to eleven times**.

And `COSM`'s description of what happens when it fails is, verbatim, the hardening
mechanism: the black holes decouple into a sub-cluster and "bind into binary
systems and/or eject each other from the cluster by 3-body encounters". **The
dynamical channel is the generic outcome of a criterion black holes essentially
always violate.**

## Both channels select for heavy binaries

An unplanned agreement between the two files. In the **dynamical** channel the
hardening bottleneck falls from `5.7 Gyr` at `10+10 M_sun` to `0.74 Gyr` at
`300+300`. In the **isolated** channel the supernova kick of `~250 km/s` exceeds the
orbital velocity everywhere **except** the tightest and heaviest systems: only
`~100 M_sun` at `1 AU` reaches `298 km/s` and survives a typical kick.
**[verified]** Two unrelated mechanisms, both filtering towards heavy binaries.

## The chain that may not close

For massive black holes the path from a galaxy merger to a gravitational-wave
merger has three stages, and the middle one may stall:

| Stage | Mechanism | Status |
|---|---|---|
| kpc to pc | dynamical friction | understood |
| **pc to ~1e-2 pc** | **stellar hardening, loss cone** | **the last parsec problem** |
| `1e-2 pc` to merger | gravitational radiation | layer 02 |

The binary ejects the only stars that can harden it, the loss cone empties, and
hardening "can take more than a Hubble time". Gas is the leading way round:
**[verified]** the shrinking law gives about **three e-folds** once a mass of order
`mu` piles at the gap rim, which `COSM` estimates takes under `1e8 yr`.

## The growth clock

`t_Edd = sigma_T c / (4 pi G m_p) = 0.45 Gyr`, **[verified]**, and **the mass
cancels**, growth is exponential with a mass-independent e-folding time, which is
what lets a seed become supermassive. But the efficiency enters **inversely**: a
rapidly spinning hole radiates more per unit mass swallowed and therefore grows
more slowly, by roughly an order of magnitude between `epsilon = 0.057` and `0.42`.

## Boundary

`COSM` is 2018 lecture notes. **All rates and population statements are
superseded**; the physics is not. The largest gap is the **common-evolution channel
in detail**, currently described only by naming its ingredients, and the
**final-parsec problem** for massive black hole binaries. See
`references/sources.md`.
