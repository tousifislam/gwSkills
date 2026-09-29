---
name: GWFish
description: >
  Fisher-matrix forecasts for detector networks, with Earth rotation and detector motion
  included for long signals, and sky-localization areas as a primary output. Load this
  before forecasting a network, estimating localization, or comparing against another
  Fisher code. Covers the SVD inversion that exists because Fisher matrices are
  ill-conditioned, the detector definitions in a YAML file rather than in code, and the
  duty factor that most forecasts forget.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [forecasting, multimessenger]
package: GWFish
mapped_against: "GWFish at commit 5a19d3b, 2026-04-20, read 2026-09-02"
repository: https://github.com/janosch314/GWFish
repository_access: public
pypi: https://pypi.org/project/GWFish/
documentation: https://gwfish.readthedocs.io
related: [gwfast, gwbench, lalsuite, pycbc, bilby]
knowledge:
  - knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md
  - knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md
  - knowledge/11_multimessenger/sky_localization_and_the_informative_non_detection.md
  - knowledge/01_fundamentals/gw_frequency_bands.md
---

# GWFish

Harms and collaborators' `GWFish` computes Fisher-matrix forecasts for detector networks.
Against `gwfast` and `gwbench` it models detector motion during long signals through an
ephemeris, and makes sky-localization area a first-class output rather than a derived
quantity.

`skills/knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md`
establishes when the approximation holds, and
`skills/ideas/data_analysis/high_snr_parameter_estimation.md` derives the counterintuitive
result that it gets better at high signal-to-noise ratio.

## Links

| | |
|---|---|
| Repository | https://github.com/janosch314/GWFish |
| PyPI | https://pypi.org/project/GWFish/ |
| Documentation | https://gwfish.readthedocs.io |

## Entry point

```python
from GWFish.modules import detection, fishermatrix

network = detection.Network(["ET", "CE1"], detection_SNR=(0., 8.))
detection.projection(parameters, network, ...)
errors, network_snr = fishermatrix.compute_network_errors(network, parameters, ...)
```

`fishermatrix.analyze_and_save_to_txt` is the batch driver most forecasts use.

## Conventions and traps

**Detectors live in `detectors.yaml`, not in Python.** Each entry carries latitude,
longitude, `opening_angle`, `azimuth`, a PSD file, `fmin`, `fmax`, a `detector_class` and a
`duty_factor`. Editing the YAML changes every forecast, and reading it shows what a
published forecast assumed.

**Opening angle.** ET's entry is `np.pi / 3`, sixty degrees, the triangular geometry.
`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md` derives that
this makes the sky-averaged response `sin^2(zeta)/5 = 3/20` rather than `1/5`, a `33 %`
overestimate if the familiar value is used. The YAML matches the knowledge file; a hand-rolled forecast usually does not.

**`duty_factor` is easy to leave at one.** ET's default is
`0.85`. A network forecast that assumes perfect uptime overstates the coincident detection
rate, and the effect compounds across detectors.

**The Fisher matrix is inverted by SVD.** `invertSVD` in `fishermatrix.py` addresses the
problem that makes `gwfast`'s `fisherTools` large: a near-degenerate network gives a Fisher
matrix whose naive inverse is meaningless. Check the inversion diagnostics rather than the
covariance.

**Sky localization has two functions.** `sky_localization_area` gives an area;
`sky_localization_percentile_factor` converts between confidence levels. Comparing a `90 %`
area to someone else's `50 %` introduces a factor unrelated to the network.

**Derivatives are taken in the frequency domain after an FFT of time-domain derivatives**,
via `fft_derivs_at_detectors` and the `Derivative` class. The waveform's own numerical
noise enters the Fisher matrix through that derivative, the reproducibility requirement
`skills/ideas/data_analysis/high_snr_parameter_estimation.md` derives.

**The ephemeris matters only for long signals**, where it is the reason to prefer this
code. For a short binary black hole merger it is an unnecessary cost.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). In brief: `modules/detection.py` holds the network
and projection, `modules/fishermatrix.py` the derivatives, the inversion and the network
errors, `modules/waveforms.py` the models, `modules/horizon.py` reach calculations,
`modules/ephemeris.py` detector motion, and `detectors.yaml` the configuration.

## Falling back to exploration

Mapped against commit `5a19d3b`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `GWFish/detectors.yaml` first, since it holds
the assumptions, then
`GWFish/modules/fishermatrix.py`.

Probe: compute the sky-averaged antenna response for ET from the YAML geometry and
confirm it is `3/20` rather than `1/5`. The repository's own `tests/test_localization.py`
and `tests/test_matrix_inversion.py` are the authors' checks; run them.
