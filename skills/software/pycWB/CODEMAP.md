# pycWB — Code Map

> **Provenance.** Mapped against pycWB at commit `e93feb5`, dated 2026-09-02, cloned from
> git.ligo.org, read 2026-09-02. Every path below is relative to the repository root. No
> path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
cwb-core/                    # THE ALGORITHM, in C++: wavelets, clustering, coherence
pycwb/
├── __init__.py
├── modules/                 # the compartmentalised stages
│   ├── coherence_native/    # coherent statistics, no ROOT
│   ├── coherence_root/      # the ROOT-dependent path
│   ├── data_conditioning/   # whitening and regression
│   ├── autoencoder/         # machine-learning stage
│   ├── cwb_xgboost/         # machine-learning ranking
│   ├── catalog/             # event catalogues
│   ├── cwb_conversions/     # to and from historical cWB formats
│   ├── cwb_interop/         # interoperability with the old pipeline
│   ├── cwb_results/         # results handling
│   ├── condor/              # cluster submission
│   └── config_repo_parser/
├── config/                  # YAML configuration handling
├── types/                   # the data types
├── constants/
├── workflow/                # orchestration
├── prefect_flow/            # a Prefect-based workflow variant
├── post_production/         # plots and summaries
├── cli/                     # the command-line interface
├── utils/
└── vendor/
examples/                    # working YAML configurations
benchmark/, prototypes/, bin/, envs/, docs/
```

## Module guide

### `cwb-core/` — the C++ algorithm
Wavelet transforms (`Biorthogonal`, `alm`), clustering (`cluster.cc`), and the coherent
network statistics. **This is where the method is.** The Python layer configures and
orchestrates it.

### `pycwb/modules/` — the stage decomposition
The paper's stated contribution: turning a monolithic pipeline into compartmentalised
modules with explicit inputs and outputs. Each subdirectory is one stage of the analysis.

**`coherence_native` and `coherence_root` are two implementations of the same statistics.**
The ROOT dependency is heavy, so a native path exists; which one ran is worth recording.

**`autoencoder` and `cwb_xgboost` are learned stages.** Optional, and they change what the
pipeline ranks.

### `pycwb/config/`
YAML handling. The framework's headline change from cWB's C++ parameter scripts, and the
reason a pycWB configuration is readable as a record of an analysis.

### `pycwb/workflow/` and `prefect_flow/`
Two orchestration options, the second using Prefect. Parallel execution across segments is
where the performance claim comes from.

### `pycwb/post_production/`
Plots, summaries and catalogue output.

### `examples/`
Working configurations. **In a YAML-driven pipeline the configuration is the analysis**, so
this is the practical entry point.

## Language mix

454 Python files with the C++ core underneath. **The Python count overstates where the
algorithm lives.**

## Dependencies

`numpy`, `scipy`, `gwpy`, `lalsuite`, `htcondor`, `prefect` for that workflow path, and
ROOT for the `coherence_root` modules. The `envs/` directory and `Dockerfile` exist because
the dependency set is awkward.

## Where it sits

The unmodelled searches in this tree: **`pycWB`** (excess power in a wavelet basis,
coherent across the network), [`../bayeswave/SKILL.md`](../bayeswave/SKILL.md) (Bayesian
reconstruction with signal-glitch-noise competition), and `gstlal-burst` inside
[`../gstlal/SKILL.md`](../gstlal/SKILL.md). They answer the same question by different
statistics.
