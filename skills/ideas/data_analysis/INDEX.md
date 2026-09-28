# data analysis

**Generated. Do not edit.** Rebuild with

```
python skills/_graph/build_map.py --group data_analysis
```

6 files. Each title is the claim the file makes, not its subject, so this
index is usually enough to decide whether to open one. Paths are relative to the
repository root; [`../../MAP.md`](../../MAP.md) is the level above this one.

| id | what it claims | built on, in this group | depended on by |
|---|---|---|---|
| `global-fit-problem` | The global fit is a quarter of a million parameters whose dimension is not known in advance | - | 3 |
| `high-snr-parameter-estimation` | At signal-to-noise ratio one thousand the waveform must be numerically reproducible to five parts in ten million, before any physics is checked | - | 1 |
| `overlapping-lisa-sources` | The confusion foreground ends where the source count per frequency bin falls below one, and that is about one millihertz | `global-fit-problem` | 2 |
| `rapid-inference` | Amortised inference removes the waveform from the inner loop and puts the prior there instead | - | - |
| `unmodelled-discovery-space` | Every other file in this tree assumes a template exists, and without one the reachable volume is four orders of magnitude smaller | `global-fit-problem` | - |
| `waveform-error-marginalization` | Marginalising over waveform error costs exactly the signal-to-noise ratio that made the source worth analysing | - | - |

## What this group is built on, elsewhere

Before a file here will make sense, these are the files it assumes. Load the group they
are in, or the files themselves, rather than reading around them.

| group | files |
|---|---|
| `01_fundamentals` | `gw-frequency-bands` |
| `02_binary_dynamics` | `circular-orbital-decay` |
| `03_waveform_modelling` | `lisa-analysis-regime`, `waveform-accuracy-requirements` |
| `07_detection_and_inference` | `bayesian-parameter-estimation-and-the-fisher-matrix`, `degeneracy-removing-coordinates-and-folding`, `detection-thresholds-and-coincidence`, `matched-filtering-optimality`, `mismatch-in-practice`, `posterior-sampling-and-calibration`, `search-pipeline-architecture`, `stochastic-background-detection` |
| `11_multimessenger` | `burst-sources-and-the-energy-distance-wall` |
| `12_machine_learning` | `amortized-inference-and-the-training-prior`, `importance-sampling-and-the-sample-efficiency`, `neural-posterior-estimation-and-js-divergence`, `real-time-inference-for-neutron-star-mergers` |
| `waveform_modelling` | `faster-high-accuracy-waveforms`, `lisa-waveform-accuracy-gap`, `waveform-systematics-at-high-snr` |

## Software attached to this group

[`bilby`](../../software/bilby/SKILL.md), [`cogwheel`](../../software/cogwheel/SKILL.md), [`gwfast`](../../software/gwfast/SKILL.md), [`gwsurrogate`](../../software/gwsurrogate/SKILL.md), [`lalsuite`](../../software/lalsuite/SKILL.md), [`pycbc`](../../software/pycbc/SKILL.md)

Each is a map of one package: what it does, how it is used, and what it gets wrong.

## Where the files are

| id | path |
|---|---|
| `global-fit-problem` | `skills/ideas/data_analysis/global_fit_problem.md` |
| `high-snr-parameter-estimation` | `skills/ideas/data_analysis/high_snr_parameter_estimation.md` |
| `overlapping-lisa-sources` | `skills/ideas/data_analysis/overlapping_lisa_sources.md` |
| `rapid-inference` | `skills/ideas/data_analysis/rapid_inference.md` |
| `unmodelled-discovery-space` | `skills/ideas/data_analysis/unmodelled_discovery_space.md` |
| `waveform-error-marginalization` | `skills/ideas/data_analysis/waveform_error_marginalization.md` |
