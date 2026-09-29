---
id: core-collapse-and-evaporation
title: Evaporation, and the finite-time collapse it drives
layer: 08_black_hole_astrophysics
version: 0.1.0
maturity: provisional
primary_source: celoria-oliveri-sesana-mapelli-2018
source_equations: ["4.61", "4.62", "4.63", "4.67", "4.68", "4.69", "4.72", "4.73", "4.75"]
requires: [star-cluster-dynamics]
used_by: []
checks: scripts/check_cluster_dynamics.py
---

## Purpose

A cluster that loses mass by evaporation contracts, `rho ~ M^(3 zeta - 5)` with `zeta < 1`,
and the contraction runs away to collapse at a finite time `t_0`, producing the dense core
assumed in [[star-cluster-dynamics]].

## Evaporation

Relaxation repopulates the high-velocity tail of the distribution, and stars above
the escape speed leave. For a Maxwellian, with the escape speed at twice the
root-mean-square speed, the fraction above threshold is

```
xi ~ 0.74 percent  per relaxation time
```

Integrating the Maxwell speed distribution beyond
`2 v_rms = 2 sqrt(3) sigma` gives 0.738 percent, matching `COSM`'s quoted
`0.74`. The threshold matters: taking `2 <v>` instead gives `1.7 percent`.

That fixes an evaporation timescale:

```
dN/dt = -N / t_evap ,     t_evap = t_rlx / xi                 [COSM Eqs. (4.61), (4.62)]
```

so a cluster survives roughly `1/xi ~ 135` relaxation times against evaporation
alone. Other escape routes exist, close encounters and supernova kicks among them;
see [[common-envelope-and-supernova-kicks]].

## Losing mass makes a cluster contract

A self-gravitating cluster in virial equilibrium has

```
E_tot ~ - M^2 / R                                             [COSM Eq. (4.69)]
```

and each escaping star carries away `zeta` times the mean energy per unit mass, so
`dE_tot/dt = zeta (E_tot/M) dM/dt` [`COSM` Eqs. (4.67), (4.68)]. Combining them:

```
(2 - zeta) dM/M = dR/R                                        [COSM Eq. (4.72)]
```

Integrating,

```
R(t)/R(0) = [ M(t)/M(0) ]^(2 - zeta)
rho(t)/rho(0) ~ [ M(t)/M(0) ]^(3 zeta - 5)                    [COSM Eq. (4.73)]
```

the second from `rho ~ M/R^3`.

In practice `zeta < 1`. `COSM`'s argument: stars escape with speeds just above
`v_e`, so their speed at infinity is below `sigma`, while the typical energy per
unit mass in the cluster is `~ sigma^2`. Hence `v_infinity^2 < sigma^2` and
`zeta < 1`.

The density exponent `3 zeta - 5` is then negative, so `rho` grows without bound
as `M` falls. The divergence needs only `zeta < 5/3`, so the
physical `zeta < 1` guarantees it.

A cluster that evaporates gets denser, relaxes faster, and so evaporates faster.

## The collapse happens in finite time

Chaining the homology relation into the relaxation time of
[[star-cluster-dynamics]], `t_rlx ~ M^(1/2) R^(3/2)`:

```
t_rlx ~ M^((7 - 3 zeta)/2)                                    **[verified]**
```

so `dM/dt = -xi_e M/t_rlx` becomes

```
dM/dt ~ - M^((3 zeta - 5)/2)                                  **[verified]**
```

which integrates to

```
M(t) = M(0) [ 1 - t/t_0 ]^(2/(7 - 3 zeta)) ,   t_0 = 2 t_rlx(0) / (xi_e (7 - 3 zeta))
                                                              [COSM Eq. (4.75)]
```

For several values of `zeta`, this `M(t)` makes
`dM/dt / M^((3 zeta - 5)/2)` a constant equal to `-2/((7-3 zeta) t_0)`.

The mass reaches zero at the finite time `t_0`. `COSM`: "the cluster formally
collapses in a finite time into a point mass of infinite density." The collapse
time is a few tens of initial relaxation times, its exact value depending on `xi_e`
and `zeta`.

The runaway is halted by the formation of binaries in the core, which act as an energy source, and that is
where [[star-cluster-dynamics]] and
[[dynamical-hardening-and-gw-crossover]] take over.

## Why this matters for black holes

1. Evaporation removes stars and, because `zeta < 1`, contracts the cluster.
2. Contraction shortens `t_rlx`, which accelerates evaporation: core collapse in
   finite time.
3. The rising central density drives mass segregation, and black holes sink.
4. Spitzer's criterion fails, so they decouple into their own sub-cluster.
5. In that sub-cluster only three-body encounters and gravitational radiation
   remain, which is [[dynamical-hardening-and-gw-crossover]].

No step requires a special initial condition.

Checked in `scripts/check_cluster_dynamics.py`: `check_evaporation_fraction`,
`check_mass_loss_contracts_the_cluster`, `check_density_diverges_for_physical_zeta`,
`check_core_collapse_is_finite_time`, `check_evaporation_timescale`.

## Assumptions and domain of validity

1. **Self-similar, homologous** evolution: the density and potential profiles keep
   their shape and only rescale. Real clusters develop a core-halo structure.
2. Virial equilibrium throughout, so `E_tot ~ -M^2/R` holds instantaneously.
3. `zeta` is treated as constant. It is not, and `COSM` only argues `zeta < 1`.
4. The Maxwellian tail is assumed continuously repopulated by relaxation, which
   makes evaporation steady rather than a one-off depletion.
5. The collapse is halted in reality by binary heating, which this treatment does
   not contain.

## Failure modes

1. **Expecting a cluster to expand as it loses mass.** It contracts, because
   `zeta < 1`.
2. **Quoting `0.74 percent` without the threshold.** It is the Maxwellian fraction
   beyond `2 v_rms`; using `2 <v>` more than doubles it.
3. **Taking the finite-time singularity literally.** Binary heating halts it.
4. **Using a global relaxation time throughout the collapse.** `t_rlx` falls as the
   core contracts, which drives the runaway.
5. **Assuming negative heat capacity is exotic.** It is just `E ~ -M^2/R` plus the
   virial theorem, and it is why the runaway exists.
6. **Reading `zeta < 5/3` as the physical condition.** That is only what the
   divergence needs; the physical argument gives `zeta < 1`.

## Boundary of this source

`COSM` Sec. 4.1 covers cluster formation, the Jeans mass and cloud fragmentation,
and Sec. 4.2.2 infant mortality; neither is carried here. The post-core-collapse
phase, Sec. 4.2.5, and the binary-heating mechanism that halts the collapse are
named here but not developed.

## Source

Celoria, Oliveri, Sesana & Mapelli (2018), arXiv:1807.11489, Secs. 4.2.3, 4.2.4,
Eqs. (4.61)-(4.75).

**Derivation note.** The rate equation is derived here from the homology
relation and `t_rlx ~ M^(1/2) R^(3/2)` rather than transcribed. The text extraction
of `COSM` Eq. (4.74) renders the exponent as `(5 - zeta)/2`, which does not
integrate to Eq. (4.75); the exponent consistent with both the homology relation and
the stated solution is `(3 zeta - 5)/2`.
