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

The companion repository to **"Robust, Rapid, and Simple Gravitational-wave Parameter
Estimation"**, arXiv:2410.05190. The method, **GAMES**, does full parameter estimation using
**metric-based importance sampling**: a proposal built from the same parameter-space metric
that template banks are laid out with.

**This repository is not the sampler.** The sampler is in
[`../pycbc/SKILL.md`](../pycbc/SKILL.md), and `example_bns/requirements.txt` pins
`pycbc @ git+https://github.com/gwastro/pycbc.git@master`. **What is here is the
configuration, the driver scripts and the recipe for the precalculated mapping.**

## Links

| | |
|---|---|
| Repository | https://github.com/gwastro/games-rapid-pe |
| PyPI | not on PyPI |
| Documentation | none; two `README.txt` files and the paper |

**The licence is Creative Commons Attribution-ShareAlike 3.0 United States**, a content
licence rather than a software one. **Check with the authors before vendoring code from it**;
a CC licence on a code repository is usually a sign that reuse terms were not the intent
being expressed.

## The idea, and where the seconds come from

`skills/knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md` is
the knowledge file: importance sampling is only as good as the proposal, and **efficiency is
the number that decides whether it is usable**.

GAMES builds its proposal from the **parameter-space metric**, the same object that decides
template-bank spacing, so the proposal is dense where the likelihood changes fast. The
expensive part, mapping the prior volume onto a bank that tiles it, is **precomputed once**
and reused, which is why an individual event takes seconds.

**Reported effective sampling efficiencies**, from the paper's abstract:

| Case | Efficiency |
|---|---|
| Aligned-spin binary neutron stars, majority of sources | **`35%`** |
| Binary black holes, full 15-dimensional space, two LIGO detectors | `20%` |
| Binary black holes, three comparable detectors | `9%` |

**The 15-dimensional result is the surprising one**, and the paper says so. **Efficiency
falls as detectors are added**, which is the opposite of the usual intuition: more detectors
mean a tighter, more structured likelihood that a fixed proposal matches less well.

**Quote the efficiency alongside any speed claim.** A fast sampler at low efficiency is
producing few independent samples, and
`importance_sampling_and_the_sample_efficiency.md` derives why the effective sample size,
not the wall-clock time, is the figure of merit.

## Conventions and traps

**Two stages, and only the second is fast.** `precalc_mapping/` builds a template bank over
the prior volume, `bank.sh` and `bank.ini`, then precalculates the mapping, `map.py` and
`map.sh`. **That is the expensive stage and it is done once per prior volume.** Change the
prior and the mapping is invalid.

**The mapping file is downloaded, not built, in the example.** `example_bns/get.sh` fetches
it via `gdown`, from Google Drive. **A Drive-hosted artefact is not archival**, and the
example depends on it remaining there.

**The example analyses a simulated signal, not real data.** `run.sh` calls
`pycbc_create_injections`, and PyCBC Inference generates simulated data internally.
**`test1.png` is an injection recovery**, not an event analysis.

**Marginalized parameters are reconstructed afterwards.** Step 4 of `run.sh` runs a separate
script to recover parameters the sampler marginalized over. **Samples straight from the
sampler are not the full posterior**, and skipping the reconstruction gives a posterior
missing dimensions.

**`OMP_NUM_THREADS=1` is set at the top of `run.sh`.** As elsewhere, thread oversubscription
is a real problem when the parallelism is at a higher level; the paper's claim is that the
method is trivially parallel.

**The PSD is shipped and it is O3.** `o3asd.txt` and `o3psd.txt`. **Efficiencies are
conditional on the noise curve**, and a different sensitivity changes the likelihood's
structure and therefore the proposal's match.

**PyCBC is pinned to `master`, not a release.** The repository is from 2024-10-08 and PyCBC's
master has moved. **Expect to pin a contemporaneous PyCBC commit** rather than the current
one.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `f60badf`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`precalc_mapping/map.py`, which is the method's one piece of real code here, then
`example_bns/run.sh` for the sequence.

A good probe: run the BNS example and record the **effective** sample size, not the wall
clock. **Against the paper's `35%` that number is the honest check**, and it is the quantity
that transfers to your own prior volume while the runtime does not.
