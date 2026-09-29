---
name: gwbench
description: >
  Fisher forecasts with three interchangeable derivative routes, symbolic, numerical and
  analytic, and a built-in Cutler-Vallisneri waveform-systematic bias calculation. Load
  this before a network forecast, and especially before claiming a forecast is free of
  waveform systematics. Covers the three antenna-pattern backends, the derivative route
  that changes the answer, and the bias machinery most Fisher codes do not have.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [forecasting]
package: gwbench
mapped_against: "gwbench at commit 4a591ba, 2026-07-09, read 2026-09-02"
repository: https://gitlab.com/sborhanian/gwbench
repository_access: public
pypi: https://pypi.org/project/gwbench/
documentation: repository README and https://gwbench.readthedocs.io
related: [gwfast, GWFish, lalsuite, pycbc, bilby]
knowledge:
  - knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md
  - knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md
  - knowledge/03_waveform_modelling/waveform_accuracy_requirements.md
  - knowledge/07_detection_and_inference/degeneracy_removing_coordinates_and_folding.md
---

# gwbench

Borhanian's `gwbench` computes Fisher forecasts for detector networks. Its advantage over
the other two mapped Fisher codes is `reset_cutler_vallisneri_bias`: it implements the
Cutler-Vallisneri formalism for the systematic parameter bias induced by using an
approximate waveform, alongside the statistical error.

That is the quantity
`skills/ideas/waveform_modelling/waveform_systematics_at_high_snr.md` derives grows linearly
with signal-to-noise ratio, and
`skills/pitfalls/parameter_estimation/waveform_systematics_as_parameter_bias.md` warns
about. Most Fisher forecasts report only the statistical half; this package reports both.

## Links

| | |
|---|---|
| Repository | https://gitlab.com/sborhanian/gwbench |
| PyPI | https://pypi.org/project/gwbench/ |
| Documentation | https://gwbench.readthedocs.io |

## Entry point

```python
from gwbench import network

net = network.Network("CE-40_C+CE-40_S+ET_ET1")
net.set_wf_vars(wf_model_name="tf2")
net.set_net_vars(f=..., inj_params=..., deriv_symbs_string=..., conv_cos=..., conv_log=...)
net.calc_wf_polarizations_derivs_num()
net.calc_det_responses_derivs_num()
net.calc_snrs()
net.calc_errors()
```

The `Network` object accumulates state through `set_*` and `calc_*` calls, and the
`reset_*` methods clear that sticky state.

## Conventions and traps

**Antenna-pattern backends.** `antenna_pattern_np.py`, `antenna_pattern_sp.py` and
`antenna_pattern_jx.py` are the numpy, sympy and jax versions. The symbolic one makes
analytic derivatives possible and also makes the setup slow, so choosing a backend is
choosing a derivative route.

**Derivative routes.** `wf_derivatives_sym.py` differentiates symbolically,
`wf_derivatives_num.py` numerically, and `analytic_derivatives.py` uses closed forms where
they exist, and the three can disagree. A Fisher matrix is only as good as its derivatives,
and comparing the routes is the cheapest available check on a forecast. The
[`../gwfast/SKILL.md`](../gwfast/SKILL.md) map records the same caution for its three
routes.

**Coordinate conversions.** `conv_cos` and `conv_log` change the parameters, not the
presentation. Fisher errors
depend on the coordinates: forecasting in `log(distance)` and in `distance` gives different
matrices and different conditioning. `skills/knowledge/07_detection_and_inference/degeneracy_removing_coordinates_and_folding.md`
explains why this helps; two forecasts in different coordinates are not directly
comparable.

**Network label.** The `Network` label string encodes the network. A string such as
`CE-40_C+CE-40_S+ET_ET1` names detectors, technologies and locations;
`set_network_and_detectors_from_label` parses it. A typo produces a different network
rather than an error, so read back `net.detectors`.

**Sticky state.** `reset_ant_pat_lpf_psds`, `reset_wf_polarizations`,
`reset_det_responses`, `reset_snrs`, `reset_errors` and `reset_cutler_vallisneri_bias`
clear results that a `Network` reused across configurations otherwise carries. Changing an
injection parameter without resetting gives the previous answer.

**Cutler-Vallisneri bias.** It needs two waveforms, the approximate one and a better one,
and is only as meaningful as the assumption that the second is right. It bounds the bias
from using model A instead of model B, not the bias from both being wrong, which is the
limitation `skills/ideas/waveform_modelling/waveform_systematics_at_high_snr.md` records.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). `network.py` and `multi_network.py` are the interfaces,
`detector.py` and `psd.py` the instruments, three `antenna_pattern_*.py` the responses,
three derivative modules the routes, `fisher_analysis_tools.py` the inversion and errors,
and `simulator.py` and `injections.py` the population drivers.

## Falling back to exploration

This map describes commit `4a591ba`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `gwbench/network.py` for the workflow, then
`gwbench/fisher_analysis_tools.py` before trusting any covariance, then whichever
derivative module you intend to use.

`example_scripts/` holds the authors' own runs, including a multi-network example, and
shows a correct call sequence. Probe: compute the same network's errors through the
numeric and the symbolic derivative routes and compare; their difference is the
forecast's derivative uncertainty.
