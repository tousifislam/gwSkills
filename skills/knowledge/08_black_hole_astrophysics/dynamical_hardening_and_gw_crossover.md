---
id: dynamical-hardening-and-gw-crossover
title: Three-body hardening, and the separation where gravitational waves take over
layer: 08_black_hole_astrophysics
version: 0.1.0
maturity: provisional
primary_source: celoria-oliveri-sesana-mapelli-2018
source_equations: ["4.115", "4.116", "4.117", "4.118", "4.119"]
requires: [formation-channels, eccentricity-evolution, circular-orbital-decay]
used_by: []
checks: scripts/check_bh_astrophysics.py
---

## Purpose

Three-body hardening (`da/dt ∝ -a^2`) hands over to gravitational radiation (`da/dt ∝ -a^-3`)
at `a*_gw`, `0.11 AU` for a `30 + 30 M_sun` binary in a typical cluster. The binary lingers
there for `~3 Gyr`, and this bottleneck decides whether it merges.

## Two shrinking mechanisms with opposite scalings

In a stellar background of density `rho` and velocity dispersion `sigma`, repeated
three-body encounters harden the binary at

```
da/dt|_3b = -(G H rho / sigma) a^2                            [COSM Eq. (4.115)]
```

with `H ~ 15` to `20` a dimensionless hardening rate. `COSM` notes `H` rises only
modestly from about 15 for circular binaries to 20 for very eccentric ones, so
three-body hardening is largely insensitive to eccentricity, unlike
gravitational radiation.

Gravitational-wave emission shrinks it at `da/dt|_gw ~ a^-3`. Together:

```
da/dt = -A a^2 - B / a^3                                      [COSM Eq. (4.116)]

A = G H rho / sigma
B = (64/5) (G^3/c^5) M_1 M_2 (M_1 + M_2) F(e)                 [COSM Eq. (4.117)]
```

`B` is exactly Peters' coefficient:
`M_1 M_2 (M_1+M_2) = mu M^2`, so `B` is the `(64/5) mu M^2` of
`skills/knowledge/02_binary_dynamics/eccentricity_evolution.md`, and `F(e)` is the
Peters-Mathews enhancement factor.

## The bottleneck

The two terms scale in opposite directions: hardening as `a^2`, radiation as
`a^-3`. Far out, encounters dominate; close in, radiation does. Setting them equal,

```
a*_gw = [ 64 G^2 sigma M_1 M_2 M F(e) / (5 c^5 H rho) ]^(1/5)  [COSM Eq. (4.118)]
```

By direct evaluation, for a `30 + 30 M_sun` binary in a cluster with
`sigma = 10 km/s` and `rho = 1e5 M_sun/pc^3`, `a* = 0.11 AU`, consistent with the
round `0.15 AU` `COSM` quotes as a normalisation.

`COSM`: "binaries spend most of their time at the transition
separation." The ratio of the two rates runs

| `a` | `\|da/dt\|_3b / \|da/dt\|_gw` |
|---|---|
| `0.3 a*` | `0.002` |
| `a*` | `1.000` |
| `3 a*` | `243` |

The binary is slow at `a*` and fast on either side, so whether it
merges is decided almost entirely by how long it lingers there:

```
t(a*_gw) = sigma / (G H rho a*_gw) ~ 3 Gyr                    [COSM Eq. (4.119)]
```

This is `2.96 Gyr` at the reference values.

## Why heavier binaries merge more easily

`COSM` states that "the mechanism efficiency increases with the black hole binary
mass". With the same cluster:

| Binary | `a*` | Bottleneck time |
|---|---|---|
| `10 + 10 M_sun` | 0.055 AU | 5.7 Gyr |
| `30 + 30 M_sun` | 0.106 AU | 3.0 Gyr |
| `100 + 100 M_sun` | 0.218 AU | 1.4 Gyr |
| `300 + 300 M_sun` | 0.421 AU | 0.74 Gyr |

A `10 + 10` binary is marginal against a Hubble time while a `30 + 30` is
comfortably within it. `COSM` concludes: relatively massive binaries such as
GW150914 can harden dynamically and merge within a Hubble time, and if
intermediate-mass black holes form in clusters, stellar hardening is an efficient
way to merge them.

This selection effect is built into the channel and says nothing about what
forms: the dynamical channel preferentially delivers heavy mergers.

Checked in `scripts/check_bh_astrophysics.py`: `check_hardening_coefficient_is_peters`,
`check_crossover_separation_and_lifetime`, `check_the_crossover_is_a_bottleneck`,
`check_heavier_binaries_merge_more_easily`, `check_eccentricity_shortens_the_bottleneck`.

## Assumptions and domain of validity

1. A fixed stellar background. Real clusters evolve, lose stars, and the core
   density changes.
2. The binary must stay in the cluster. Three-body encounters also impart
   recoil, and a binary ejected before reaching `a*` never merges. `COSM` treats
   ejection among the other dynamical processes.
3. `H ~ 15` to `20`, weakly eccentricity dependent.
4. The GW term uses the Newtonian Peters formula, so everything in
   `skills/knowledge/02_binary_dynamics/eccentricity_evolution.md` applies, including
   that it is leading order and circular-orbit `F(e) = 1`.
5. The quoted numbers are normalised to `sigma = 10 km/s`,
   `rho = 1e5 M_sun/pc^3`; both vary by orders of magnitude between environments.

## Failure modes

1. **Using either rate alone.** They cross, and the crossing is where the time is
   spent.
2. **Ignoring the `F(e)` factor.** It is the Peters-Mathews enhancement and reaches
   11.9 at `e = 0.617`, shortening the bottleneck substantially.
3. **Assuming a binary that reaches `a*` will merge.** It must not be ejected
   first.
4. **Scaling the 3 Gyr result to another environment without rescaling `rho` and
   `sigma`.** The dependence is `rho^-1` and roughly `sigma^(4/5)` through `a*`.
5. **Applying this to the field channel.** There is no stellar background to harden
   against; that channel uses a common envelope instead.
6. **Reading the mass trend as a statement about the mass function.** It is a
   statement about which binaries survive to merge.

## Boundary of this source

`COSM` Secs. 4.1 and 4.2 develop the cluster physics this rests on: Jeans mass,
two-body relaxation, core collapse, evaporation and mass segregation. Sec. 4.3.4
covers other dynamical processes and merger rates. None of that is carried here.

## Source

Celoria, Oliveri, Sesana & Mapelli (2018), arXiv:1807.11489, Sec. 4.3,
Eqs. (4.115)-(4.119). The hardening rate `H` is attributed there to Quinlan.
