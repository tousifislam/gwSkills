---
name: CHIMERA
description: >
  Hierarchical Bayesian pipeline for standard-siren cosmology, with gravitational-wave
  data alone or combined with a galaxy catalogue, in JAX with equinox and numpyro.
  Load this before a dark-siren or spectral-siren analysis, or when combining a
  population model with a catalogue. Covers the fact that the PyPI name is chimera-gw
  and that pip install CHIMERA fetches an unrelated package, plus the KDE and selection
  function choices that decide whether a result is trustworthy.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [cosmology, populations]
package: chimera-gw
mapped_against: "CHIMERA 2.0.0, commit fd35f89, 2026-06-09, read 2026-09-02"
repository: https://github.com/CosmoStatGW/CHIMERA
repository_access: public
pypi: https://pypi.org/project/chimera-gw/
documentation: https://chimera-gw.readthedocs.io
related: [gwfast, WF4Py, bilby, cogwheel, gwGenealogy]
knowledge:
  - knowledge/06_propagation_and_cosmology/cosmological_propagation_and_standard_sirens.md
  - knowledge/07_detection_and_inference/hierarchical_population_inference.md
  - knowledge/11_multimessenger/counterpart_searches_and_the_galaxy_count.md
  - knowledge/08_black_hole_astrophysics/merger_rate_densities.md
---

# CHIMERA

**C**ombined **H**ierarchical **I**nference **M**odel for **E**lectromagnetic and
g**R**avitational-wave **A**nalysis. Borghi *et al.* (2024), arXiv:2312.05302, from the
CosmoStatGW group.

It performs **hierarchical Bayesian inference for standard-siren cosmology**, jointly
over cosmological parameters and the compact-binary population, with or without a
galaxy catalogue. Version 2 is a JAX rewrite built on `equinox` and `numpyro`, which
the authors report as a `10` to `1000` times speedup over version 1.

`skills/ideas/cosmology/standard_sirens.md` derives what this class of analysis is up
against: `49` events for a `2 %` measurement of the Hubble constant, which is also the
count at which a `2 %` systematic common to every event equals the statistical error.
**This package is the machinery; that file is the error budget it does not compute for
you.**

## Links

| | |
|---|---|
| Repository | https://github.com/CosmoStatGW/CHIMERA |
| PyPI | https://pypi.org/project/chimera-gw/ |
| Documentation | https://chimera-gw.readthedocs.io |

```
pip install chimera-gw
```

**The distribution is named `chimera-gw`, and the import is `CHIMERA`.** **[verified]**
2026-09-02: `pip install CHIMERA` installs an unrelated package whose PyPI summary is
"Simple Image Generation". It will install cleanly and then fail at import in a way
that looks like a broken environment rather than a wrong package. Install
`chimera-gw`.

JAX is installed separately for a GPU backend, before installing this.

## Entry point

```python
from CHIMERA.likelihood import hyperlikelihood

like = hyperlikelihood(theta_gw_det=..., population=..., selection_function=...)
log_like = like.compute_log_hyperlike(**hyper_lambdas)
```

`hyperlikelihood` is the object the whole package builds toward. `population` is an
`equinox` module assembled from `CHIMERA.population`; `theta_gw_det` carries the
per-event parameter-estimation samples; `selection_function` supplies the injection
set that corrects for what the search would have missed.

## Conventions and traps

**The selection function is not optional and is not a detail.**
`skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md`
establishes why: without it, the inferred population is the population of *detected*
sources, and for cosmology that bias points straight along the distance axis. The
argument is optional in the constructor signature, which is a Python fact rather than a
statistical one.

**Effective sample size thresholds decide whether a result is usable.** `pe_neff`
defaults to `2.0` and `inj_neff` to `5 x nevents`. These guard against a Monte Carlo
integral dominated by a handful of samples, which is the standard failure of this class
of estimator. **A run that silently drops events for failing them is telling you the
posterior is under-sampled**, not that those events are uninteresting. The connection to
sample efficiency is the same one
`skills/knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md`
makes.

**The KDE choice is a modelling choice.** `kind_kde` selects among
`single-1d-binned`, `single-1d-fft`, `single-1d-standard`, the `many-1d` variants and
`3d`; `kernel` is `epan` or `gaussian`; `kde_bw` defaults to Scott's rule **with a
warning logged**. Different choices give different posteriors, so record them.

**`binning=True` with `num_bins=200` is the default.** The redshift integration grid is
`z_grids_res=300` unless the analysis is pixelated, in which case the grid comes from
the galaxy catalogue instead and `z_int_res` is overwritten. **The resolution you set
may not be the resolution used.**

**Pixelated and non-pixelated are different code paths.** The switch is whether
`theta_gw_det.pixels_opt_nsides` is set. Sky pixelation is what makes the galaxy
catalogue tractable, and it is also what
`skills/knowledge/11_multimessenger/counterpart_searches_and_the_galaxy_count.md`
describes: the number of candidate hosts is set by the localisation volume, not the
sky area alone.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `likelihood.py` is the hierarchical
likelihood, `population/` holds the mass, rate and cosmology models as composable
`equinox` modules, `catalog/` handles galaxy catalogues and their completeness,
`selection_function.py` the injections, and `utils/` the KDE, angle and magnitude
machinery.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map
describes CHIMERA 2.0.0, which is a rewrite of version 1, so anything written for
version 1 is likely to be wrong here. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `CHIMERA/likelihood.py` first, since
every other module exists to feed it, then `population/pop_wrapper.py` for how a
population is assembled. Check what is installed with

```
pip show chimera-gw
```

A good probe: build a population with a known analytic normalisation and confirm the
likelihood reproduces it before adding a catalogue.
