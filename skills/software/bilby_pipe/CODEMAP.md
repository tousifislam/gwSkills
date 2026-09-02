# bilby_pipe — Code Map

> **Provenance.** Mapped against bilby_pipe at commit `be6c770`, dated 2026-09-01, cloned
> from git.ligo.org, read 2026-09-02. Every path below is relative to the repository root.
> No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
bilby_pipe/
├── __init__.py
├── main.py                  # builds the DAG from an ini
├── parser.py                # THE OPTION LIST: everything an ini may set
├── input.py                 # the Input base class the job types share
├── bilbyargparser.py        # ini parsing
├── data_generation.py       # job type 1: fetch data, estimate PSD, write pickle
├── data_analysis.py         # job type 2: run the sampler on that pickle
├── create_injections.py     # write an injection file
├── gracedb.py               # pull configuration from a GraceDB alert
├── ligo_skymap.py           # sky localization post-processing
├── plot.py, plotting_utils.py
├── pp_test.py               # probability-probability calibration test
├── process_bilby_mcmc.py    # post-processing for the bilby MCMC sampler
├── htcondor_sync.py
├── review.py                # standard review configurations
├── xml_converter.py
└── utils.py
```

## Module guide

### `parser.py` — read this first
The complete option list. Every scientific choice a `bilby_pipe` analysis can make appears
here with its default: waveform approximant, reference frequency, prior file, sampler and
its keyword arguments, duration, minimum and maximum frequency, PSD settings, calibration
model, distance marginalization, and the rest.

**This file is the most efficient way to understand what a published `bilby` analysis
did**, because it enumerates both what was set and what was defaulted.

### `main.py` — the DAG
Turns the parsed ini into an HTCondor DAG of generation and analysis nodes, plus
post-processing. `--submit` submits it; without that flag it writes the files, which is the
right way to inspect a workflow before running it.

### `data_generation.py` — stage one
Fetches strain (through `gwpy`), selects the segment, estimates the PSD, applies
calibration, and serialises everything into a pickle the analysis stage consumes.
**Everything about the data is decided here and frozen.**

### `data_analysis.py` — stage two
Loads the pickle, constructs the likelihood and prior, and runs the sampler. Reruns of this
stage reuse the same data by construction.

### `input.py` and `bilbyargparser.py`
`Input` is the shared base carrying the resolved configuration; `bilbyargparser.py` handles
the ini syntax, including the complete-ini file that a run writes out. **That written
complete-ini is the reproducible record**, more so than the hand-written one.

### `pp_test.py`
The probability-probability test over an injection campaign. The tool that establishes
posterior coverage rather than plausibility.

### `ligo_skymap.py`
Produces FITS sky maps from posterior samples, for follow-up.

### `gracedb.py`
Builds configuration from a GraceDB event, so low-latency analyses are partly configured
from the alert rather than from the file.

### `review.py`
Standard configurations used for review. Useful as known-good examples.

## Dependencies

`bilby`, `gwpy`, `lalsuite`, `numpy`, `scipy`, `matplotlib`, `pandas`, `dynesty` and other
samplers through `bilby`, `ligo.skymap`, and HTCondor for submission. **The sampler is
`bilby`'s, so a sampling question is a `bilby` question**; this package is the workflow
around it.
