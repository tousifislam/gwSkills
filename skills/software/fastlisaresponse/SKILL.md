---
name: fastlisaresponse
description: >
  Katz's GPU-accelerated generic time-domain LISA response function, fast enough to sit
  inside a parameter estimation loop rather than be precomputed. Load this when the source is
  long-lived or the orbit matters, and note that its repository is named lisa-on-gpu while
  the package is fastlisaresponse.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [lisa]
package: fastlisaresponse
mapped_against: "fastlisaresponse at commit cf17d4a, 2026-03-18, read 2026-09-02"
repository: https://github.com/mikekatz04/lisa-on-gpu
repository_access: public
pypi: https://pypi.org/project/fastlisaresponse/
documentation: https://mikekatz04.github.io/lisa-on-gpu/
related: [BBHx, lisaanalysistools, FastEMRIWaveforms, lisabeta, KerrGeoPy]
knowledge:
  - knowledge/03_waveform_modelling/lisa_analysis_regime.md
  - knowledge/03_waveform_modelling/waveform_accuracy_requirements.md
  - knowledge/07_detection_and_inference/matched_filtering_optimality.md
---

# fastlisaresponse

A GPU-accelerated generic time-domain LISA response function. arXiv:2204.06633.

The fast frequency-domain response in [`../BBHx/SKILL.md`](../BBHx/SKILL.md) is
specialised to massive black hole binaries, where the signal sweeps through frequency
quickly. This one makes no such assumption, so it applies to extreme mass ratio inspirals,
galactic binaries and anything else in band for years.

A time-domain response is expensive because the LISA constellation moves during the
signal. Making it fast enough to sit inside a likelihood, rather than precomputed for a
fixed source, makes parameter estimation possible rather than only forward modelling.

## Links

| | |
|---|---|
| Repository | https://github.com/mikekatz04/lisa-on-gpu |
| PyPI | https://pypi.org/project/fastlisaresponse/ |
| Documentation | https://mikekatz04.github.io/lisa-on-gpu/ |

The repository is called `lisa-on-gpu` and the package `fastlisaresponse`; searching for
one will not find the other.

## Why the LISA response is not an antenna pattern

`skills/knowledge/03_waveform_modelling/lisa_analysis_regime.md` sets out why LISA analysis
differs from ground-based. For the response, two facts matter.

**Arm length.** The arms are long compared with the wavelength at the high end of the band,
so the response is frequency dependent rather than a scalar antenna factor.

**Orbital motion.** The constellation orbits during the observation, so for a source in
band for a year the response is time dependent too. That time dependence is signal: it is
how LISA localises.

The ground-based picture, one antenna pattern per detector per sky position, does not
apply, and it is the most common error carried over from ground-based analysis.

## Conventions and traps

**TDI generation.** The output is TDI. First generation and 1.5 or 2.0 generation
combinations differ in how well they cancel laser frequency noise as the arms change
length. A response evaluated in the wrong generation gives a plausible signal on a noise
curve that does not match it. Check what the response returns and what your noise model
assumes.

**Orbits.** The constellation's trajectory must be supplied, and different orbit files give
different responses. Two analyses using different orbits are not directly comparable;
[`../lisaanalysistools/SKILL.md`](../lisaanalysistools/SKILL.md) ships orbit files for
this reason.

**Response, not waveform.** You supply `h_+` and `h_x`; this returns what LISA measures.
Nothing here generates a source, and pairing it with a waveform whose sky location and
polarisation conventions differ is a classic error that raises no warning.

**GPU.** The design point; `cutils/` carries the kernels. CPU works and is much slower,
a real constraint for a year-long time-domain signal.

**Examples.** `scripts/` and `examples/` document usage alongside the hosted docs.

**Citation.** As with `BBHx`, the documentation asks that specific modules be cited rather
than only the package.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). In short, `response.py` is the package.

## Falling back to exploration

This map describes commit `cf17d4a`; where the code disagrees, the code wins. Follow the
protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`src/fastlisaresponse/response.py`, the whole library, then `examples/`.

Probe: take one source and evaluate the response at two sky positions separated by ninety
degrees, over a full year. The difference in the time-dependent modulation is how LISA
localises, and why the response cannot be factored out of the likelihood the way a
ground-based antenna pattern can.
