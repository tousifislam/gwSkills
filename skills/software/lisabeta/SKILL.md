---
name: lisabeta
description: >
  Marsat and Baker's LISA analysis library: Fourier-domain response and TDI in C with Cython
  bindings, Fisher and full Bayesian inference for massive black hole binaries, stellar-mass
  binaries, galactic binaries and EMRIs, plus a genuine LISA-and-LVK multiband path. Load
  this for LISA parameter estimation, and note that "multiband" means two different things
  inside this one repository.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [lisa, parameter_estimation, waveform_modelling]
package: lisabeta
mapped_against: "lisabeta at commit a2d355a, 2026-03-13, read 2026-09-02"
repository: https://gitlab.in2p3.fr/marsat/lisabeta
repository_access: public
pypi: https://pypi.org/project/lisabeta/
documentation: none
related: [gwfast, GWFish, gwbench, lalsuite, FastEMRIWaveforms, bilby, pycbc, phenomxpy]
knowledge:
  - knowledge/03_waveform_modelling/lisa_analysis_regime.md
  - knowledge/03_waveform_modelling/multibanding_and_the_phase_curvature.md
  - knowledge/03_waveform_modelling/waveform_accuracy_requirements.md
  - knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md
  - knowledge/07_detection_and_inference/matched_filtering_optimality.md
---

# lisabeta

`lisabeta` analyses gravitational-wave signals in LISA and in LIGO-type detectors, by Sylvain
Marsat and John G. Baker. Apache 2.0, with the LISA response, noise model and likelihood
written in C and exposed through Cython.

`skills/knowledge/03_waveform_modelling/lisa_analysis_regime.md` sets out how LISA analysis
differs from ground-based analysis: signal dominated rather than data mining, a parameter
space too large for a grid, and inference that is a joint fit. The module layout follows
those three differences.

## Links

| | |
|---|---|
| Repository | https://gitlab.in2p3.fr/marsat/lisabeta |
| PyPI | https://pypi.org/project/lisabeta/ |
| Documentation | none; `examples/` is the documentation |

## Installation

`pip install lisabeta` works, `1.2.0` as of 2026-02-24, with wheels for Python `3.10` to
`3.14` on Linux `x86-64` and `aarch64` and macOS `x86-64` and `arm64`. On any other platform
you build from source, which needs GSL and FFTW.

Two forked dependencies are installed automatically, both separate repositories:

| Fork | Why | Licence |
|---|---|---|
| `lisabeta_lalsuite` | Waveform code modified from LALSuite | GPLv2, unlike the Apache 2.0 core |
| `lisabeta_ptemcee` | A forked `ptemcee` sampler | |

The core is Apache 2.0; the LALSuite-derived waveform code is GPLv2 in a separate repository
so the two do not mix.

SEOB ROM waveforms require a patched LALSuite built from source at a specific commit,
`53acc0c2cd7ea2d3c83fc71a7bd88035c2861d6c`, with the patch shipped in `lalsuite_patches/`.
The README installs it under a separate `--prefix` so an existing LALSuite is not broken. If
SEOB ROM waveforms are not needed, skip this step.

## "Multiband" means two different things in this repository

| Meaning | Where | What |
|---|---|---|
| Adaptive frequency grid | `likelihood/gridplan.c`, `gridplan.h` | "adaptive time-frequency multi-resolution grid structure management" |
| Two detectors, one source | `multiband/multiband.py` | "LISA/LVK multiband waveforms, TDI/Strain observables" |

`skills/knowledge/03_waveform_modelling/multibanding_and_the_phase_curvature.md` is about the
first: the grid you need thins as the eleven-sixths power of frequency, a numerical speed
technique. Multiband astronomy, a stellar-mass binary seen by LISA years before LVK sees it
merge, is the second. They share only the word.

`gridplan.h` exposes `base_f0`, `base_df`, `base_size` and `maxdepth`, with the coarsest
level at `base_df * 2^(radix*maxdepth)`, which implements the adapted grid of the knowledge
file.

## Conventions and traps

**Response.** Fourier-domain and in C: `lisa/LISAresponse.c`, `LISAgeometry.c` and
`LISAnoise.c`, wrapped by `pyresponse.pyx` and `pyLISAnoise.pyx`. The LISA response is
frequency dependent because the constellation moves and the arms are long compared with the
wavelength, so it is computed in compiled code rather than applied as a constant antenna
pattern.

**TDI, not strain.** For LISA, laser frequency noise is many orders of magnitude above the
signal and is cancelled by time-delay interferometry combinations. A LISA likelihood is
written in TDI variables, and comparing a TDI amplitude to a strain amplitude is a category
error. `lvk/LVKresponse.c` is the ground-based counterpart, and `multiband.py`'s docstring
names both, "TDI/Strain observables".

**Source classes.** Two in `waveforms/` work and one is a stub. `bbh` covers both massive and stellar-mass
black hole binaries and carries the approximants: `pyIMRPhenomD`, `pyIMRPhenomHM`,
`pyIMRPhenomX`, `pyIMRPhenomXHM`, `pyEOBNRv2HMROM`, plus `tf2.py` and `TF2Ecc.py` for
TaylorF2 and its eccentric variant. `gb` is galactic binaries, with its own `LISAGBsignal.c`.

**EMRIs.** `emri/` contains only an `__init__.py`, a placeholder. For extreme mass ratio
inspirals use [`../FastEMRIWaveforms/SKILL.md`](../FastEMRIWaveforms/SKILL.md).

**Fisher against full inference.** `lisa/lisa_fisher.py` and `src/mcmc/justFisher.py` give
the Fisher matrix; `inference/` gives `ptemcee`, `multiemcee` and `pymultinest` samplers. They
are not equivalent.
`skills/knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md`
derives where the Fisher approximation fails. LISA is in the regime where this matters: the
high signal-to-noise ratio that makes Fisher plausible also makes systematic error dominate.

**F-statistic.** `lisa_Fstat.py` maximises analytically over extrinsic parameters. A
maximised statistic is not a marginalised one, and the difference shows up in the sky map.

**Samplers are per source class.** `ptemcee_smbh.py`, `ptemcee_sobh.py`,
`ptemcee_sobh_agn.py`, `pymultinest_multiband.py`, `pymultinest_lvk.py`. Pick the module that
matches the source; the priors and parameterisation differ, and `ptemcee_sobh_agn.py` carries
an AGN-environment variant.

**Global fit.** `inference/mbhb_ldc_gibbs.py` and `mbhb_ldc_segment.py` point toward it.
Gibbs sampling over segments makes a joint fit tractable (difference three in the LISA regime
file), and `skills/ideas/data_analysis/` records the global fit as an open problem.

**LDC.** `ldc1/` targets the LISA Data Challenge, with `pyFDresponse.py` and `ldctools.py`,
`ldcnoise.py`. LDC conventions are not lisabeta conventions; check which you are in.

**MPI.** Optional, and needed for the inference modules at scale. The README warns to build
`mpi4py` from source against the cluster's MPI.

**In-package physics utilities.** `utils/qnm.py` and `utils/cosmology.py` supply ringdown
frequencies and distance-redshift conversions, rather than [`../qnm/SKILL.md`](../qnm/SKILL.md)
or `astropy`. Values may differ at the margin; check before mixing.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

This map describes commit `a2d355a`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): run `examples/example_mbhb.ipynb` first, then
`examples/example_tdi.ipynb`, because TDI is the observable and everything else is downstream
of it.

A good probe: compute a Fisher localisation with `example_mbhb_fisher_loc.ipynb` and then the
same event with a sampler from `inference/`, and compare the sky areas. Where they disagree,
the Fisher approximation has failed; for LISA massive binaries this comparison decides
whether a forecast is trustworthy.
