---
name: gstlal
description: >
  A streaming matched-filter search built as GStreamer elements, running the low-latency
  compact-binary pipeline that produces public alerts. Load this before reading a GstLAL
  result, reasoning about low-latency detection, or comparing pipelines. Covers the
  streaming architecture that makes it different from an offline search, the LLOID
  decomposition behind its speed, and the ranking statistic that is where the physics of
  significance lives.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [searches, multimessenger]
package: gstlal
mapped_against: "gstlal at commit 52fab9d, 2026-08-19, from git.ligo.org, read 2026-09-02"
repository: https://git.ligo.org/lscsoft/gstlal
repository_access: public
pypi: none
documentation: https://lscsoft.docs.ligo.org/gstlal/
related: [pycbc, gwpy, lalsuite, pycWB, bayeswave]
knowledge:
  - knowledge/07_detection_and_inference/search_pipeline_architecture.md
  - knowledge/07_detection_and_inference/matched_filtering_optimality.md
  - knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md
  - knowledge/12_machine_learning/signal_duration_and_the_analysis_window.md
---

# GstLAL

`gstlal` implements gravitational-wave search as **GStreamer elements**: the data are a
stream, and the analysis is a pipeline graph of elements that transform it. That is not a
presentation choice. It is what allows the same code to run in low latency on live data and
offline on archived data, and it is the structural difference from
[`pycbc`](../pycbc/SKILL.md).

It is one of the pipelines whose event lists become public alerts, so
`skills/knowledge/07_detection_and_inference/search_pipeline_architecture.md`'s warning
applies directly: **an event list is a property of a pipeline, and treating one pipeline's
list as the list is a category error.**

## Links

| | |
|---|---|
| Repository | https://git.ligo.org/lscsoft/gstlal |
| PyPI | not on PyPI, build from source |
| Documentation | https://lscsoft.docs.ligo.org/gstlal/ |

## Entry point

Not a library you import. A pipeline you configure and run, through the executables under
each subpackage's `bin/`. The one that matters for compact binaries is
`gstlal-inspiral`.

## Conventions and traps

**The repository is five separate autotools packages, not one.** `gstlal` is the core
library and elements, `gstlal-inspiral` the compact-binary search, `gstlal-burst` the
unmodelled search, `gstlal-ugly` staging for code not yet promoted, `gstlal-ldas` cluster
integration. **Each builds and installs separately**, and a missing element is usually a
subpackage that was not built.

**`gstlal-ugly` is named honestly.** Code there is not part of the stable interface.
Depending on it is depending on something the authors have declined to promote.

**The speed comes from LLOID, not from hardware.** The template bank is decomposed into a
small set of orthogonal basis filters shared across templates, filtered at reduced sample
rates in the early inspiral where the signal has no high-frequency content, then
reconstructed. **This is the same reduced-basis idea as
`skills/knowledge/03_waveform_modelling/reduced_basis_and_the_greedy_algorithm.md`**,
applied to a filter bank rather than to a waveform model, and it is why a streaming search
over a large bank is feasible at all.

**The ranking statistic is where significance is decided, and it is not the
signal-to-noise ratio.** A likelihood ratio combining signal-to-noise ratio, a
signal-consistency test, the time and phase differences between detectors, and empirically
measured noise distributions. **Two pipelines with identical matched filters will disagree
on significance because they rank differently**, which is the substance of layer 07's
point rather than a detail.

**Background is estimated from the data and depends on the bank.** The false-alarm rate
assigned to a candidate depends on the noise model built from that analysis, so **a
false-alarm rate is not portable between pipelines or even between chunks.**

**Low latency and offline are the same code with different sources.** That is the design's
payoff and also a trap: **a low-latency result and an offline result from the same pipeline
are still different analyses**, because the data, the calibration and the background
available differ.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: each subpackage has `gst/` for the C
GStreamer elements, `lib/` for the C library, `python/` for the Python layer, and `bin/`
for the executables.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `52fab9d`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`gstlal-inspiral/bin/` to see which executables constitute the search, then the Python
layer that builds the pipeline graph.

A good probe: dump the pipeline graph GStreamer builds for a small run. **The graph is the
analysis**, and reading it explains the code's structure faster than any file does.
