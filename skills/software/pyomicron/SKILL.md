---
name: pyomicron
description: >
  Python workflow layer around the Omicron C++ event trigger generator: segment selection,
  frame discovery, HTCondor DAG construction and post-processing for glitch triggers. Load
  this before generating or interpreting Omicron triggers. Covers the fact that the
  algorithm is not in this package, the segment and frame logic that decides what was
  actually analysed, and what a trigger is and is not evidence of.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [detector_characterization]
package: omicron
mapped_against: "pyomicron at commit aeacc89, 2024-09-25, read 2026-09-02"
repository: https://github.com/gwpy/pyomicron
repository_access: public
pypi: https://pypi.org/project/pyomicron/
documentation: https://pyomicron.readthedocs.io
related: [gwpy, iDQ, bayeswave, gstlal]
knowledge:
  - knowledge/12_machine_learning/detector_characterization_and_noise_subtraction.md
  - knowledge/07_detection_and_inference/search_pipeline_architecture.md
  - knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md
  - knowledge/11_multimessenger/burst_sources_and_the_energy_distance_wall.md
---

# pyomicron

`pyomicron` is the **workflow layer around Omicron**, the C++ event trigger generator by
Robinet that produces the glitch triggers underlying most detector-characterisation work.

**The algorithm is not in this package.** Omicron performs a Q-transform-based
time-frequency search for excess power in a single channel and writes triggers; this
package builds the HTCondor DAG that runs it, handles segment selection and frame
discovery, and post-processes the output. The README says so plainly and this map repeats
it because the distinction matters for where to look when something is wrong.

## Links

| | |
|---|---|
| Repository | https://github.com/gwpy/pyomicron |
| PyPI | https://pypi.org/project/pyomicron/ |
| Documentation | https://pyomicron.readthedocs.io |

Omicron itself: https://virgo.docs.ligo.org/virgoapp/Omicron/

## Entry point

```
omicron-process <group> --gps-start-time ... --gps-end-time ...
```

The CLI under `omicron/cli/` is the interface; `parameters.py` writes the Omicron
parameter files.

## Conventions and traps

**A trigger is excess power in one channel, not a glitch and certainly not a signal.**
Omicron triggers are the raw material of detector characterisation. **Interpreting a
trigger requires the channel, the frequency, the signal-to-noise ratio and the context**,
and a coincidence between a trigger and a candidate event is a starting point for
investigation rather than a veto.

**Segment logic decides what was analysed, and gaps are silent.** `segments.py` handles
which intervals are available and analysable. **A missing trigger can mean a quiet detector
or an unanalysed segment**, and those are opposite conclusions. Always check the analysed
segments alongside the triggers.

**Frame discovery can silently under-cover.** `data.py` and `io.py` locate the frame files.
If a frame is missing, the corresponding time produces no triggers, with the same
ambiguity as above.

**The Q-transform tiling sets what is findable.** The parameter file fixes the Q range, the
frequency range and the signal-to-noise threshold. **A trigger set is a statement about
that tiling**, which is the unmodelled-search point that
`skills/ideas/data_analysis/unmodelled_discovery_space.md` derives, at the
single-channel level.

**The threshold is a configuration choice with a large effect on volume.** Lowering it
multiplies the trigger count and the storage, and changes what downstream tools such as
[`../iDQ/SKILL.md`](../iDQ/SKILL.md) are trained on.

**`nagios.py` exists because this runs as monitored infrastructure.** That is a reminder
that Omicron trigger production is an operational service, so a historical trigger set
reflects the configuration in force at the time rather than a fixed definition.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `cli/` is the interface, `parameters.py`
writes Omicron's configuration, `segments.py` and `data.py` decide coverage, `condor.py`
builds the DAG, and `io.py` reads triggers.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `aeacc89`, which is from September 2024 and is the oldest of the recent additions to
this tree. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`omicron/parameters.py` to see exactly what is handed to Omicron, since that is the
analysis, then `segments.py`.

A good probe: generate triggers over a known-quiet stretch and compare the analysed-segment
list against the requested range. **Any difference is the gap between what you asked for
and what you got**, and it is the first thing to check in any trigger study.
