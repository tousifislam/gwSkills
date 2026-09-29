---
name: FastEMRIWaveforms
description: >
  Fast, accurate extreme-mass-ratio inspiral waveforms on CPU or GPU, assembled from
  interchangeable trajectory, amplitude, mode-selection and summation modules. Load
  this before generating an EMRI waveform, choosing between the flux-driven and
  post-Newtonian AAK models, or planning a GPU run. Covers the modular pipeline that
  makes swapping a module possible, the separate CUDA wheels, and the downloaded data
  files the flux models require.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling, perturbation_theory, lisa]
package: few
mapped_against: "FastEMRIWaveforms repository state of 2026-09-01, branch master"
repository: https://github.com/BlackHolePerturbationToolkit/FastEMRIWaveforms
repository_access: public
pypi: https://pypi.org/project/fastemriwaveforms/
documentation: https://bhptoolkit.org/FastEMRIWaveforms/
related: [bhptoolkit, KerrGeoPy, BHPTNRSurrogate, gwsurrogate]
knowledge:
  - knowledge/03_waveform_modelling/modelling_approach_domains.md
  - knowledge/04_black_holes/kerr_geodesics_and_the_carter_constant.md
  - knowledge/03_waveform_modelling/lisa_analysis_regime.md
---

# FastEMRIWaveforms

EMRI waveforms fast enough for parameter estimation. The import name is `few`, not the
package name.

`skills/knowledge/03_waveform_modelling/modelling_approach_domains.md` places EMRI modelling
in perturbation theory's regime, not post-Newtonian or numerical relativity's. The target is
the LISA band of `skills/knowledge/03_waveform_modelling/lisa_analysis_regime.md`.

A member of the [Black Hole Perturbation Toolkit](../bhptoolkit/SKILL.md).

## Links

| | |
|---|---|
| Repository | https://github.com/BlackHolePerturbationToolkit/FastEMRIWaveforms |
| PyPI | https://pypi.org/project/fastemriwaveforms/ |
| Documentation | https://bhptoolkit.org/FastEMRIWaveforms/ |
| Toolkit | https://bhptoolkit.org/tools/ |

## Entry point

```python
from few.waveform import GenerateEMRIWaveform

gen = GenerateEMRIWaveform("FastKerrEccentricEquatorialFlux")
h = gen(M, mu, a, p0, e0, x0, dist, qS, phiS, qK, phiK,
        Phi_phi0, Phi_theta0, Phi_r0, T=1.0, dt=10.0)
```

`GenerateEMRIWaveform` fixes one calling signature across every model, so swapping the
waveform class does not change your code.

## The models

| Class | Background | Driver |
|---|---|---|
| `FastKerrEccentricEquatorialFlux` | Kerr, eccentric, equatorial | flux-driven |
| `FastSchwarzschildEccentricFlux` | Schwarzschild, eccentric | flux-driven |
| `FastSchwarzschildEccentricFluxBicubic` | as above, bicubic amplitude interpolation | flux-driven |
| `SlowSchwarzschildEccentricFlux` | Schwarzschild, eccentric | flux-driven, direct sum |
| `Pn5AAKWaveform` | generic Kerr inclination | 5PN augmented analytic kludge |

The flux models and the AAK model are different physics. Flux-driven trajectories are
perturbation theory; `Pn5AAKWaveform` is a
post-Newtonian kludge covering generic inclination that the flux models do not.
Choosing it for coverage means accepting kludge accuracy.

## The four-stage pipeline

A waveform is assembled from four interchangeable stages, each a subpackage:

```
trajectory  ->  amplitude  ->  mode selection  ->  summation
```

| Stage | Subpackage | What it does |
|---|---|---|
| trajectory | `few.trajectory` | integrate the inspiral ODE, `KerrEccEqFlux`, `SchwarzEccFlux`, `PN5` |
| amplitude | `few.amplitude` | mode amplitudes, by 2-D interpolation or a neural network |
| selection | `few.utils.modeselector` | drop modes below a power threshold |
| summation | `few.summation` | sum modes to a waveform, time or frequency domain |

An EMRI has thousands of modes and the selector discards those below a tolerance; that
tolerance sets the trade between speed and accuracy.

Each stage is configured through `inspiral_kwargs`, `amplitude_kwargs` and
`sum_kwargs` passed to the waveform class.

## Conventions and traps

**Import as `few`.** `pip install fastemriwaveforms`, then `import few`.

**GPU support is a different wheel.** `pip install fastemriwaveforms-cuda12x` or
`-cuda13x`, matched to the CUDA version `nvidia-smi` reports. The plain wheel has no GPU
path.

**The flux models need downloaded data files.** `few.files` manages a registry and a
file manager; trajectory and amplitude data are fetched rather than shipped. A first
run in a fresh or offline environment may block.

**`x0` follows the toolkit convention** of `cos(inclination)`, matching
[`KerrGeoPy`](../KerrGeoPy/SKILL.md). It is not an angle.

**Angles come in two frames.** `(qS, phiS)` are the sky position and `(qK, phiK)` the
spin orientation, both in the solar-system frame; `(Phi_phi0, Phi_theta0, Phi_r0)`
are the three initial orbital phases, one per fundamental frequency of
`skills/knowledge/04_black_holes/kerr_geodesics_and_the_carter_constant.md`.

**`T` is in years and `dt` in seconds** in the standard calling convention. Mixing
them gives an unflagged factor of `3.15e7`.

**Cite per module.** `few.cmd.citations` and `few.utils.citations` list the references
each module carries; citing the top-level paper alone under-cites the model used.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

Mapped by reading the repository at its `master` branch on 2026-09-01, not by running
an installed copy: no behaviour here is verified by execution, and the compiled and
optionally CUDA components cannot be characterised from source. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md), and start from
`few.waveform.waveform` where the model classes live.
