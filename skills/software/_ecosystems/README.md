# Ecosystems

The maps in `skills/software/` answer "where is the code?" for one package at a time.
These files answer the prior question: "which code should I even be looking at?"

A crosswalk names the packages in one research domain, says what each is *for* relative to
the others, and draws the path data actually takes through them. It adds no facts of its
own: every package it names has a map, every claim it makes is in that map, and
`scripts/check_ecosystems.py` enforces both.

## One source of truth per package

> **A crosswalk may only point. It may not assert.**

A statement about a package that its map does not make belongs in the map, so the
crosswalks do not drift as packages are remapped.

## Files

| Crosswalk | Domain |
|---|---|
| [`continuous_waves.md`](continuous_waves.md) | Long-lived signals from spinning neutron stars |
| [`pulsar_timing.md`](pulsar_timing.md) | Nanohertz gravitational waves from a pulsar array |
| [`stochastic_background.md`](stochastic_background.md) | Isotropic backgrounds in ground-based data |
| [`rapid_alerts.md`](rapid_alerts.md) | What happens to a candidate between detection and a telescope |
| [`parameter_estimation.md`](parameter_estimation.md) | Given a candidate, what were the source's parameters |
| [`lisa.md`](lisa.md) | The millihertz band, where every ground-based habit has to be unlearned |
| [`numerical_relativity.md`](numerical_relativity.md) | Solving the Einstein equations, and using what comes out |

Compact-binary search, population inference and lensing have maps but no crosswalk yet.
