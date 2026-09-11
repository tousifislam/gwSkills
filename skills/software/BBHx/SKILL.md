---
name: BBHx
description: >
  Katz's GPU-accelerated massive black hole binary waveforms and likelihoods for LISA:
  PhenomHM in the frequency domain, a fast frequency-domain LISA response, and a
  heterodyned likelihood, all device-agnostic. Load this for LISA massive-binary analysis,
  and note that its speed comes from evaluating on a sparse frequency grid and interpolating,
  which is a controlled approximation with a knob.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [lisa, waveform_modelling, parameter_estimation]
package: BBHx
mapped_against: "BBHx at commit a5838ae, 2025-12-17, read 2026-09-02"
repository: https://github.com/mikekatz04/BBHx
repository_access: public
pypi: https://pypi.org/project/bbhx/
documentation: https://mikekatz04.github.io/BBHx/
related: [lisaanalysistools, fastlisaresponse, FastEMRIWaveforms, lisabeta, phenomxpy, gwfast]
knowledge:
  - knowledge/03_waveform_modelling/lisa_analysis_regime.md
  - knowledge/03_waveform_modelling/multibanding_and_the_phase_curvature.md
  - knowledge/03_waveform_modelling/phenomenological_construction.md
  - knowledge/03_waveform_modelling/waveform_accuracy_requirements.md
---

# BBHx

**GPU/CPU-agnostic massive black hole binary waveforms and likelihood computations, designed
for LISA data analysis.** Implements arXiv:2005.01827 and arXiv:2111.01064.

**It is part of the LISA Analysis Tools environment**, and the README says so; see
[`../lisaanalysistools/SKILL.md`](../lisaanalysistools/SKILL.md) for the surrounding package.

## Links

| | |
|---|---|
| Repository | https://github.com/mikekatz04/BBHx |
| PyPI | https://pypi.org/project/bbhx/ |
| Documentation | https://mikekatz04.github.io/BBHx/ |

## Four modules, and the split is the design

| Module | Role |
|---|---|
| `waveforms/` | `phenomhm.py`, `ringdownphenomd.py`: the source waveform |
| `response/` | `fastfdresponse.py`: the LISA instrument response, in frequency domain |
| `waveformbuild.py` | Combines the two into an observable |
| `likelihood.py` | The likelihood, including the heterodyned form |

**The modularity is deliberate and the README says why**: waveform and response improve
independently. **Swapping one does not require touching the other.**

## Where the speed comes from, and what it costs

**This is the thing to understand before trusting a result.** LISA massive-binary signals
last months and are sampled at high frequency resolution, so a dense frequency grid is
enormous. BBHx evaluates the waveform on a **sparse grid and interpolates**, which is the
same idea as
`skills/knowledge/03_waveform_modelling/multibanding_and_the_phase_curvature.md`: the grid
you need thins as the eleven-sixths power of frequency because the phase curvature falls.

**The interpolation is a controlled approximation with a setting**, and the setting is
yours. `waveform_accuracy_requirements.md` gives the target: for LISA massive binaries at
`SNR 1000` with `O(10)` detections, the population mismatch target is of order `1e-7`.
**That is a demanding number, and the interpolation error must sit under it.** Check it
rather than assume it.

**The heterodyned likelihood is a second acceleration**, and it is the relative-binning idea:
the ratio of a candidate waveform to a fiducial one is smooth, so it can be summed on a
coarse grid. **It is accurate near the fiducial point and degrades away from it**, so a
heterodyned run must be seeded sensibly.

## Conventions and traps

**The waveform is PhenomHM**, a phenomenological frequency-domain model with higher modes.
`skills/knowledge/03_waveform_modelling/phenomenological_construction.md` records that a
Phenom accuracy figure is a property of the calibration region, not of the model, and
**LISA massive binaries sit at mass ratios and spins that ground-based calibration never
targeted**.

**`ringdownphenomd.py` alongside `phenomhm.py`** means the ringdown piece is separable, which
matters because the merger-ringdown dominates the LISA signal-to-noise for high-mass systems.

**The response is frequency-domain and fast, which is a different object from the
time-domain response.** [`../fastlisaresponse/SKILL.md`](../fastlisaresponse/SKILL.md) is the
generic time-domain response from the same author. **Use the fast frequency-domain one for
massive binaries and the time-domain one when the source or the orbit demands it**; they are
not interchangeable.

**TDI, not strain.** As with every LISA package, the observable is a time-delay
interferometry combination. Comparing a TDI amplitude to a strain amplitude is a category
error.

**GPU is optional and the API does not change.** `cutils/` carries the compiled kernels and
the package is device-agnostic, which is the selling point. **CPU runs are correct and much
slower**, and a study sized for a GPU will not fit on a laptop.

**Cite the constituent parts, not only the package.** The README asks for the two papers plus
the Zenodo record, and notes each class carries a `citation` attribute. **That attribute is
the reliable source** for what a given component owes.

**Build is CMake through `pyproject.toml`.** A source install needs a compiler and, for GPU,
CUDA.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `a5838ae`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`waveformbuild.py` first, because it is where waveform and response meet, then
`response/fastfdresponse.py`.

A good probe: generate one waveform on the sparse interpolated grid and again on a dense
grid, and compute the mismatch between them. **That number is the interpolation systematic**,
and `waveform_accuracy_requirements.md` says what it has to beat for the science you intend.
