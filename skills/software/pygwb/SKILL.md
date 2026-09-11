---
name: pygwb
description: >
  The LVK stochastic-background pipeline: cross-correlates detector pairs, builds the
  omega spectrum, applies notches and the delta-sigma cut, and runs the statistical checks
  that decide whether a result is usable. Load this for any isotropic background search, and
  note that its overlap reduction functions cover vector and scalar polarisations, so it is
  also a test of general relativity.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [stochastic_background, searches]
package: pygwb
mapped_against: "pygwb at commit 23e4bb3, 2026-04-23, read 2026-09-02"
repository: https://git.ligo.org/pygwb/pygwb
repository_access: public
pypi: https://pypi.org/project/pygwb/
documentation: https://pygwb.docs.ligo.org/pygwb/
related: [gwpy, bilby, pycbc, gstlal, iDQ, enterprise, gwfast]
knowledge:
  - knowledge/07_detection_and_inference/stochastic_background_detection.md
  - knowledge/07_detection_and_inference/matched_filtering_optimality.md
  - knowledge/07_detection_and_inference/detection_thresholds_and_coincidence.md
  - knowledge/12_machine_learning/detector_characterization_and_noise_subtraction.md
---

# pygwb

`pygwb` is a **user-friendly library for gravitational-wave background searches with
ground-based interferometers**, tailored to LIGO Hanford, LIGO Livingston and Virgo, built
on `gwpy` and `bilby`.

`skills/knowledge/07_detection_and_inference/stochastic_background_detection.md` derives the
governing fact: **a cross-correlation search gains sensitivity as the fourth root of time**,
not the square root. Doubling sensitivity costs sixteen times the data. **That is why this
pipeline is built around long integrations and around not throwing them away**, which is
what most of its machinery does.

## Links

| | |
|---|---|
| Repository | https://git.ligo.org/pygwb/pygwb |
| PyPI | https://pypi.org/project/pygwb/ |
| Documentation | https://pygwb.docs.ligo.org/pygwb/ |

**The authoritative home is `git.ligo.org`, not GitHub.** A `github.com/a-renzini/pygwb`
repository exists and is empty, with no commits on its default branch. PyPI's own metadata
points at the LIGO GitLab. **PyPI is also well behind**, `1.5.1` from 2024-07-10 against a
2026 repository.

## The structure of the measurement

| Object | Role |
|---|---|
| `Baseline` | **One detector pair**, and the natural unit of the analysis |
| `Network` | Several baselines combined |
| `Detector` | One interferometer and its data |

**`Baseline` rather than `Detector` is the unit because the statistic is a
cross-correlation.** A single detector cannot measure a background: its own noise is
indistinguishable from one. `matched_filtering_optimality.md` covers why the single-detector
optimum does not apply here.

## Overlap reduction functions, and the test of general relativity hiding in them

`Baseline` exposes `tensor_overlap_reduction_function`, `vector_overlap_reduction_function`
and `scalar_overlap_reduction_function`, with `orf_polarization` selecting between them.
`orfs.py` implements `Tplus`, `Tminus`, `Vplus`, `Vminus`, `Splus`, `Sminus` and
`T_right_left`.

**This is not a completeness exercise.** General relativity permits exactly two tensor
polarisations. **The vector and scalar overlap reduction functions have different angular
dependence**, so a background in a non-general-relativistic polarisation produces a
different correlation between the same detector pair. Searching in those bases is a null
test of the theory, and `T_right_left` is the parity basis.

**A result quoted without its assumed polarisation is incomplete**, because the upper limit
depends on which overlap reduction function was used.

## Conventions and traps

**The delta-sigma cut is a data-quality cut and it changes the answer.** `delta_sigma_cut.py`
removes segments whose estimated variance is inconsistent with neighbouring segments, which
is a glitch signature. **It is applied before the statistic**, so the effective observation
time is not wall-clock time and the fourth-root scaling applies to what survives.

**Notching is mandatory, not optional.** `notch.py` and the shipped
`Official_O3_HL_notchlist.txt` remove instrumental lines: calibration lines, mains harmonics,
violin modes. **A stochastic search integrates over frequency, so one unnotched line
contaminates the broadband result.** See
`skills/knowledge/12_machine_learning/detector_characterization_and_noise_subtraction.md`.

**`statistical_checks.py` is the largest module in the package, at `1834` lines, and that is
the right proportion.** In a search whose statistic is a small number accumulated over years,
**the checks are the analysis**. `run_statistical_checks_from_file` is the entry point, and
its output decides whether a run is usable.

**`odd_even_segment_postprocessing` is a null test.** Splitting into odd and even segments
gives two estimates that should agree; disagreement means a systematic, not a signal.

**`Omega` is a spectrum, not a number.** `OmegaSpectrogram` and `OmegaSpectrum` extend
`gwpy` types. Quoting `Omega_gw` requires a reference frequency **and** an assumed spectral
index, and `reweight_spectral_object` converts between index conventions. **Two `Omega_gw`
limits at different reference frequencies or indices are not comparable.**

**Point estimate and sigma travel together.** `postprocess_Y_sigma`,
`calc_Y_sigma_from_Yf_sigmaf` and `combine_spectra_with_sigma_weights` keep `Y` paired with
its uncertainty, because combination across segments and baselines is inverse-variance
weighted. **A `Y` without its `sigma` cannot be combined with anything.**

**`simulator.py` injects backgrounds**, which is the only end-to-end validation available,
since no background has been detected.

**The pipeline scripts are the production interface.** `pygwb_pipe`, `pygwb_combine`,
`pygwb_stats`, `pygwb_pe`, `pygwb_simulate`, `pygwb_dag`, `pygwb_html` and
`pygwb_create_isotropic_workflow`, driven by `parameters.ini`. **"Isotropic" in that name is
a real restriction**: anisotropic searches are a different analysis.

**`pe.py` uses `bilby`**, so [`../bilby/SKILL.md`](../bilby/SKILL.md) governs the sampling.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `23e4bb3`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`baseline.py:Baseline` first, since the pair is the unit, then `orfs.py`, then
`statistical_checks.py`.

A good probe: run the pipeline on a stretch of data with and without the notch list and
compare the broadband point estimate. **The shift is what the instrumental lines were
contributing**, and on real data it is not small, which is why the notch list is a versioned
file rather than a parameter.
