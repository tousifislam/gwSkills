---
name: games-rapid-pe
description: >
  The reproduction package for GAMES, metric-based importance sampling that does full
  parameter estimation in seconds by precomputing how the prior volume maps onto a template
  bank. Load this for the method and its quoted sampling efficiencies, and note that the
  sampler itself lives in PyCBC: this repository is configuration, scripts and a
  precalculated mapping.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [parameter_estimation]
package: games-rapid-pe
mapped_against: "games-rapid-pe at commit f60badf, 2024-10-08, read 2026-09-02"
repository: https://github.com/gwastro/games-rapid-pe
repository_access: public
pypi: none
documentation: none
related: [pycbc, ligo.skymap, gwcelery, cogwheel, dot-PE, jim, RIFT, bilby]
knowledge:
  - knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md
  - knowledge/12_machine_learning/real_time_inference_for_neutron_star_mergers.md
  - knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md
  - knowledge/07_detection_and_inference/matched_filtering_optimality.md
---

# games-rapid-pe

The companion repository to "Robust, Rapid, and Simple Gravitational-wave Parameter
Estimation", arXiv:2410.05190. The method, GAMES, does full parameter estimation using
metric-based importance sampling: a proposal built from the same parameter-space metric
that template banks are laid out with.

The sampler is in [`../pycbc/SKILL.md`](../pycbc/SKILL.md), and
`example_bns/requirements.txt` pins `pycbc @ git+https://github.com/gwastro/pycbc.git@master`.
This repository holds the configuration, the driver scripts and the recipe for the
precalculated mapping.

## Links

| | |
|---|---|
| Repository | https://github.com/gwastro/games-rapid-pe |
| PyPI | not on PyPI |
| Documentation | none; two `README.txt` files and the paper |

The licence is Creative Commons Attribution-ShareAlike 3.0 United States, a content
licence rather than a software one. Check with the authors before vendoring code from it.

## Method and sampling efficiency

`skills/knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md`:
importance sampling is only as good as the proposal, and efficiency decides whether it is
usable.

GAMES builds its proposal from the parameter-space metric, the same object that sets
template-bank spacing, so the proposal is dense where the likelihood changes fast. The
expensive part, mapping the prior volume onto a bank that tiles it, is precomputed once and
reused, so an individual event takes seconds.

Reported effective sampling efficiencies, from the paper's abstract:

| Case | Efficiency |
|---|---|
| Aligned-spin binary neutron stars, majority of sources | `35%` |
| Binary black holes, full 15-dimensional space, two LIGO detectors | `20%` |
| Binary black holes, three comparable detectors | `9%` |

The paper notes the 15-dimensional result as surprising. Efficiency falls as detectors are
added: more detectors mean a tighter, more structured likelihood that a fixed proposal
matches less well.

Quote the efficiency alongside any speed claim. A fast sampler at low efficiency produces
few independent samples, and `importance_sampling_and_the_sample_efficiency.md` derives why
the effective sample size, not the wall-clock time, is the figure of merit.

## Conventions and traps

**Two stages, only the second fast.** `precalc_mapping/` builds a template bank over the
prior volume, `bank.sh` and `bank.ini`, then precalculates the mapping, `map.py` and
`map.sh`. This expensive stage is done once per prior volume; changing the prior
invalidates the mapping.

**Downloaded mapping.** `example_bns/get.sh` fetches the mapping file via `gdown`, from
Google Drive, rather than building it. A Drive-hosted artefact is not archival.

**Simulated signal.** `run.sh` calls `pycbc_create_injections`, and PyCBC Inference
generates simulated data internally. `test1.png` is an injection recovery, not an event
analysis.

**Marginalized parameters.** Step 4 of `run.sh` runs a separate script to recover
parameters the sampler marginalized over. Samples straight from the sampler are not the
full posterior; skipping the reconstruction gives a posterior missing dimensions.

**`OMP_NUM_THREADS=1`.** Set at the top of `run.sh` to avoid thread oversubscription when
the parallelism is at a higher level; the paper claims the method is trivially parallel.

**O3 PSD.** `o3asd.txt` and `o3psd.txt` are shipped. Efficiencies are conditional on the
noise curve: a different sensitivity changes the likelihood's structure and therefore the
proposal's match.

**PyCBC `master`.** Pinned to `master`, not a release. The repository is from 2024-10-08
and PyCBC's master has moved, so pin a contemporaneous PyCBC commit.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

This map describes commit `f60badf`; where the code disagrees, the code wins. Follow the
protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read `precalc_mapping/map.py`, the
method's one piece of real code here, then `example_bns/run.sh` for the sequence.

Probe: run the BNS example and record the effective sample size, not the wall clock.
Compare it against the paper's `35%`; unlike the runtime, it transfers to your own prior
volume.
