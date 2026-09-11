---
name: gwfast
description: >
  Fisher information matrix forecasts for third-generation detector networks, in JAX
  with automatic differentiation, plus a population layer for hyperparameter forecasts
  and a stochastic layer. Load this before forecasting a detector network, computing a
  Fisher matrix, or estimating sky localisation areas. Covers the parameter set and its
  units, why the Fisher inverse needs its condition number checked, and the derivative
  paths that give different answers.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [forecasting]
package: gwfast
mapped_against: "gwfast 1.1.2, commit 8488749, 2025-07-09, read 2026-09-02"
repository: https://github.com/CosmoStatGW/gwfast
repository_access: public
pypi: https://pypi.org/project/gwfast/
documentation: https://gwfast.readthedocs.io
related: [WF4Py, CHIMERA, bilby, pycbc, gwBenchmarks]
knowledge:
  - knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md
  - knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md
  - knowledge/07_detection_and_inference/hierarchical_population_inference.md
  - knowledge/07_detection_and_inference/stochastic_background_detection.md
---

# gwfast

The CosmoStatGW group's `gwfast` computes **Fisher information matrices for
gravitational-wave detector networks using JAX automatic differentiation** rather than
finite differences. It is built for forecasting: give it
a catalogue of events and a network, and it returns signal-to-noise ratios, Fisher
matrices, covariance matrices and localisation areas for all of them at once.

Reference: Iacovelli *et al.* (2022), arXiv:2207.06910.

**The Fisher matrix is an approximation with a known failure mode**, and this package
is unusually honest about it: `fisherTools.py` exists mostly to check whether the
inverse can be trusted. `skills/knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md`
establishes when the approximation holds, and
`skills/ideas/data_analysis/high_snr_parameter_estimation.md` derives the
counterintuitive result that it gets **better** at high signal-to-noise ratio, not
worse.

## Links

| | |
|---|---|
| Repository | https://github.com/CosmoStatGW/gwfast |
| PyPI | https://pypi.org/project/gwfast/ |
| Documentation | https://gwfast.readthedocs.io |

Install with `pip install gwfast`. JAX is installed separately for the CPU, GPU or TPU
backend you want.

## Entry point

```python
from gwfast.signal import GWSignal
from gwfast.network import DetNet

signal = GWSignal(wf_model, psd_path=..., detector_shape="L", ...)
net = DetNet({"ET": signal1, "CE": signal2})

snrs = net.SNR(events)
fishers = net.FisherMatr(events)
```

`GWSignal` is one detector, L-shaped or triangular. `DetNet` is a dictionary of them
and gives network quantities. `events` is a dictionary of arrays, one entry per
parameter, exactly as in [`../WF4Py/SKILL.md`](../WF4Py/SKILL.md).

## Conventions and traps

**The parameter vector is fixed and long.** `GWstrain` takes
`Mc, eta, dL, theta, phi, iota, psi, tcoal, Phicoal, chiS, chiA, chi1x, chi2x, chi1y,
chi2y, LambdaTilde, deltaLambda, ecc`. Several flags reinterpret it: `is_m1m2`,
`is_chi1chi2`, `is_prec_ang`, `is_Lam1Lam2`. **The same array means different things
depending on those flags**, so read them before trusting a Fisher matrix's parameter
ordering, and remember that the ordering is what makes a covariance matrix
interpretable.

**Sky position is `(theta, phi)`, not right ascension and declination.**
`_ra_dec_from_th_phi` does the conversion, so both conventions exist inside the
package. Mixing them puts the source in the wrong place, and
`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md` covers what
the antenna response does with that.

**`tcoal` is in days as a fraction of a GPS day in parts of the interface.** Check
against `gwfastUtils.py` before assuming seconds.

**There are three derivative paths and they do not have to agree.**
`_SignalDerivatives` can use automatic differentiation, analytical derivatives via
`_AnalyticalDerivatives`, or finite differences via `computeDerivFinDiff` with
`numdifftools`. **A Fisher matrix is only as good as its derivatives**, and disagreement
between the three is the cheapest available diagnostic.

**Always check the condition number before inverting.** `fisherTools.py` provides the
inversion error and condition number utilities, and for a near-degenerate network the
Fisher inverse is meaningless while still being a matrix. This is the numerical face of
the degeneracy argument in
`skills/knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md`.

**Detector geometry is hard-coded in `gwfastGlobals.py`.** The `detectors` dictionary
carries latitudes, longitudes and arm orientations. Compare against `lal`'s stored
values before mixing results from the two, since
`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md` records a
1000 km discrepancy in the published formula for the same quantity.

**The bundled PSDs are a library, not a default.** `psds/` carries Einstein Telescope
designs, Cosmic Explorer, LVC O1 to O3 and the observing-scenarios curves. A forecast
is only meaningful with its PSD named.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `signal.py` is one detector,
`network.py` is a network, `waveforms.py` holds the models including LAL and TEOBResumS
wrappers, `fisherTools.py` is the covariance and sanity-checking layer, `population/`
does hyperparameter forecasts, and `stochastic/` the background.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map
describes `gwfast 1.1.2`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md):
read `gwfast/signal.py` for the `GWSignal` surface, then `network.py`, then
`fisherTools.py` before believing any inverse. Check the version with

```python
import gwfast
print(gwfast.__version__)
```

`NEW_FEATURES.md` at the repository root lists what was added after the 2022 paper, so
read it before assuming the paper describes the code. A good probe: compute a
single-detector signal-to-noise ratio for a fiducial binary and compare against a
`pycbc` matched-filter calculation with the same PSD.
