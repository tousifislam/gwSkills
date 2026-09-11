---
name: pyEFPE
description: >
  Morras, Pratten and Schmidt's frequency-domain post-Newtonian inspiral for binaries that
  are precessing AND eccentric at the same time, via multiple scale analysis with analytic
  Fourier mode amplitudes. Load this when you need both effects together in the inspiral,
  and read the scope note first: there is no merger, no ringdown, no higher-order modes and
  no tides, so it is not an IMR model.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling]
package: pyEFPE
mapped_against: "pyEFPE at commit 5399e06, 2026-08-05, read 2026-09-02; pyEFPE-LISA at commit 64d41cf, 2025-11-19"
repository: https://github.com/gmorras/pyEFPE
repository_access: public
pypi: none
documentation: none
related: [pycbc, lalsuite, teobresums, gw_eccentricity, phenomxpy, pyseobnr, EigROQ]
knowledge:
  - knowledge/03_waveform_modelling/eccentric_surrogates_and_the_radial_phase.md
  - knowledge/03_waveform_modelling/eccentric_eob_and_generic_orbits.md
  - knowledge/03_waveform_modelling/twisting_up_and_its_limits.md
  - knowledge/03_waveform_modelling/stationary_phase_and_the_time_domain_families.md
  - knowledge/03_waveform_modelling/waveform_accuracy_requirements.md
---

# pyEFPE

`pyEFPE` is a **frequency-domain post-Newtonian waveform model for the inspiral of
precessing-eccentric compact binaries**, accompanying Morras, Pratten and Schmidt,
*Phys. Rev. D* **111**, 084052, arXiv:2502.03929.

**Precession and eccentricity together is the gap this fills.** The repository's
`skills/ideas/waveform_modelling/eccentric_precessing_binaries.md` records that gap as an
open problem. Most eccentric models are aligned-spin, and most precessing models are
quasi-circular; `pyEFPE` does not separate them.

## Links

| | |
|---|---|
| Repository | https://github.com/gmorras/pyEFPE |
| PyPI | not on PyPI |
| Documentation | none; the docstring of `pyEFPE.__init__` is the reference |

Licensed Apache 2.0.

## What it is not

**The paper is explicit about its own scope, and the omissions are large.** `pyEFPE` lacks
higher-order PN corrections, **higher-order modes**, mode asymmetries, tidal interactions
and **the merger-ringdown entirely**. It is an inspiral model.

Consequences worth stating before use:

- **It cannot be used for a total-mass range where the merger is in band.** For stellar
  mass binaries in the ground-based band that rules out most of the parameter space where
  eccentricity is astrophysically interesting.
- **No higher modes means no asymmetric-binary content.** `skills/knowledge/03_waveform_modelling/`
  records elsewhere what dropping them costs at high mass ratio.
- The amplitudes *are* treated **non-perturbatively in eccentricity** at Newtonian order,
  which is the model's distinctive move and why it holds at `e = 0.7` in the shipped
  example.

## The pyEFPE-LISA repository

**`gmorras/pyEFPE-LISA` contains no LISA-specific code.** Checked at commit `64d41cf`,
2025-11-19: no file in the repository mentions LISA, and its package name, version,
description and README are identical to `pyEFPE`. It is **an older working snapshot** of
the same package. Against the main repository it is *missing* `plugins.py` and
`generate_tdomain_waveform`, and it *adds* `Tests/code_profiling/`,
`Tests/model_validation/SEOBNRv5EHM_vs_pyEFPE.py` and `Tests/test_timedomain_pyEFPE.py`.
The only library difference is one threshold comparison in `functions.py`, `x <= x_thr`
against `x < x_thr`.

**Use `gmorras/pyEFPE`.** The LISA-named repository is behind it and offers nothing
extra except those test scripts. This map covers both.

## Entry point

```python
import pyEFPE

params = {'mass1': 2.4, 'mass2': 1.2, 'e_start': 0.7,
          'spin1x': -0.44, 'spin1y': -0.26, 'spin1z': 0.48,
          'spin2x': -0.31, 'spin2y': 0.01, 'spin2z': -0.84,
          'inclination': 1.57, 'f22_start': 10}
wf = pyEFPE.pyEFPE(params)
hp_fd, hc_fd = wf.generate_waveform(freqs)

times = np.arange(wf.return_start_time(), wf.return_end_time(), 1/2048)
hp_td, hc_td = wf.generate_tdomain_waveform(times)
```

`plugins.py` registers `pycbc_fd_plugin` and `pycbc_td_plugin`, so it can be driven through
[`../pycbc/SKILL.md`](../pycbc/SKILL.md).

## Conventions and traps

**`e_start` is defined at `f_orbital_start = 0.5 * f22_start`, and nowhere else.**
`skills/pitfalls/waveform_modeling/` and
`skills/knowledge/03_waveform_modelling/eccentric_surrogates_and_the_radial_phase.md`
record that **an eccentricity without its reference frequency is not a number.** Here the
reference is the orbital frequency at the start, which is half the quoted `f22_start`.
Quoting `e_start = 0.7` without `f22_start = 10 Hz` loses the meaning.

**`mean_anomaly_start` is the second eccentric parameter and it defaults to zero.**
Eccentricity alone does not fix the orbit; the anomaly says where in the radial cycle the
binary begins. Leaving it at the default is a choice, not an absence of one.

**The docstring and the code disagree on one default.** The docstring for `Amplitude_tol`
says `Default: 1e-2`; the defaults dictionary sets `1e-3`. **The code is authoritative**,
and `1e-3` is the tighter of the two. This controls how many Newtonian amplitude modes are
retained via `Newtonian_orders_needed`, so it trades accuracy against speed directly.

**`f22_end = None` means integrate to ISCO.** Otherwise `f_orbital_end = min(0.5*f22_end,
f_ISCO)`. There is no merger, so ISCO is where the model stops being a model.

**`pn_phase_order` and `pn_spin_order` default to `6`, meaning 3PN**, with `-1` selecting
the maximum available, which is also `6`. Both are *twice* the PN order.

**Tolerances are vectors, not scalars.** `RR_sol_rtol` and `RR_sol_atol` carry one entry
per integration variable `[y, e2, l, dl, DJ2, bpsip, phiz0, zeta0]`. Passing a scalar
applies it to all eight, which is rarely what you want: the tolerance on `e2` and the
tolerance on the precession phase `bpsip` are not the same problem.

**The `~15x` speedup comes from `Interpolate_Amplitudes=True`, which is on by default.**
`Interp_points_per_prec_cycle=40` sets the sampling of the non-secular Euler angles.
**If you tighten `Amplitude_tol` and see no cost, check that interpolation has not
absorbed it**; `Extra_interp_points_amplitudes` controls the interpolant order.

**SUA, not plain SPA.** `SUA_kmax=3` selects the Shifted Uniform Asymptotics correction to
the stationary phase approximation, following Eqs. (127-128) of arXiv:2106.10291.
`skills/knowledge/03_waveform_modelling/stationary_phase_and_the_time_domain_families.md`
covers why the plain SPA fails where the amplitude varies fast, which for an eccentric
binary is every periastron passage.

**Precession is handled by multiple scale analysis, not by twisting up a non-precessing
waveform.** `skills/knowledge/03_waveform_modelling/twisting_up_and_its_limits.md` records
where the twisting-up approximation breaks; this model does not make it, which is the
point.

**`q1` and `q2` are quadrupole parameters, not mass ratios.** They default to `1`, the
black hole value, and follow arXiv:1801.08542. **This is a name collision with the `q`
used for mass ratio everywhere else in this tree.**

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `5399e06`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read the
`pyEFPE.__init__` docstring first, since it is the documentation, then
`functions.py:initial_conditions_for_RR_eqs`, because setting initial conditions for a
precessing eccentric binary is the subtle part.

A good probe: generate the same binary with `Interpolate_Amplitudes` `True` and `False`
and compute the mismatch between them. **That number is the systematic error the speedup
costs**, and it must sit far below the accuracy target in
`skills/knowledge/03_waveform_modelling/waveform_accuracy_requirements.md` for your SNR,
which is `1/SNR^2`. `Tests/model_validation/` contains the authors' own comparisons.
