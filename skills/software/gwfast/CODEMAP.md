# gwfast — Code Map

> **Provenance.** Mapped against gwfast 1.1.2, commit `8488749`, dated 2025-07-09, read
> 2026-09-02. Every path below is relative to the repository root. No path here is tied
> to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
gwfast/
├── __init__.py                  # version only
├── signal.py                    # GWSignal: one detector, SNR and Fisher
├── network.py                   # DetNet: a network of GWSignal objects
├── waveforms.py                 # the waveform models, including LAL and TEOB wrappers
├── fisherTools.py               # covariance, condition number, marginalisation
├── gwfastUtils.py               # catalogue handling, time and angle conversions
├── gwfastGlobals.py             # detector geometry, paths to bundled data
├── population/
│   ├── POPmodels.py             # population models
│   ├── POPFisher.py             # Fisher for hyperparameters
│   ├── POPutils.py              # helpers
│   ├── popdistributions/        # mass, spin and rate distributions
│   ├── generate_pdraw/          # draw catalogues from a population
│   └── run/                     # hyperparameter derivative scripts
├── stochastic/
│   └── stochasticTools.py       # stochastic background forecasting
├── psds/                        # bundled sensitivity curves
├── WFfiles/                     # QNM tables and the tidal xi table
├── run/                         # forecast driver scripts
└── notebooks/                   # tutorials, including new_features_tutorial.ipynb
```

## Module guide

### `signal.py` — `GWSignal`
One detector, L-shaped or triangular. The core methods:

| method | does |
|---|---|
| `GWAmplitudes`, `GWPhase` | the signal pieces |
| `GWstrain` | the full strain, taking the long parameter list |
| `SNRInteg` | signal-to-noise ratio by integration |
| `FisherMatr` | the Fisher matrix |
| `_SignalDerivatives` | derivatives, by JAX, analytic, or finite difference |
| `_AnalyticalDerivatives` | closed-form derivatives where available |
| `_PatternFunction` | the antenna response, with `afun` and `bfun` |
| `_DeltLoc` | the time delay from the geocentre |

`_tabulateIntegrals` and `_make_SNRig_interpolator` precompute integrals used by the
signal-to-noise calculation. `_init_jax` sets up the JAX configuration, including
double precision, which is not JAX's default and matters here.

### `network.py` — `DetNet`
A dictionary of `GWSignal` objects. `SNR` and `FisherMatr` combine across detectors,
`optimal_location` finds the best sky position for a given coalescence time, and
`WFOverlap` computes the overlap between two waveform models, which is the mismatch
machinery of `skills/knowledge/07_detection_and_inference/mismatch_in_practice.md`
in network form.

### `waveforms.py` — the models
`WaveFormModel` is the abstract base, closely related to the one in
[`../WF4Py/CODEMAP.md`](../WF4Py/CODEMAP.md). Concrete models: `NewtInspiral`,
`TaylorF2_RestrictedPN`, `IMRPhenomD`, `IMRPhenomD_NRTidalv2`, `IMRPhenomHM`,
`IMRPhenomNSBH`. Two wrappers reach outside: **`LAL_WF` wraps LALSuite approximants**
and **`TEOBResumSPA_WF` wraps TEOBResumS**, so a forecast can use a model this package
does not implement, at the cost of losing automatic differentiation for it.

### `fisherTools.py` — do not skip this
Covariance from Fisher, **inversion error and condition number**, marginalisation over
nuisance parameters, localisation area, and plotting. `RegularGridInterpolator_JAX` is
here too. The reason this module is large is that inverting a Fisher matrix is the step
where a forecast quietly stops being meaningful.

### `gwfastGlobals.py` — geometry and data paths
The `detectors` dictionary with latitude, longitude, arm azimuth and shape for each
site, plus the resolved paths to `psds/` and `WFfiles/`. **This is the file to read
before comparing a network response against `lal`.**

### `population/` — hyperparameter forecasts
`POPmodels.py` and `popdistributions/` define mass, spin and rate distributions;
`POPFisher.py` computes the Fisher matrix for the population hyperparameters;
`generate_pdraw/` draws catalogues. This is the forecasting counterpart of
`skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md`, and
the caution recorded in `skills/ideas/waveform_modelling/waveform_systematics_at_high_snr.md`
applies to it directly: a waveform systematic common to every event does not average
down as the catalogue grows, so a hyperparameter forecast that includes only
statistical error is optimistic in a way that worsens with sample size.

### `stochastic/stochasticTools.py`
Stochastic background forecasting, pairing with
`skills/knowledge/07_detection_and_inference/stochastic_background_detection.md`.

## Bundled data

`psds/` carries `ET_designs_comparison_paper`, `ce_strain`, `LVC_O1O2O3`,
`observing_scenarios_paper` and `ET-0000A-18.txt`, with `PSDs_README.md` explaining
provenance. `WFfiles/` carries `QNMData_a.txt`, `QNMData_fring.txt`,
`QNMData_fdamp.txt` and `xiTide_Table_200.h5`. The QNM tables are the ringdown fits the
Phenom models use, and can be cross-checked against `../qnm/SKILL.md`.

## Dependencies

`numpy`, `scipy`, `jax`, `h5py`, `astropy`, `numdifftools` for the finite-difference
path, and optionally `lalsuite` and `TEOBResumS` for the two wrapper models. JAX is
installed separately for the backend you want.
