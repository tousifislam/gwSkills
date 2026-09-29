---
name: bilby
description: >
  Bayesian inference for gravitational waves: priors, likelihoods, seventeen samplers
  behind one interface, detector and PSD handling, and hierarchical population
  modelling. Load this before running parameter estimation, choosing a sampler,
  building a prior, or accelerating a likelihood with reduced order quadrature or
  relative binning. Covers the four accelerated likelihood classes, the sampled versus
  derived parameter distinction that silently changes a posterior, and why a prior
  dictionary is not a dictionary of priors.
version: 0.1.0
maturity: validated
kind: software-map
domain: [parameter_estimation, populations]
package: bilby
mapped_against: "bilby 2.8.0, installed package state of 2026-09-01"
repository: https://github.com/bilby-dev/bilby
repository_access: public
pypi: https://pypi.org/project/bilby/
documentation: https://lscsoft.docs.ligo.org/bilby/
related: [pycbc, lalsuite, cogwheel, pyseobnr]
knowledge:
  - knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md
  - knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md
  - knowledge/07_detection_and_inference/hierarchical_population_inference.md
  - knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md
---

# bilby

The parameter-estimation library `skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md`
names. One likelihood and one prior dictionary run on seventeen sampler backends, selected
by a string.

## Links

| | |
|---|---|
| Repository | https://github.com/bilby-dev/bilby |
| PyPI | https://pypi.org/project/bilby/ |
| Documentation | https://lscsoft.docs.ligo.org/bilby/ |
| Paper | Ashton *et al.* (2019), *ApJS* **241**, 27, arXiv:1811.02042 |

Install with `pip install bilby`. It is not present in every environment on a given
machine, so check `import bilby` before assuming it. Most sampler backends are optional
dependencies installed separately.

## Entry point

```python
import bilby

result = bilby.run_sampler(
    likelihood=likelihood,
    priors=priors,
    sampler="dynesty",        # the default
    npool=1, outdir="outdir", label="label")
```

`run_sampler`'s default sampler is `dynesty`, and 17 samplers are implemented:
`bilby_mcmc`, `cpnest`, `dnest4`, `dynamic_dynesty`, `dynesty`, `emcee`, `fake_sampler`,
`kombine`, `nessai`, `nestle`, `ptemcee`, `ptmcmcsampler`, `pymc`, `pymultinest`,
`pypolychord`, `ultranest`, `zeus`.

Most are optional dependencies: `bilby` declares support, and a missing backend fails at `run_sampler`, not at import.

## The four gravitational-wave likelihoods

Present in `bilby.gw.likelihood`:

| Class | What it does |
|---|---|
| `GravitationalWaveTransient` | the standard likelihood, full frequency sum |
| `ROQGravitationalWaveTransient` | reduced order quadrature |
| `RelativeBinningGravitationalWaveTransient` | relative binning, also called heterodyning |
| `MBGravitationalWaveTransient` | multibanding |
| `BasicGravitationalWaveTransient` | minimal reference implementation |

Three of these implement the acceleration methods of
`skills/knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md`.
`ROQGravitationalWaveTransient` delivers the `L/n` speedup derived there; `roq.py`,
`relative.py` and `multiband.py` are separate modules.

Choosing one is also an accuracy decision. Each carries its own validity conditions on the
parameter range and frequency band; `BilbyROQParamsRangeError` exists because a ROQ basis
is valid only over the region it was built for.

## Conventions and traps

**`PriorDict`.** Not a plain dictionary. `bilby.gw.prior.BBHPriorDict()` supplies defaults
and the conditional structure between parameters. It carries `chirp_mass`, `mass_ratio`,
`mass_1`, `mass_2`, `a_1`, `a_2`, `luminosity_distance`, `dec` among others. Both the
sampled and the derived mass parameters are present, and which pair is sampled determines
the implied prior on the others.

Sampling in `(chirp_mass, mass_ratio)` and sampling in `(mass_1, mass_2)` are different
priors, and the Jacobian is not applied for you. This is the sampling-prior question that
`skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md` records:
per-event posteriors must have their sampling prior divided out before population
reweighting.

**Derived parameters.** `bilby.gw.conversion` supplies them:
`component_masses_to_chirp_mass(36, 29) = 28.0956`. A `conversion_function` argument on
`run_sampler` applies these during post-processing.

**Detector geometry.** Built in and matches `LAL`: `get_empty_interferometer("H1")` returns
arm length 4 km, latitude `46.4551 deg`, longitude `-119.4077 deg`, consistent with
`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md`.

**Relative-binning source models.** `bilby.gw.source` has `lal_binary_black_hole` and
`lal_binary_black_hole_relative_binning` as separate functions, likewise for binary neutron
stars. Pairing a standard source model with a relative-binning likelihood is a
configuration error, and the naming is the only guard.

**`hyper`.** The population module, containing `HyperparameterLikelihood` and `Model`. It
implements the hierarchical likelihood of
`skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md`,
including the selection denominator.

**`bilby_mcmc`.** bilby's own sampler, not a wrapper. It lives at the top level alongside
`core`, `gw` and `hyper`, with its own proposals and normalizing flows.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

This map describes `bilby 2.8.0` as installed; where the code disagrees, the code wins.
Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md). Cheap probes:
`run_sampler`'s signature for the default sampler,
`bilby.core.sampler.IMPLEMENTED_SAMPLERS` for the backend list, and
`component_masses_to_chirp_mass(36, 29)`, which should return `28.0956`.
