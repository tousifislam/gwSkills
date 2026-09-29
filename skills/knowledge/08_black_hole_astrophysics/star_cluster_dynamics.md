---
id: star-cluster-dynamics
title: Relaxation, mass segregation, and why black holes end up alone in the middle
layer: 08_black_hole_astrophysics
version: 0.1.0
maturity: provisional
primary_source: celoria-oliveri-sesana-mapelli-2018
source_equations: ["4.39", "4.41", "4.48", "4.49", "4.50", "4.51", "4.83", "4.84"]
requires: [dynamical-hardening-and-gw-crossover]
used_by: []
checks: scripts/check_cluster_dynamics.py
---

## Purpose

Mass segregation reaches equipartition only if `(M_2/M_1)(m_2/m_1)^(3/2) < 0.16`
[`COSM` Eq. (4.84)]. Realistic black hole populations exceed this by a factor of two
to eleven, so they decouple into a central sub-cluster, the dense core that
[[dynamical-hardening-and-gw-crossover]] assumes.

## The relaxation time

A single distant encounter deflects a star by

```
delta v_perp = 2 G m / (b v)                                  [COSM Eq. (4.39)]
```

from the impulse integral. Summing over impact parameters gives the Coulomb logarithm,

```
delta v_tot^2 = 8 N (G m / (R v))^2 log(Lambda)               [COSM Eq. (4.41)]
```

with `Lambda = b_max/b_min ~ N`, `b_max` the system size and `b_min` the impact
parameter at which a single encounter deflects by order `v`.

The time to lose memory of the initial velocities is then

```
t_rlx = N / (8 log(N/2)) x t_cross                            [COSM Eq. (4.49)]
t_rlx = 0.34 sigma^3 / (G^2 m rho log Lambda)                 [COSM Eq. (4.50)]
```

and, using `sigma^2 ~ GM/R` and `rho ~ M/R^3`,

```
t_rlx ~ M^(1/2) R^(3/2) / ( m log N )                         [COSM Eq. (4.51)]
```

The crossing time is the free-fall time, `t_cross ~ 1/sqrt(G rho)`
[`COSM` Eq. (4.48)], so `t_rlx/t_cross = N/(8 log(N/2))` is a pure number set by
the particle count.

This separates collisional from collisionless systems. A system with
`t_rlx << t_Hubble` is relaxed and retains no memory of its initial conditions.
`COSM` places open clusters at `~1e7 yr`, globular and young massive clusters at
`1e8` to `1e9 yr`, and the Galactic centre nearby. Galaxies are collisionless.

The `1/m` in `t_rlx` means a heavier species relaxes faster.

Checked in `scripts/check_cluster_dynamics.py`: `check_impulse_deflection`,
`check_coulomb_logarithm_arises_from_the_impact_parameter_integral`,
`check_relaxation_time_scaling`, `check_relaxation_ordering_of_real_systems`,
`check_crossing_time_is_the_free_fall_time`.

## Equipartition, and mass segregation

Two-body encounters push towards equipartition of kinetic energy, not of
velocity:

```
(1/2) m_i v_i^2 = (1/2) m_j v_j^2   =>   v(m) ~ m^(-1/2)      [COSM Eq. (4.83)]
```

A ten times heavier object moves at `0.32` times the speed, a
thirty times heavier one at `0.18`. Slower objects sink, so massive stars and black
holes migrate to the centre: **mass segregation**.

Checked in `scripts/check_cluster_dynamics.py`: `check_equipartition_velocity_scaling`.

## Spitzer's instability

Spitzer's criterion, for a two-component cluster with `N_1` light stars of mass `m_1`
and `N_2` heavy ones of mass `m_2 >> m_1`, is that equipartition is reachable
only if

```
( M_2 / M_1 ) ( m_2 / m_1 )^(3/2)  <  0.16                    [COSM Eq. (4.84)]
```

If it fails, `COSM` describes the outcome:

> the heavy population forms a cluster within the cluster, i.e., a sub-cluster at
> the centre of the cluster, **dynamically decoupled** from the rest ... the core of
> massive stars continues to contract until most of the massive stars **bind into
> binary systems and/or eject each other from the cluster by 3-body encounters**.

## Realistic black hole populations violate it

The maximum black hole mass fraction compatible with equipartition:

| `m_BH / m_star` | max `M_BH / M_cluster` |
|---|---|
| 10 | `0.51%` |
| 20 | `0.18%` |
| 30 | `0.10%` |

A realistic cluster carries one to a few percent of its mass in
black holes. Evaluating the criterion:

| `m_BH` | BH mass fraction | `S` | Verdict |
|---|---|---|---|
| 10 M_sun | 1% | 0.32 | violated |
| 10 M_sun | 3% | 0.95 | violated |
| 20 M_sun | 2% | 1.79 | violated |
| 30 M_sun | 1% | 1.64 | violated |

Every realistic case exceeds the threshold by a factor of two to eleven.

Checked in `scripts/check_cluster_dynamics.py`: `check_spitzer_threshold_mass_fractions`,
`check_realistic_black_hole_populations_violate_spitzer`, `check_the_mass_ratio_term_dominates`.

## Link to the dynamical channel

The consequence of violating the criterion is, in `COSM`'s words, that the black holes
bind into binaries and eject each other by three-body encounters, the hardening
mechanism of [[dynamical-hardening-and-gw-crossover]]. The dynamical channel is thus
the generic outcome of a criterion black holes almost always violate: segregation
delivers them to the centre, equipartition fails, they decouple into their own
sub-cluster, and there the only available physics is three-body encounters and
gravitational radiation.

The violation follows from the mass dependence: `(m_2/m_1)^(3/2)` grows faster than
the mass fraction falls.

## Assumptions and domain of validity

1. Spitzer's calculation assumes a **two-component** cluster with `m_2 >> m_1`. Real
   mass functions are continuous, and the criterion is a guide rather than a
   theorem there.
2. `t_rlx` formulae assume a relaxed, roughly homogeneous system; real clusters have
   density gradients, so the local relaxation time in the core is much shorter than
   the global one.
3. `Lambda ~ N` is conventional; the Coulomb logarithm is only logarithmically
   sensitive, so the approximation holds.
4. Black hole mass fractions depend on the initial mass function, on metallicity,
   and on how many black holes are retained after natal kicks. See
   [[common-envelope-and-supernova-kicks]].

## Failure modes

1. **Assuming mass segregation implies equipartition.** By Spitzer's criterion it
   usually does not.
2. **Using the global relaxation time for core processes.** The core relaxes far
   faster.
3. **Treating the black hole sub-cluster as part of the cluster.** It is
   dynamically decoupled, with its own much shorter relaxation time.
4. **Equipartition of velocity rather than energy.** `v ~ m^(-1/2)`, not `v` equal.
5. **Applying collisional dynamics to galaxies.** They are collisionless.
6. **Assuming a cluster remembers its initial conditions.** If
   `t_rlx << t_Hubble` it does not.

## Boundary of this source

`COSM` Secs. 4.1 (Jeans mass and cloud fragmentation), 4.2.2 (infant mortality),
4.2.3 (evaporation) and 4.2.4 to 4.2.5 (core collapse and the post-collapse phase)
are not carried here. Core collapse, driven by the negative heat
capacity of a self-gravitating system, raises the central density the argument
above uses.

## Source

Celoria, Oliveri, Sesana & Mapelli (2018), arXiv:1807.11489, Secs. 4.2.1, 4.2.6,
Eqs. (4.39)-(4.51), (4.83), (4.84). The instability is Spitzer (1969).
