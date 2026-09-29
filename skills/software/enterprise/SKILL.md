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

`ENTERPRISE`, Enhanced Numerical Toolbox Enabling a Robust PulsaR Inference SuitE, is
NANOGrav's library for building pulsar-timing-array likelihoods. It turns a set of pulsar
timing residuals plus a specification of their noise into a likelihood, and leaves the
sampling to something else.

It implements `skills/knowledge/07_detection_and_inference/pulsar_timing_residuals_and_noise.md`
and `skills/knowledge/07_detection_and_inference/hellings_downs_correlation.md`.

## Links

| | |
|---|---|
| Repository | https://github.com/nanograv/enterprise |
| PyPI | https://pypi.org/project/enterprise-pulsar/ |
| Documentation | https://enterprise.readthedocs.io/ |

## The install trap, first

`pip install enterprise` gets a Django library. The PyPI name `enterprise` belongs to an
unrelated package, "a bunch of libraries for building backend enterprise on django".

```bash
pip install enterprise-pulsar        # or conda install -c conda-forge enterprise-pulsar
```

The import is still `import enterprise`, so the wrong install is not caught at import.

## What it models

A PTA likelihood is a sum of Gaussian processes plus a timing model, and `signals/` holds
the components.

| Module | Models |
|---|---|
| `white_signals.py` | EFAC, EQUAD, ECORR: the per-observation noise |
| `gp_signals.py` | Red noise, the timing model, and the common signal, as Gaussian processes |
| `gp_priors.py` | Power-law and free-spectral priors on those processes |
| `gp_bases.py` | The Fourier basis the processes are expanded in |
| `deterministic_signals.py` | Individual sources, such as a single supermassive binary |
| `selections.py` | Which observations a parameter applies to, by backend or band |
| `anis_coefficients.py` | Anisotropic background expansions |
| `signal_base.py` | Composition, and the likelihood itself |

**Selections.** Radio timing data is heterogeneous: different receivers and backends have
different noise, and a single EFAC across a pulsar is usually wrong. `selections.py`
splits a parameter per backend, and the parameter count grows fast.

**Timing model as a Gaussian process.** `pulsar_timing_residuals_and_noise.md` derives
that the timing model absorbs the signal: fitting spin frequency and its derivative
removes power at exactly the low frequencies a gravitational-wave background occupies.
`enterprise` marginalises over the timing model analytically, as a Gaussian process with an
effectively infinite prior, rather than fitting and subtracting. The absorbed power is
therefore accounted for, which is the technical reason PTA limits are stated the way they
are.

## Conventions and traps

**Three `Pulsar` backends.** `PintPulsar`, `Tempo2Pulsar` and `FeatherPulsar`, dispatched
by the `Pulsar()` factory. PINT and TEMPO2 do not always agree, and which one produced the
residuals is part of the analysis. `FeatherPulsar` is the fast serialised format.

**`libstempo`.** Needed for the TEMPO2 path; a separate install.

**Fourier basis.** It has a chosen number of components and a chosen lowest frequency,
usually `1/T_span`. The number of frequencies is a modelling choice that changes the
answer, especially for the common red signal, and not a convergence parameter.

**Hellings-Downs.** An overlap reduction function you supply, not a default.
`hellings_downs_correlation.md` derives that the curve's fingerprint is a factor of two at
zero separation, and that nothing weaker than the spatial correlation establishes a
gravitational-wave origin. A common red process with no correlation is a much weaker
claim. The alternative curves live in
[`../enterprise_extensions/SKILL.md`](../enterprise_extensions/SKILL.md)'s `model_orfs.py`.

**`13/3`.** The power-law index, derived in `pulsar_timing_residuals_and_noise.md` from
Peters. A free-spectral fit that does not recover something near it is evidence against a
binary-driven background.

**No sampler.** Pair `enterprise` with
[`../PTMCMCSampler/SKILL.md`](../PTMCMCSampler/SKILL.md), the community default, and see
`skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md`.

**`enterprise_extensions`.** Most real analyses are built with it rather than raw
`enterprise`. The quoted model numbers, `2a`, `3a`, live there.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

This map describes commit `b58b0c1`; where the code disagrees, the code wins. Follow the
protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read `signals/signal_base.py` for how
signals compose into a likelihood, then `gp_signals.py`.

Probe: build the same pulsar's model with and without the timing-model Gaussian process and
compare the recovered red-noise amplitude. The difference is the power the timing model
absorbs, and `pulsar_timing_residuals_and_noise.md` gives why it must be marginalised
rather than subtracted.
