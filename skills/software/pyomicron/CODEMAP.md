# pyomicron — Code Map

> **Provenance.** Mapped against pyomicron at commit `aeacc89`, dated 2024-09-25, read
> 2026-09-02. Every path below is relative to the repository root. No path here is tied to
> any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
omicron/
├── __init__.py
├── cli/              # the command-line interface, omicron-process and friends
├── parameters.py     # writes the Omicron parameter file: THE analysis definition
├── segments.py       # which intervals are available and analysable
├── data.py           # frame-file discovery
├── io.py             # reading and writing trigger files
├── condor.py         # HTCondor DAG construction
├── const.py          # constants and defaults
├── log.py
├── nagios.py         # monitoring integration
├── utils.py
└── tests/
scripts/
docs/
```

## Module guide

### `parameters.py` — the analysis definition
Writes the parameter file Omicron consumes: channel list, sample rate, Q range, frequency
range, signal-to-noise threshold, chunk and overlap lengths. **Everything about what the
search can find is set here**, and reading a historical parameter file is the only reliable
way to know what an archived trigger set means.

### `segments.py` — what was analysed
Segment queries and the logic for turning a requested range into analysable intervals,
accounting for data-quality flags and available data. **The distinction between "no
triggers" and "not analysed" lives here.**

### `data.py` and `io.py`
Frame discovery and trigger file handling. Triggers are typically written in ROOT or HDF5
formats and read back through `gwpy`'s event tables; see
[`../gwpy/SKILL.md`](../gwpy/SKILL.md).

### `condor.py`
Builds the HTCondor DAG that parallelises Omicron across time and channels. The
parallelisation is the reason this package exists.

### `cli/`
`omicron-process` and the related executables. The practical entry point.

### `nagios.py`
Monitoring hooks, because trigger generation runs continuously as infrastructure rather
than as an analysis.

## Dependencies

`gwpy`, `numpy`, `htcondor`, `dqsegdb2`, `ligo-segments`, `lscsoft-glue`, and **Omicron
itself**, which is a separate C++ package and is not installed by pip. **Installing
`pyomicron` does not give you Omicron.**

## Where it sits

The detector-characterisation chain: **`pyomicron`** produces triggers,
[`../iDQ/SKILL.md`](../iDQ/SKILL.md) turns triggers into a statistical data-quality
statement, and [`../bayeswave/SKILL.md`](../bayeswave/SKILL.md) reconstructs and subtracts
individual glitches. `skills/knowledge/12_machine_learning/detector_characterization_and_noise_subtraction.md`
covers the physics of that chain.
