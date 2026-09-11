---
name: bayRing
description: >
  Carullo's Bayesian ringdown inference on numerical relativity waveforms: Kerr, damped
  sinusoid, KerrBinary and TEOBPM templates fitted by nested sampling, with start-time
  scans, quadratic modes, tails, and an SXS ringdown-quality selector. Load this before
  fitting a ringdown to NR, and especially before reading a good fit as a mode detection.
  Its error model is a configuration choice and it changes the answer.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [ringdown_and_remnants, parameter_estimation, numerical_relativity, tests_of_gr]
package: bayRing
mapped_against: "bayRing at commit af93908, 2026-05-18, read 2026-09-02"
repository: https://github.com/GCArullo/bayRing
repository_access: public
pypi: https://pypi.org/project/bayRing/
documentation: https://gcarullo.github.io/bayRing/
related: [ringdown, qnm, qnmfits, jaxqualin, sxs, scri, teobresums, JenpyROQ]
knowledge:
  - knowledge/04_black_holes/kerr_qnm_spectrum.md
  - knowledge/04_black_holes/excitation_factors.md
  - knowledge/04_black_holes/black_hole_spectroscopy.md
  - knowledge/04_black_holes/spherical_spheroidal_mode_mixing.md
  - knowledge/04_black_holes/black_hole_response_and_late_time_tails.md
  - knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md
  - knowledge/10_numerical_relativity/catalogue_error_budgets.md
---

# bayRing

`bayRing` fits **ringdown templates to numerical relativity waveforms** by stochastic
sampling, using `pyRing` for waveform interfacing, `qnm` for Kerr frequencies, and
`cpnest` or `raynest` for sampling.

**Its subject is the exercise this repository has three files and three pitfalls about.**
`skills/knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md`
derives that a nested linear ringdown fit **cannot get worse** as modes are added, that a
two-mode fit to single-mode data returns a spurious overtone amplitude around `0.3` times
the noise, and that the conditioning of the fit degrades sharply with start time.
`skills/pitfalls/ringdown/good_qnm_fit_not_qnm_detection.md`,
`skills/pitfalls/ringdown/overtone_start_time_dependence.md` and
`skills/pitfalls/ringdown/spherical_vs_spheroidal_harmonics.md` state those as traps.

**Fitting NR rather than data removes the detector noise and none of the rest.** The
degeneracies, the start-time dependence and the conditioning are properties of the mode
basis, not of the noise.

## Links

| | |
|---|---|
| Repository | https://github.com/GCArullo/bayRing |
| PyPI | https://pypi.org/project/bayRing/ |
| Documentation | https://gcarullo.github.io/bayRing/ |

**The PyPI release is far behind the repository.** PyPI carries `1.0.0`, uploaded
2023-08-25; the repository is at 2026-05-18 and has gained the start-time scan machinery,
the quadratic and tail modes and the SXS selector since. **Install from source.**

## Entry point

```bash
python -m bayRing --config-file config_files/config_..._quick.ini
```

The `_quick` configs use `nlive = 32, maxmcmc = 32` and exist to check a setup runs, **not
to produce a result.**

## Conventions and traps

**The error model is a config option and it sets the answer.** `[NR-data] error =` takes
values such as `constant-0.001` and `align-at-peak`. NR waveforms carry no noise, so the
likelihood needs a stated error, and **that statement is the strongest prior in the
analysis**. Two configs shipped for the same simulation differ only in this field. See
`skills/knowledge/10_numerical_relativity/catalogue_error_budgets.md` for what an NR error
budget actually contains, and note that `constant-0.001` is a placeholder, not a
measurement.

**`waveform_utils.py:compute_condition_number(acf)` is in the package for a reason.** The
autocorrelation-derived covariance can be badly conditioned, and the regularised inverse
`inference.py:_regularized_symmetric_inverse` takes an `eigenvalue_tol`. **A regularised
inverse silently changes the likelihood.** If parameter errors from
`estimate_least_squares_parameter_errors` look implausibly tight, this is where to look.

**Four template families, and they answer different questions.**

| `template =` | Fits |
|---|---|
| `Kerr` | QNM frequencies fixed to Kerr, amplitudes free |
| `Damped-sinusoids` | Frequencies and damping times free |
| `KerrBinary` | Kerr modes with NR-informed amplitude fits, `London2018` or `Carullo2024` |
| `TEOBPM` | Post-merger EOB template, `RatExp` or `HypTan` |

**`Kerr` against `Damped-sinusoids` is the agnostic-versus-constrained axis** that
[`../jaxqualin/SKILL.md`](../jaxqualin/SKILL.md) also exposes. Fixing frequencies to Kerr
is the linear problem whose failure modes layer 07 derives; freeing them asks a genuinely
different and much harder question.

**`t-start` is the parameter that decides the result, and the package scans it.**
`_prepare_start_time_parameters` and `_run_start_times_parallel` sweep a range of start
times and run each. **That is the right design.** Fitted amplitudes depend on start time by
construction, which
`skills/knowledge/04_black_holes/excitation_factors.md` establishes independently of any
code. **Stability across the scan is a necessary and not a sufficient criterion**: a badly
conditioned fit can be stably wrong.

**`minimization_railing_check` exists because priors rail.** A parameter pinned at its
prior boundary is not a measurement. Read its output before the posterior.

**Quadratic modes and tails are supported, and both are hard.** `QNM_utils.read_quad_modes`
and `construct_full_modes` handle modes at sums of linear frequencies;
`read_tail_modes` handles the power-law tail. Quadratic modes are attractive precisely
because a sum frequency is far from either parent and so **well separated by
construction**, unlike the first overtone; see
`skills/ideas/fundamental_physics/black_hole_spectroscopy_programme.md`. Tails are
`skills/knowledge/04_black_holes/black_hole_response_and_late_time_tails.md`.

**`Linear-inversion` and `Minimization` are point estimates, not posteriors.**
`is_linear_inversion_method` and `is_point_estimate_method` gate them. A linear inversion
of the amplitudes at fixed frequencies is the exact problem that cannot get worse with more
modes.

**NR modes are spherical harmonics; QNMs are spheroidal.** `l_NR`, `m_NR` and the
`Kerr_modes` list are different objects, and
`skills/pitfalls/ringdown/spherical_vs_spheroidal_harmonics.md` records what conflating
them costs.

**Several catalogs are supported**, including SXS, RIT and `C2EFT`, with
`utils.read_psi4_RIT_format` reading RIT tarballs directly. The repository also ships a
reproducible **SXS ringdown-quality selector** for choosing one common set of
non-deprecated, nonprecessing, non-eccentric simulations with good ringdowns across a mode
list. **That selector is a research artefact in its own right**, since which simulations
are usable for ringdown is otherwise folklore.

**`NR_waveforms.py` monkey-patches `sxs` numba internals.** `_patch_sxs_numba_bitwise_decoder`
and the `_sxs_numpy_*` shims exist to work around numba behaviour. Expect breakage when
`sxs` or `numba` moves; see [`../sxs/SKILL.md`](../sxs/SKILL.md).

**Config files ship with `dir = /your/simulations/location`.** Set it.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `af93908`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read a
`_quick` config first, then `initialise.py`, then `template_waveforms.py:WaveformModel`,
because the template is the scientific content.

A good probe: fit the **same** simulation twice with `error = constant-0.001` and with
`error = align-at-peak`, at one start time, and compare the posteriors. **The difference
between them is the part of your result that came from the error model rather than from the
waveform.** Running that before quoting any ringdown parameter is the cheapest available
calibration of the whole analysis.
