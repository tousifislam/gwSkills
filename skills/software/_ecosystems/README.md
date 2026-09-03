# Ecosystems

The maps in `skills/software/` answer **"where is the code?"** for one package at a time.
These files answer the prior question: **"which code should I even be looking at?"**

A crosswalk names the packages in one research domain, says what each is *for* relative to
the others, and draws the path data actually takes through them. **It adds no facts of its
own.** Every package it names has a map, every claim it makes is in that map, and
`scripts/check_ecosystems.py` enforces both.

## The rule this directory adds

> **A crosswalk may only point. It may not assert.**

If a crosswalk wants to say something about a package that its map does not say, the
sentence belongs in the map. This keeps a single source of truth per package and stops the
crosswalks drifting as packages are remapped.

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

**Further crosswalks are deliberately absent rather than forgotten**: compact-binary
search, population inference and lensing are all mappable and none is written yet.

## Why these three came first

Before this batch, `skills/knowledge/07_detection_and_inference/` held fifteen files, and
exactly four had no software map pointing at them:

```
continuous_waves_and_the_spindown_limit.md      continuous waves
coherent_and_semicoherent_searches.md           continuous waves
hellings_downs_correlation.md                   pulsar timing
pulsar_timing_residuals_and_noise.md            pulsar timing
```

**Every orphan in that layer was continuous waves or pulsar timing.** The repository knew
the physics and had no code for it. `stochastic_background_detection.md` had one tenuous
link. Those four files are now covered, which is what this batch was for.
