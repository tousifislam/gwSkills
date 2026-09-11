---
name: gwGenealogy
description: >
  Binary black hole population phenomenology organised around one question: does the
  recoil kick eject the merger remnant from its host, and if not, can it merge again.
  Covers stellar collapse to a 1G black hole pool, spin and mass sampling, remnant mass,
  spin and kick via several models, host escape velocities, hierarchical merger chains,
  seed growth toward IMBH scales, and retention probability grids. Load this for
  hierarchical mergers, retention fractions, IMBH seed growth, or LVK population draws.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [populations, ringdown_and_remnants]
package: gwGenealogy
mapped_against: "gwGenealogy 0.1.0, repository state of 2026-06-13"
repository: https://github.com/tousifislam/gwGenealogy
repository_access: public
pypi: https://pypi.org/project/gwGenealogy/
documentation: https://tousifislam.com/gwGenealogy/
related: [gwModels, Rapster, cBHBd, fastcluster_open, gw_remnant]
---

# gwGenealogy

A layered population code: `utils` (math primitives), then `binaries` (BBH objects and
remnant physics), `stellar` (the first-generation BH pool) and `hosts` (environments and
escape speeds), then `core`, which is the science: hierarchical mergers in a cluster,
Monte Carlo seed growth, and retention probability grids.

The through-line is that a merger remnant receives a recoil kick, and whether that kick
exceeds the host escape velocity decides everything downstream.

## Links

| | |
|---|---|
| Repository | https://github.com/tousifislam/gwGenealogy |
| PyPI | https://pypi.org/project/gwGenealogy/ |
| Install | `pip install gwGenealogy` |
| Import | `import gwGenealogy` |
| Documentation | https://tousifislam.com/gwGenealogy/ |
| Key papers | [2511.11536](https://arxiv.org/abs/2511.11536), [2601.18986](https://arxiv.org/abs/2601.18986), [2603.10170](https://arxiv.org/abs/2603.10170), [2604.04546](https://arxiv.org/abs/2604.04546) |

## What it is for

| Task | Where to go |
|---|---|
| Hierarchical mergers in one cluster | `core.hierarchical.HierarchicalMergersInCluster` |
| Hierarchical mergers, cluster population | `core.hierarchical.HierarchicalMergersInClusterPopulation` |
| Seed growth to IMBH | `core.seed_growth.MonteCarloBHSeedGrowth`, `IMBHFormationProbability` |
| Retention probability over (q, chi, v_esc) | `core.retention.BBHRetentionProbabilityOverChiq` |
| Remnant mass, spin, kick | `binaries.bbh_remnant.BBHRemnant` |
| Draw from an LVK population | `binaries.bbh_gwtc.sample_gwtc_population` (gwtc3/4/5) |
| 1G BH masses from stellar collapse | `stellar.sample_1g_bh_masses_from_stellar_collapse` |
| Escape velocity of a host | `hosts.star_clusters.Mcl_rh_to_vescape`, `hosts.plummer.PlummerCluster` |
| Escape-speed distributions by environment | `hosts.host_retention` (GC, NSC, EG, DG, MW, M31) |

## Minimal use

```python
from gwGenealogy.core.hierarchical import HierarchicalMergersInCluster

sim = HierarchicalMergersInCluster(Mcl=1e6, rh=1.0, Z=0.0002, max_gen=5, seed=42)
data = sim.simulate()
sim.plot_generations(data)
```

## Conventions and traps

- **The kick model choice dominates the answer.** `BBHRemnant` accepts several
  (`gwmodel` IW2025 flow, `hlz`, `sur7dq4remnant`) and they differ enough to move
  retention fractions by factors. Never report a retention number without naming the
  kick model and the spin distribution, since retention is far more sensitive to
  `chi_max` than to masses.
- Generation convention: `remnant_gen = max(parent_gen1, parent_gen2) + 1`. Only remnants
  with `kick < v_esc` survive into the next generation.
- `gwModels` is a hard dependency (the remnant formulas live there). `surfinBH` is
  optional and lazily imported; the `sur*` model names require it.
- Escape velocity is specified either as `(Mcl, rh)` or directly as `v_esc`, and
  `evolve_v_esc=True` requires the former. The 1G mass pool has a three-way priority:
  explicit `m_pool`, then `(m_min, m_max, imf)`, then `Z` via stellar collapse.
- The GWTC population sampler ships its own hyperparameter data under
  `binaries/data/`, and `mode` selects between the posterior predictive distribution,
  the hyperparameter mean, and a single draw. These are different objects; `ppd` is the
  default and is usually what a population plot should show.
- Cosmology is fixed: Planck 2018 flat LambdaCDM, `H0 = 67.4`, `Om0 = 0.315`.

## Structure

`CODEMAP.md` in this directory carries a full symbol index with signatures, the
dependency graph between layers, and the end-to-end data flow from IMF to hierarchical
growth.

## Falling back to exploration

Mapped against **gwGenealogy 0.1.0** (repository state of 2026-06-13).

```python
import gwGenealogy
print(getattr(gwGenealogy, "__version__", "?"), gwGenealogy.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something. This map lists what was found; it never proves what is absent.
