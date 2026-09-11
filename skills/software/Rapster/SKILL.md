---
name: Rapster
description: >
  Rapid population synthesis for compact object coalescences and tidal disruptions in
  dense star clusters: cluster evolution, stellar evolution to compact remnants, three-body
  binary formation, two-body GW capture, exchanges, Kozai-Lidov triples, and accretion.
  Load this for cluster dynamical formation channels or merger rates from dense clusters.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [populations]
package: rapster
mapped_against: "rapster 2.10.3, repository state of 2026-06-29"
repository: https://github.com/Kkritos/Rapster
repository_access: public
pypi: none
documentation: repository Example/
related: [cBHBd, fastcluster_open, gwGenealogy]
---

# Rapster

One of three cluster dynamics codes in this tree. `Rapster` is the most granular about
formation channels: three-body binary formation, two-body GW capture, exchange
interactions and Kozai-Lidov triples are separate modules, so the relative contribution
of each channel is a direct output rather than an inference.

## Links

| | |
|---|---|
| Repository | https://github.com/Kkritos/Rapster |
| PyPI | not on PyPI |
| Install | clone and `pip install -e .` |
| Import | `import rapster` |
| Documentation | `Example/` in the repository |
| Key papers | [2210.10055](https://arxiv.org/abs/2210.10055), [2212.06845](https://arxiv.org/abs/2212.06845), [2306.11088](https://arxiv.org/abs/2306.11088) |

## What it is for

| Task | Where to go |
|---|---|
| Run a cluster simulation | `run_cluster.run_cluster(config_file=...)` |
| The evolution loop | `cluster_evolution.py` |
| Stellar evolution to remnants | `stellar_evolution.py` (SEVN, Fryer prescriptions), `remnant.py` |
| Formation channels | `three_body_binary.py`, `two_body_capture.py`, `exchanges.py` |
| Triples | `triples.py` (Kozai-Lidov) |
| Tidal disruptions | `tidal_disruptions.py` |
| Post-run analysis and plots | `analyze_cluster.py`, `plot_cluster.py` |

## Minimal use

```python
from rapster.run_cluster import run_cluster
run_cluster(config_file="params.ini")

from rapster.analyze_cluster import analyze_cluster
results = analyze_cluster(output_dir="./output")
```

## Conventions and traps

- Population synthesis output is a random draw. Two runs with the same `params.ini` and
  different seeds give different rates; record the seed and the number of realisations.
- The supernova prescription (`Fryer12` variants, `SEVN`) sets the black hole mass
  spectrum, including where the pair-instability gap falls. Rates are more sensitive to
  that choice than to most cluster parameters.
- `Rapster` has been observed to pin `numpy` and `scipy` versions tightly enough to
  conflict with a general GW environment, and to be installed `--no-deps` as a result.
  When installed that way its dependency set is unverified.
- Note the mismatch between repository name (`Rapster`) and import name (`rapster`). It
  is not published on PyPI under either name; install it from a checkout.

## Structure

`CODEMAP.md` in this directory maps the evolution loop and each formation channel module.

## Falling back to exploration

Mapped against **rapster 2.10.3** (repository state of 2026-06-29).

```python
import rapster
print(getattr(rapster, "__version__", "?"), rapster.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something. The `Example/` directory is the fastest statement of the current
input-file format, which changes more often than the module layout.
