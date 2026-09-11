---
name: enterprise
description: >
  NANOGrav's pulsar-timing-array signal modelling library: builds the Gaussian-process and
  deterministic signal model for each pulsar and the correlated model across the array, and
  hands a likelihood to a sampler. Load this for any PTA analysis, and note the install trap,
  the package on PyPI called enterprise is a Django library and the one you want is
  enterprise-pulsar.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [pulsar_timing, parameter_estimation]
package: enterprise
mapped_against: "enterprise at commit b58b0c1, 2026-07-15, read 2026-09-02"
repository: https://github.com/nanograv/enterprise
repository_access: public
pypi: https://pypi.org/project/enterprise-pulsar/
documentation: https://enterprise.readthedocs.io/
related: [enterprise_extensions, PTMCMCSampler, hasasia, gwpopulation, bilby]
knowledge:
  - knowledge/07_detection_and_inference/pulsar_timing_residuals_and_noise.md
  - knowledge/07_detection_and_inference/hellings_downs_correlation.md
  - knowledge/07_detection_and_inference/stochastic_background_detection.md
  - knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md
---

# enterprise

`ENTERPRISE`, **Enhanced Numerical Toolbox Enabling a Robust PulsaR Inference SuitE**, is
NANOGrav's library for building pulsar-timing-array likelihoods. It is the modelling layer:
it turns a set of pulsar timing residuals plus a specification of their noise into a
likelihood, and leaves the sampling to something else.

`skills/knowledge/07_detection_and_inference/pulsar_timing_residuals_and_noise.md` and
`skills/knowledge/07_detection_and_inference/hellings_downs_correlation.md` are the two
knowledge files this implements, and **before this map they were the only files in layer 07
with no software pointing at them.**

## Links

| | |
|---|---|
| Repository | https://github.com/nanograv/enterprise |
| PyPI | https://pypi.org/project/enterprise-pulsar/ |
| Documentation | https://enterprise.readthedocs.io/ |

## The install trap, first

**`pip install enterprise` gets you a Django library.** The PyPI name `enterprise` belongs to
an unrelated package, "a bunch of libraries for building backend enterprise on django".

```bash
pip install enterprise-pulsar        # or conda install -c conda-forge enterprise-pulsar
```

**The import is still `import enterprise`**, which is what makes the mistake survivable long
enough to be confusing.

## What it models

**A PTA likelihood is a sum of Gaussian processes plus a timing model, and `signals/` is
that list.**

| Module | Models |
|---|---|
| `white_signals.py` | EFAC, EQUAD, ECORR: the per-observation noise |
| `gp_signals.py` | Red noise, the timing model, and the common signal, as Gaussian processes |
| `gp_priors.py` | Power-law and free-spectral priors on those processes |
| `gp_bases.py` | The Fourier basis the processes are expanded in |
| `deterministic_signals.py` | Individual sources, such as a single supermassive binary |
| `selections.py` | **Which observations a parameter applies to**, by backend or band |
| `anis_coefficients.py` | Anisotropic background expansions |
| `signal_base.py` | Composition, and the likelihood itself |

**`selections.py` is the module people underestimate.** Radio timing data is heterogeneous:
different receivers and backends have different noise, and a single EFAC across a pulsar is
usually wrong. Selections are how a parameter is split per backend, and **they multiply the
parameter count fast**.

**The timing model is a Gaussian process here, and that is the important modelling choice.**
`pulsar_timing_residuals_and_noise.md` derives that **the timing model absorbs the signal**:
fitting spin frequency and its derivative removes power at exactly the low frequencies a
gravitational-wave background lives at. `enterprise` handles this by marginalising over the
timing model analytically, as a Gaussian process with an effectively infinite prior, rather
than by fitting and subtracting. **That is why the absorbed power is accounted for rather
than silently lost**, and it is the technical reason PTA limits are stated the way they are.

## Conventions and traps

**A `Pulsar` can come from three backends.** `PintPulsar`, `Tempo2Pulsar` and `FeatherPulsar`,
dispatched by the `Pulsar()` factory. **PINT and TEMPO2 do not always agree**, and which one
produced the residuals is part of the analysis, not a detail. `FeatherPulsar` is the fast
serialised format.

**`libstempo` is needed for the TEMPO2 path and is a separate install.**

**The Fourier basis has a chosen number of components and a chosen lowest frequency**,
usually `1/T_span`. **The number of frequencies is a modelling choice that changes the
answer**, especially for the common red signal, and it is not a convergence parameter.

**Hellings-Downs is an overlap reduction function you supply**, not a default.
`hellings_downs_correlation.md` derives that the curve's fingerprint is a factor of two at
zero separation, and that **nothing weaker than the spatial correlation establishes a
gravitational-wave origin**. A common red process with no correlation is a different, and
much weaker, claim. The alternative curves live in
[`../enterprise_extensions/SKILL.md`](../enterprise_extensions/SKILL.md)'s `model_orfs.py`.

**`13/3` is the power-law index this all hangs on**, derived in
`pulsar_timing_residuals_and_noise.md` from Peters. A free-spectral fit that does not
recover something near it is evidence against a binary-driven background.

**`enterprise` does not sample.** Pair it with
[`../PTMCMCSampler/SKILL.md`](../PTMCMCSampler/SKILL.md), which is what the community uses,
and see `skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md`.

**Most real analyses are built with `enterprise_extensions`, not raw `enterprise`.** The
model numbers people quote, `2a`, `3a`, live there.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `b58b0c1`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`signals/signal_base.py` for how signals compose into a likelihood, then `gp_signals.py`.

A good probe: build the same pulsar's model with and without the timing-model Gaussian
process and compare the recovered red-noise amplitude. **The difference is the power the
timing model absorbs**, and layer 07 says why it has to be marginalised rather than
subtracted.
