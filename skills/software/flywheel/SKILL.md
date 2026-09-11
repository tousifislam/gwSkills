---
name: flywheel
description: >
  Wadekar's cogwheel adaptation for low-latency neutron-star-black-hole parameter estimation
  with higher modes: takes precomputed mode-by-mode SNR time series and amplitude-ratio
  samples and marginalizes over extrinsic parameters. Load this to see what higher modes buy
  in an NSBH inference, and note that it starts from precomputed SNR time series, so the
  expensive part happens before the package runs.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [parameter_estimation, multimessenger]
package: flywheel
mapped_against: "flywheel at commit 6afb7da, 2026-05-25, read 2026-09-02"
repository: https://github.com/JayWadekar/flywheel
repository_access: public
pypi: none
documentation: none
related: [cogwheel, gwIAS-HM, dot-PE, pycbc, lalsuite, gwpy, bilby]
knowledge:
  - knowledge/07_detection_and_inference/higher_mode_searches.md
  - knowledge/07_detection_and_inference/search_pipeline_architecture.md
  - knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md
  - knowledge/12_machine_learning/real_time_inference_for_neutron_star_mergers.md
---

# flywheel

`flywheel` is **a version of `cogwheel` adapted for low-latency neutron-star-black-hole
parameter estimation**, producing both `(2,2)` and `(2,2)` plus higher-mode inference.
Earlier versions of the code supplied the coherent candidate-ranking statistic in the
`IAS-HM` search pipeline.

**It is a companion to a manuscript, and it says so.** The repository ships a small
GW190814-like example and states that the larger HDF5 and text products used for the
population study are not in git.

## Links

| | |
|---|---|
| Repository | https://github.com/JayWadekar/flywheel |
| PyPI | not on PyPI |
| Documentation | none; `examples/low_latency_pe.ipynb` is it |

## The input is the hard part, and it is precomputed

**`flywheel` does not filter data.** It consumes **mode-by-mode SNR time series** and
**higher-mode amplitude-ratio samples** that were generated beforehand. That is the design
that makes low latency possible: the matched filtering is done once, per mode, and the
inference then operates on compressed products.

Two directories are required for a custom run:

```
snr_timeseries/   snrs_timeseries_*.hdf5   snrs_opt_info_*.hdf5   detected_events_*.hdf5
mode_ratios/      sampled*.h5              snrs_<lm>_<detector>_0_to_<stop>.txt
```

`SNR_timeseries/` holds the scripts that generate them from an event catalogue, and
`scripts/run_snr_timeseries_smoke_test.py` runs a compact version on the bundled example.

**So there are two stages and the map's advice is to read them as two.** A result depends on
the waveform approximant, PSD and mode set used in the *generation* stage, and none of that
is visible in the inference notebook.

## Conventions and traps

**`cogwheel` is an optional dependency, and it is the one that matters.** The base install
pulls only `h5py`, `numpy`, `scipy`, `pandas`, `matplotlib`, `jupytext`. The actual
marginalization needs `pip install -e ".[gw]"`, which adds `cogwheel`, `gwpy` and
`lalsuite`. **The package imports and does nothing useful without the extra.**
`coherent_score.py:_require_cogwheel` is the guard, and
`SearchCoherentScoreHMAS` extends `cogwheel`'s `BaseCoherentScoreHM`. See
[`../cogwheel/SKILL.md`](../cogwheel/SKILL.md).

**`FLYWHEEL_COGWHEEL_PATH` points at a local `cogwheel` checkout**, which is the supported
route when `cogwheel` is not installed as a package. Worth knowing before debugging an
import error.

**The extrinsic marginalization is `cogwheel`'s, not new here.** What `flywheel` adds is the
higher-mode bookkeeping: `build_dh_mtd` and `build_hh_md` assemble the `(d|h)` and `(h|h)`
terms **mode by mode**, and `compute_incoherent_lnprob` gives the incoherent comparison.
`skills/knowledge/07_detection_and_inference/higher_mode_searches.md` is the knowledge file:
higher modes carry information that the `(2,2)` alone does not, most of it at asymmetric
mass ratio and high inclination, which is exactly the NSBH regime.

**GW190814 is the example for a reason.** It is the most asymmetric well-measured event, so
it is where the `(2,2)` against `(2,2)` plus higher-mode comparison is largest. **Do not
read the size of that difference as typical.**

**Mode-ratio samples are an input, not an output.** `load_mode_ratio_samples` reads
`snrs_22_*`, `snrs_33_*`, `snrs_44_*` text files per detector. The amplitude ratios between
modes are therefore fixed by the generation stage's waveform model, and the inference
inherits whatever systematic that model carries.

**`eta_to_q` exists because the samples are in symmetric mass ratio.** Converting introduces
the usual two-branch ambiguity; check which branch the code takes before comparing to a
`q`-parameterised posterior.

**The bundled PSDs are design curves**, `aLIGO_DESIGN` and `AdV_DESIGN` from
`LIGO-P1200087-v18`, and the example mode-ratio file is named for `O5`. **This is a
projection study, not an analysis of observed data**, and the example should not be read as
a reanalysis of GW190814.

**`SamplerSettings` is a dataclass, and it is where the sampling choices live.** Read it
before trusting a posterior width.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `6afb7da`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`examples/low_latency_pe.py`, the jupytext version, since it diffs cleanly, then
`workflow.py:run_event`, then `coherent_score.py`.

A good probe: run the bundled example with and without the higher modes and compare the
posteriors. **The difference is what higher modes buy for this one asymmetric system**, and
`skills/knowledge/07_detection_and_inference/higher_mode_searches.md` says why it shrinks
fast as the mass ratio approaches one.
