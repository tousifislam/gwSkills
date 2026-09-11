---
name: hasasia
description: >
  Hazboun's pulsar-timing-array sensitivity curves, built from the same timing-model
  projection and noise model a real analysis uses rather than from a scaling law. Load this
  to forecast what an array can reach, and to see the timing model's absorption of low
  frequency power as an explicit matrix rather than a caveat.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [pulsar_timing, forecasting]
package: hasasia
mapped_against: "hasasia at commit ffc835a, 2026-03-19, read 2026-09-02"
repository: https://github.com/Hazboun6/hasasia
repository_access: public
pypi: https://pypi.org/project/hasasia/
documentation: none
related: [enterprise, enterprise_extensions, PTMCMCSampler, gwfast, GWFish, gwbench]
knowledge:
  - knowledge/07_detection_and_inference/pulsar_timing_residuals_and_noise.md
  - knowledge/07_detection_and_inference/hellings_downs_correlation.md
  - knowledge/07_detection_and_inference/stochastic_background_detection.md
  - knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md
---

# hasasia

`hasasia` computes **pulsar-timing-array sensitivity curves**. Named for the Sumerian
saw-toothed weapon, and pronounced accordingly by nobody consistently.

**Its value is that it does not use a scaling law.** A PTA's sensitivity is not
`h ~ sigma / sqrt(N T)`, because the timing model has already removed some of the signal and
the pulsars have different, correlated noise. `hasasia` builds the sensitivity from the same
objects a real analysis uses.

## Links

| | |
|---|---|
| Repository | https://github.com/Hazboun6/hasasia |
| PyPI | https://pypi.org/project/hasasia/ |
| Documentation | none in-repo; `docs/` holds notebooks |

## The G matrix is the knowledge file, made explicit

`skills/knowledge/07_detection_and_inference/pulsar_timing_residuals_and_noise.md` derives
that **the timing model absorbs the signal**: fitting spin frequency, spin-down, position
and parallax removes power at precisely the low frequencies a gravitational-wave background
occupies, and a quadratic in time is exactly what a red signal looks like over a decade.

`hasasia` implements that as a projection:

| Function | Role |
|---|---|
| `G_matrix(designmatrix)` | **The projection orthogonal to the timing model** |
| `R_matrix(designmatrix, N)` | The residual-forming operator |
| `get_Tf(designmatrix, toas, ...)` | The **transmission function**: what fraction of power at each frequency survives |
| `get_NcalInv(psr, ...)` | Inverse noise-weighted, timing-model-projected covariance |

**The transmission function is the honest statement of the absorption.** It goes to zero at
the frequencies the timing model eats, and it is why a PTA sensitivity curve turns up at low
frequency rather than continuing to improve. **Reading a sensitivity curve without knowing
this produces forecasts that are too optimistic at exactly the frequencies of interest.**

## Conventions and traps

**Sensitivity is per pulsar and then combined**, and the combination is where the
correlation enters. `get_KIJ_Inv` and `get_KII_Inv` build cross- and auto-pulsar blocks, and
`get_NcalInv_IJ` the cross terms. **A background is detected through the correlation**, per
`hellings_downs_correlation.md`, so the cross terms are not a refinement.

**The default frequency range is very low.** `get_Tf` and `get_NcalInv` default to
`fmax = 2e-7` Hz, which is about one cycle per two months. **PTA frequencies are nanohertz**,
and carrying a ground-based intuition about `fmax` into these functions gives nonsense.

**Several Fisher-matrix routes are provided, and they are approximations of each other.**
`get_FIM_TMM`, `get_FIM_fastPTA_Approx`, `get_FIM_TMM_diag_approx` and
`get_FIM_fastPTA_diag_approx`. **The `diag_approx` variants neglect off-diagonal
correlations** between the background amplitude, its spectral index and the per-pulsar
noise, which is exactly where PTA parameters are degenerate.
`skills/knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md`
derives where the Fisher approximation fails; here you additionally choose how much of the
Fisher matrix to keep. **Report which variant produced a forecast.**

**Parts of the newer code use JAX**, `get_NcalInv_RRF` takes `jax.Array` arguments. **JAX
defaults to `float32`**, and a PTA covariance inversion at single precision is not
trustworthy: enable `jax_enable_x64` before using those paths, as with every JAX package in
this tree.

**`sim.py` builds simulated arrays**, which is how forecasts for future arrays are made, and
`forecast.py` drives them. **A forecast is only as good as the assumed per-pulsar noise**,
and that assumption is an input, not a measurement.

**`skymap.py` gives sky-dependent sensitivity**, since an array is not isotropic: it is most
sensitive along directions its pulsars sample well.

**`sensitivity_curves/` ships precomputed curves.** Convenient, and **they encode a
particular array and noise model**; check the provenance before plotting one against your
own prediction.

**This is a forecasting tool, not an analysis tool.** For inference use
[`../enterprise/SKILL.md`](../enterprise/SKILL.md). The two share concepts, and a
sensitivity curve is not a detection statement.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `ffc835a`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`sensitivity.py:G_matrix` and `get_Tf` first, because the transmission function is the
physics this package exists to get right.

A good probe: compute `get_Tf` for one pulsar and plot it against frequency. **The
suppression at the lowest frequencies is the timing model eating your signal**, and seeing
its shape once makes every PTA sensitivity curve legible afterwards.
