---
name: lisaanalysistools
description: >
  Katz's LISA Analysis Tools, the environment the LISA stack is assembled in: sensitivity
  curves, detector and orbit models, data containers, source wrappers for massive binaries,
  EMRIs and galactic binaries, and the sampling machinery for a global fit. Load this to see
  how the pieces combine, and note that pip install lisatools gets an unrelated finance
  package.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [lisa, parameter_estimation]
package: lisaanalysistools
mapped_against: "LISAanalysistools at commit 3b0a949, 2026-05-05, read 2026-09-02"
repository: https://github.com/mikekatz04/LISAanalysistools
repository_access: public
pypi: https://pypi.org/project/lisaanalysistools/
documentation: https://mikekatz04.github.io/LISAanalysistools
related: [BBHx, fastlisaresponse, FastEMRIWaveforms, lisabeta, gwfast, bhptoolkit]
knowledge:
  - knowledge/03_waveform_modelling/lisa_analysis_regime.md
  - knowledge/03_waveform_modelling/waveform_accuracy_requirements.md
  - knowledge/07_detection_and_inference/hierarchical_population_inference.md
  - knowledge/07_detection_and_inference/stochastic_background_detection.md
---

# lisaanalysistools

A package for LISA data analysis tasks, including building the LISA Global Fit.
[`../BBHx/SKILL.md`](../BBHx/SKILL.md) and
[`../fastlisaresponse/SKILL.md`](../fastlisaresponse/SKILL.md) are components of it.

## The install trap, first

`pip install lisatools` gets "Tools for monitoring my Lifetime ISA portfolio", an unrelated
personal-finance package last released in 2023.

```bash
pip install lisaanalysistools        # the correct name
```

The import is `import lisatools`, so the mistake can go unnoticed until the first missing
attribute. The same trap exists for `enterprise` against `enterprise-pulsar` in
[`../enterprise/SKILL.md`](../enterprise/SKILL.md).

## Links

| | |
|---|---|
| Repository | https://github.com/mikekatz04/LISAanalysistools |
| PyPI | https://pypi.org/project/lisaanalysistools/ |
| Documentation | https://mikekatz04.github.io/LISAanalysistools |

## The global fit

`skills/knowledge/03_waveform_modelling/lisa_analysis_regime.md` gives three ways LISA
analysis differs from ground-based, and this package addresses the third: inference is a
joint fit. Sources overlap in time and frequency and do not separate; there is no "trigger"
to analyse in isolation.

The unit of analysis is the whole data stream, and `sources/` carries `bbh`, `emri` and `gb`
together because a global fit must model all of them at once, with the unresolved galactic
binaries forming a confusion foreground that is part of the noise for everything else.

`skills/ideas/data_analysis/` records the global fit as an open problem.

## Conventions and traps

**Noise model.** With `sensitivity.py` and `stochastic.py` the noise is not a fixed curve.
The galactic confusion foreground depends on how many binaries have been resolved and
removed, so sensitivity improves as the analysis proceeds. A LISA sensitivity curve is
conditional on an assumed subtraction level, and quoting one without that assumption is
incomplete. Compare [`../pygwb/SKILL.md`](../pygwb/SKILL.md), where an astrophysical
background is the signal; here it is also the noise.

**Instrument.** `detector.py` and `orbit_files/` fix it. Orbits are shipped here and consumed
by the response. Two analyses on different orbit files are not directly comparable.

**Data model.** `analysiscontainer.py` and `datacontainer.py` show how the package expects a
problem to be posed.

**Sampling.** `sampling/` carries `moves/`, a prior, a likelihood and stopping criteria, which
indicates an `eryn`-style sampler with reversible-jump moves. A global fit must sample over
the number of sources, not only their parameters, so the move set is the part to read.

**Diagnostics.** With a variable number of sources, convergence is harder to establish than
in fixed-dimension sampling, so `diagnostic.py` and
`skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md` apply
with extra force.

**Plug-in contract.** `sources/waveformbase.py` and `defaultresponse.py` define it. A new
source class implements that interface; this is how `BBHx` and `FastEMRIWaveforms` are
consumed rather than vendored.

**Tutorials.** `LATW/` is the LISA Analysis Tools Workshop material, tutorials rather than
library code, and the best on-ramp.

**GPU.** Expected for real work. The install instructions branch on CUDA version, and a global
fit on CPU is not realistic.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

This map describes commit `3b0a949`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): work through `LATW/` first, then read
`analysiscontainer.py`, then `sensitivity.py`.

A good probe: compute the sensitivity curve with the galactic foreground at two different
assumed subtraction levels. The gap is the part of LISA's sensitivity that depends on the
analysis rather than on the instrument, which has no ground-based analogue.
