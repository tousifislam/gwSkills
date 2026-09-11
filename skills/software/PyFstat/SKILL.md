---
name: PyFstat
description: >
  A Python interface to LALSuite's F-statistic for continuous-wave searches, with grid and
  MCMC searches, semi-coherent and transient variants, and functions that choose the
  semi-coherent setup for you. Load this for any F-statistic search, and read the
  semi-coherent section first, since the coherence time is the entire cost-sensitivity
  trade and this package is built around choosing it.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [continuous_waves, searches]
package: PyFstat
mapped_against: "PyFstat at commit aa604ab, 2026-08-19, read 2026-09-02"
repository: https://github.com/PyFstat/PyFstat
repository_access: public
pypi: https://pypi.org/project/pyfstat/
documentation: https://pyfstat.readthedocs.io/
related: [lalsuite, cwinpy, soapcw, gwpy, bilby]
knowledge:
  - knowledge/07_detection_and_inference/coherent_and_semicoherent_searches.md
  - knowledge/07_detection_and_inference/continuous_waves_and_the_spindown_limit.md
  - knowledge/07_detection_and_inference/matched_filtering_optimality.md
  - knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md
---

# PyFstat

`PyFstat` performs **F-statistic based continuous gravitational-wave searches**, built on
top of LALSuite. It provides grid-based and MCMC-based searches, semi-coherent and transient
variants, and utilities for generating the SFTs they run on.

**This is the package the knowledge file was written about.**
`skills/knowledge/07_detection_and_inference/coherent_and_semicoherent_searches.md` derives
that a coherent search gains as the square root of observation time and costs the **fifth
power** of it, which is why no all-sky search is fully coherent. `PyFstat` is organised
around exactly that trade.

## Links

| | |
|---|---|
| Repository | https://github.com/PyFstat/PyFstat |
| PyPI | https://pypi.org/project/pyfstat/ |
| Documentation | https://pyfstat.readthedocs.io/ |

## Entry point

```python
import pyfstat

search = pyfstat.MCMCSearch(label=..., outdir=..., sftfilepattern=...,
                            theta_prior=..., tref=..., minStartTime=..., maxStartTime=...)
search.run()
search.plot_corner()
```

`pyfstat.Writer` and `make_sfts.py` generate SFTs to search; `examples/tutorials/` is the
best on-ramp.

## The semi-coherent choice is the whole design

| Class | Coherence |
|---|---|
| `ComputeFstat` | The F-statistic itself, fully coherent over the segment |
| `SemiCoherentSearch` | **Splits the span into segments and adds them incoherently** |
| `SemiCoherentGlitchSearch` | The same, with pulsar glitches as free parameters |
| `MCMCSemiCoherentSearch` | Semi-coherent, sampled rather than gridded |
| `MCMCFollowUpSearch` | **Progressive**: start incoherent, tighten coherence in stages |

**`MCMCFollowUpSearch` is the practically important one.** A fully coherent search over a
year is unaffordable in the sense the knowledge file derives, and a fully incoherent one
loses sensitivity. The follow-up strategy starts with short coherence and increases it as
the parameter space narrows, which is how the `T^5` wall is walked around rather than paid.

**`optimal_setup_functions.py` chooses the ladder.** It computes how many segments and how
many stages are needed for a target sensitivity. **This is a real contribution and it is
easy to skip**, since it is a small module next to two very large ones.

## Conventions and traps

**Many classes are explicitly dead, and they are still importable.** `core.py` defines
`DeprecatedClass` and `DefunctClass`, and `grid_based_searches.py` alone carries
`SliceGridSearch`, `GridUniformPriorSearch`, `SlidingWindow`, `FrequencySlidingWindow`,
`EarthTest` and `DMoff_NO_SPIN` as defunct. **Check a class's base before using it.** The
dead surface is larger than the live one in that module.

**The input is SFTs, not strain.** Short Fourier Transforms are the standard continuous-wave
data product, and everything here consumes them. `make_sfts.py` and `Writer` produce them
for simulation; real searches read LVK SFT files.

**Transient continuous waves are a separate mode.** `TransientGridSearch`,
`MCMCTransientSearch` and `tcw_fstat_map_funcs.py` handle signals lasting hours to months,
such as post-merger remnants. **A transient search is not a long search with a short
window**, since the transient duration and start time become search parameters.

**CUDA is optional and only for transients.** `pyCUDAkernels/` accelerates the transient
F-statistic map. Absent a GPU it falls back, correctly and slowly.

**The F-statistic is already maximised over four amplitude parameters**, analytically. That
is what makes it cheap, and it means an F-statistic value is **not** a Bayesian statement.
`skills/knowledge/07_detection_and_inference/matched_filtering_optimality.md` gives the
matched-filter baseline; a maximised statistic has different noise behaviour, and the usual
threshold intuitions do not carry.

**Glitches are search parameters, not nuisances.** `MCMCGlitchSearch` and
`SemiCoherentGlitchSearch` exist because pulsars glitch within a year-long observation,
which breaks phase coherence exactly when coherence is what you were buying.

**A null result means the spindown limit or it means little.**
`skills/knowledge/07_detection_and_inference/continuous_waves_and_the_spindown_limit.md`
is emphatic: an upper limit that does not beat the spindown limit constrains nothing that
was not already known from the pulsar's observed slowdown. **Quote the ratio to the spindown
limit, not the strain.**

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `aa604ab`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): run an
`examples/tutorials/` notebook, then read `optimal_setup_functions.py`, because it encodes
the trade the rest of the package exists to manage.

A good probe: run the same injected signal through `ComputeFstat` and through
`SemiCoherentSearch` at a few segment counts, and plot recovered statistic against segment
count. **The falling curve is the coherence loss and the falling cost is the reason to
accept it**, and seeing both on one axis is the fastest way to understand the design.
