# bilby — Code Map

> **Provenance.** Mapped against bilby 2.8.0, installed package state of 2026-09-01,
> by inspecting the installed package and executing it. Every path below is relative
> to the installed package root. No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
bilby/
├── __init__.py                  # exports run_sampler, Likelihood, core, gw, hyper, prior, result
├── core/                        # 53 modules: sampler-agnostic inference machinery
│   ├── likelihood.py            # Likelihood base class and analytic likelihoods
│   ├── result.py                # Result object, save/load, plotting
│   ├── grid.py                  # brute-force grid evaluation, no sampler
│   ├── fisher.py                # Fisher matrix estimation
│   ├── series.py                # coupled time and frequency series
│   ├── prior/
│   │   ├── base.py              # Prior, Constraint
│   │   ├── analytical.py        # Uniform, Normal, Cauchy, Beta, ChiSquared, ...
│   │   ├── conditional.py       # Conditional* variants of every analytic prior
│   │   ├── dict.py              # PriorDict: the container that carries structure
│   │   ├── joint.py             # multivariate and correlated priors
│   │   ├── interpolated.py      # priors from tabulated data
│   │   └── slabspike.py         # slab-and-spike mixtures
│   ├── sampler/
│   │   ├── base_sampler.py      # the interface every backend implements
│   │   ├── dynesty.py           # the default; dynesty_utils.py, dynesty3_utils.py
│   │   ├── dynamic_dynesty.py, nestle.py, pymultinest.py, polychord.py
│   │   ├── ultranest.py, nessai.py                      # nested sampling
│   │   ├── emcee.py, ptemcee.py, zeus.py, kombine.py    # ensemble MCMC
│   │   ├── pymc.py, ptmcmc.py, cpnest.py, dnest4.py
│   │   ├── proposal.py          # shared proposal machinery
│   │   └── fake_sampler.py      # replays known samples, for testing
│   └── utils/
│       ├── constants.py, conversion.py, calculus.py, series.py
│       ├── io.py, log.py, plotting.py, samples.py, random.py
│       └── introspection.py, entry_points.py, meta_data.py, docs.py, env.py
├── gw/                          # 26 modules: everything gravitational-wave specific
│   ├── waveform_generator.py    # WaveformGenerator: parameters -> strain
│   ├── source.py                # lal_binary_black_hole and its variants
│   ├── conversion.py            # component masses <-> chirp mass, ratio, spins
│   ├── prior.py                 # BBHPriorDict, BNSPriorDict, and defaults
│   ├── cosmology.py             # distance and redshift conventions
│   ├── result.py                # CompactBinaryCoalescenceResult
│   ├── likelihood/
│   │   ├── base.py              # GravitationalWaveTransient
│   │   ├── basic.py             # BasicGravitationalWaveTransient
│   │   ├── roq.py               # ROQGravitationalWaveTransient
│   │   ├── relative.py          # RelativeBinningGravitationalWaveTransient
│   │   └── multiband.py         # MBGravitationalWaveTransient
│   ├── detector/
│   │   ├── interferometer.py    # Interferometer
│   │   ├── networks.py          # InterferometerList
│   │   ├── geometry.py          # InterferometerGeometry
│   │   ├── psd.py               # PowerSpectralDensity
│   │   ├── strain_data.py       # InterferometerStrainData
│   │   └── calibration.py       # CubicSpline calibration model, CalibrationPriorDict
│   ├── eos/
│   │   ├── eos.py               # neutron star equations of state
│   │   └── tov_solver.py        # TOV integration
│   └── sampler/                 # gw-specific sampler proposals
├── hyper/                       # 3 modules: population inference
│   ├── likelihood.py            # HyperparameterLikelihood
│   └── model.py                 # Model
└── bilby_mcmc/                  # 6 modules: bilby's own sampler
    ├── sampler.py, chain.py, proposals.py, flows.py, utils.py
```

## Module guide

### `core/` — inference without any gravitational waves
`Likelihood` is the interface: implement `log_likelihood()` and you can use every
sampler. `result.py` holds the `Result` object that `run_sampler` returns, with
save, load and corner plotting.

**`grid.py` and `fisher.py` are worth knowing about.** `grid.py` evaluates the
posterior on a brute-force grid with no sampler at all, which is the reference answer
for a low-dimensional problem; `fisher.py` estimates the Fisher matrix of
`skills/knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md`.

### `core/prior/` — the priors, and their structure
`analytical.py` holds the distributions; `conditional.py` mirrors each with a
`Conditional*` version; `dict.py` holds `PriorDict`, which is the object that
**carries the dependency structure** and is not interchangeable with a plain dict.
`joint.py` covers correlated priors, `interpolated.py` tabulated ones.

### `core/sampler/` — seventeen backends behind one interface
`base_sampler.py` defines the contract. **[verified]**: 17 entries in
`IMPLEMENTED_SAMPLERS`, default `dynesty`. Nested samplers give the evidence natively,
which is the distinction recorded in
`skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md`;
ensemble MCMC samplers do not.

`fake_sampler.py` replays a known set of samples, which is how a pipeline is tested
without paying for inference.

### `gw/likelihood/` — the standard likelihood and three accelerations
`base.py` is the full frequency-domain sum. `roq.py`, `relative.py` and
`multiband.py` are the three acceleration strategies, each a separate class with its
own construction requirements. **`BilbyROQParamsRangeError` in `roq.py` enforces that
a ROQ basis is used only inside the parameter region it was built for.**

### `gw/waveform_generator.py` and `gw/source.py`
`WaveformGenerator` maps a parameter dictionary to frequency-domain strain by calling
a **source function**. `source.py` supplies those: `lal_binary_black_hole`,
`lal_binary_neutron_star`, `lal_eccentric_binary_black_hole_no_spins`, and separate
`*_relative_binning` variants that must be paired with the matching likelihood.

### `gw/conversion.py` — sampled against derived parameters
`component_masses_to_chirp_mass`, `component_masses_to_mass_ratio`,
`chirp_mass_and_mass_ratio_to_component_masses` and the spin equivalents.
**[verified]**: `component_masses_to_chirp_mass(36, 29) = 28.0956`.

### `gw/detector/` — instruments, data and calibration
`Interferometer` and `InterferometerList` for the network, `PowerSpectralDensity` for
noise, `strain_data.py` for data segments, `calibration.py` for the `CubicSpline`
calibration model and its priors. **[verified]**: H1 arm length 4 km, latitude
`46.4551 deg`, longitude `-119.4077 deg`.

### `gw/eos/` — neutron star matter
`eos.py` and `tov_solver.py` integrate the Tolman-Oppenheimer-Volkoff equations of
`skills/knowledge/08_black_hole_astrophysics/tov_equation_and_maximum_masses.md`.

### `hyper/` — population inference
`HyperparameterLikelihood` and `Model` implement the hierarchical likelihood of
`skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md`.

### `bilby_mcmc/` — bilby's own sampler
`sampler.py` drives it, `chain.py` manages state, `proposals.py` holds the proposal
suite, `flows.py` normalizing-flow proposals.

## Verified behaviour

Established by executing `bilby 2.8.0`:

| Call | Result |
|---|---|
| default `sampler` in `run_sampler` | `dynesty` |
| `len(IMPLEMENTED_SAMPLERS)` | 17 |
| `Uniform(0, 1).prob(0.5)` | `1.0`, `ln_prob = 0.0` |
| `BBHPriorDict()` keys | includes both `chirp_mass`/`mass_ratio` and `mass_1`/`mass_2` |
| `component_masses_to_chirp_mass(36, 29)` | `28.0956` |
| `get_empty_interferometer("H1")` | 4 km arms, `46.4551 deg` N, `-119.4077 deg` E |
| `bilby.gw.likelihood` classes | the five listed above, plus `BilbyROQParamsRangeError` |
