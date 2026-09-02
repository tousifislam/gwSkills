# gwpopulation_pipe — Code Map

> **Provenance.** Mapped against gwpopulation_pipe at commit `88c2e29`, dated 2026-07-23,
> cloned from git.ligo.org, read 2026-09-02. Every path below is relative to the repository
> root. No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
gwpopulation_pipe/
├── __init__.py
├── parser.py              # THE OPTION SURFACE: every choice an analysis makes
├── vt_helper.py           # the selection function from an injection set
├── data_simulation.py     # simulate a population, for validation
├── create_injections.py   # build an injection set
├── pesumary_plot.py       # post-processing plots
├── review.py              # standard review configurations
└── utils.py
example/
└── gaussian_models.py     # a worked custom model
```

## Module guide

### `parser.py` — read this first
Every option the pipeline exposes, with defaults. For a population analysis this includes
the event list, the selection thresholds, the models for mass, spin and redshift, the
sampler settings and the prior specifications. **It is the authoritative record of what a
published population analysis chose.**

### `vt_helper.py` — the selection function
Builds the sensitivity estimate from an injection set. Everything about that set, the
waveform used, the detector network, the observing run, the detection threshold, is
inherited by the population result.

**This is the single module where two population papers most often differ**, and it is
usually the least described.

### `data_simulation.py` and `create_injections.py`
Simulate a population with known hyperparameters, and construct injection sets. **The
validation tools**, and the population-level analogue of a probability-probability test.

### `pesumary_plot.py` and `review.py`
Post-processing through PESummary, and the standard review configurations, which double as
known-good examples.

### `example/gaussian_models.py`
A worked custom population model, showing the interface a new model must satisfy to be
usable by the pipeline.

## Dependencies

`gwpopulation`, `bilby`, `numpy`, `scipy`, `pandas`, `astropy`, `h5py`, `matplotlib`,
`pesummary`, and HTCondor for submission. The inference itself is `gwpopulation`'s, so a
modelling question is a [`../gwpopulation/SKILL.md`](../gwpopulation/SKILL.md) question and
a workflow question is this package's.
