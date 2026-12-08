# Software maps

One hundred and eleven codes used in gravitational wave research, each mapped once so an agent does not have to read the
repository before it can use it.

One of the hundred and eleven, [`bhptoolkit`](bhptoolkit/), is an index rather than a map:
the Black Hole Perturbation Toolkit is an umbrella of twenty-four packages, of which
five (`qnm`, `KerrGeoPy`, `FastEMRIWaveforms`, `BHPTNRSurrogate`, `WaSABI`) are mapped
in source here and the rest are listed with language, status and purpose.

For "which code should I even be looking at", start at
[`_ecosystems/`](_ecosystems/README.md), which groups the maps by research domain and
draws the path data takes through them. A crosswalk there may only point at maps, never
assert anything of its own, and a check enforces that.

[`../knowledge/`](../knowledge) carries physics: what a quantity means, which convention a
paper uses, how a correct-looking calculation goes wrong. The maps carry where the code is:
what a package is for, which module does which job, what the entry point looks like, and
which of its conventions cause errors.

`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md`
tells you that `pycbc.filter.match` has a discrete-grid floor around `1.7e-3`; the
`pycbc` map here tells you that `pycbc.filter` is where `match` lives and what else is in
there.

## What is in each directory

```
software/<name>/
├── SKILL.md      what it is for, links, entry points, conventions and traps,
│                 and the instruction to go look when the map is wrong
└── CODEMAP.md    directory structure and module guide, repository-relative
```

Plus two shared files:

- [`EXPLORATION.md`](EXPLORATION.md), the fallback protocol every skill points at
- `_checks/scripts/check_software_maps.py`, run by `../../run_checks.py`

## Three rules for every map

**Relative paths.** Every path is relative to the software, never to a machine. Paths in a
`CODEMAP.md` start at the repository root, or at the installed package root for pip-only
packages. No home directory, no environment name, no `sys.path` from someone's laptop.

**Snapshot.** Each `SKILL.md` frontmatter carries a `mapped_against` field naming the
version and date it describes, and each one ends with a section telling the reader to stop
trusting the map and go look, with the commands for doing so.

**Source.** A forge URL (GitHub, GitLab, Bitbucket, LIGO GitLab) in the frontmatter and
again in the Links table, and an explicit answer to "is this on PyPI", either the project
URL or the words *not on PyPI*.

Checks in `_checks/scripts/check_software_maps.py` enforce all three rules.

## Domain tags

Every `SKILL.md` carries a `domain:` list drawn from the vocabulary below, primary tag
first, so an agent can load one domain rather than all hundred and eleven
maps. Filter by family for a coarse cut ("waveforms", "detection") and by tag
for a fine one. Where a name already exists elsewhere in `skills/`, the tag reuses it,
so a filter reaches the matching knowledge layers, idea domains, ecosystem crosswalks
and pitfall domains with no lookup table in between.

| family | tag | matches in `skills/` |
|---|---|---|
| waveforms | `waveform_modelling` | knowledge 02, 03; ideas `waveform_modelling`; pitfalls `waveform_modeling`, `surrogate_modeling` |
| waveforms | `numerical_relativity` | knowledge 10; ecosystem `numerical_relativity` |
| waveforms | `perturbation_theory` | knowledge 04 |
| waveforms | `ringdown_and_remnants` | knowledge 04; pitfalls `ringdown` |
| detection | `searches` | knowledge 07 |
| detection | `detector_characterization` | knowledge 13 |
| detection | `data_access` | knowledge 07, 13 |
| inference | `parameter_estimation` | knowledge 07; ecosystem and pitfalls `parameter_estimation`; ideas `data_analysis` |
| inference | `forecasting` | knowledge 01, 07 |
| inference | `machine_learning` | knowledge 12 |
| bands | `lisa` | ecosystem `lisa` |
| bands | `pulsar_timing` | knowledge 07; ecosystem `pulsar_timing` |
| bands | `continuous_waves` | knowledge 07; ecosystem `continuous_waves` |
| bands | `stochastic_background` | knowledge 07; ecosystem `stochastic_background` |
| astrophysics | `populations` | knowledge 08; ideas `astrophysics` |
| astrophysics | `environmental_effects` | knowledge 05 |
| astrophysics | `lensing` | knowledge 06 |
| astrophysics | `cosmology` | knowledge 06; ideas `cosmology` |
| astrophysics | `multimessenger` | knowledge 11; ecosystem `rapid_alerts` |
| astrophysics | `tests_of_gr` | knowledge 09; ideas `fundamental_physics` |
| meta | `llm_agents` | none |

A package that does several jobs carries several tags; `pycbc` is
`[searches, parameter_estimation, waveform_modelling]`. Knowledge layer 14, scattering
amplitudes, has no tag because no mapped package serves it. The vocabulary is fixed in
`_checks/scripts/check_software_maps.py`, which fails on a tag outside it, on a
difference between it and this table, and on a tag no map carries.

## The maps

Every map names its source forge and settles the PyPI question, in the table
below and again in its own `SKILL.md`. A check enforces both in each `SKILL.md`.

### Waveform models and generation

| Map | Source | PyPI | What for |
|---|---|---|---|
| [`lalsuite`](lalsuite) | [LIGO GitLab](https://git.ligo.org/lscsoft/lalsuite) | [lalsuite](https://pypi.org/project/lalsuite/) | The reference waveform library, and the conventions everything else is defined against |
| [`pyseobnr`](pyseobnr) | [LIGO GitLab](https://git.ligo.org/waveforms/software/pyseobnr) | [pyseobnr](https://pypi.org/project/pyseobnr/) | SEOBNRv5 aligned-spin, precessing and eccentric EOB models |
| [`teobresums`](teobresums) | [Bitbucket](https://bitbucket.org/eob_ihes/teobresums/) | [teobresums](https://pypi.org/project/teobresums/) | TEOBResumS EOB, including eccentric and hyperbolic orbits |
| [`gwsurrogate`](gwsurrogate) | [GitHub](https://github.com/sxs-collaboration/gwsurrogate) | [gwsurrogate](https://pypi.org/project/gwsurrogate/) | Evaluating NR and BHPT surrogate models |
| [`BHPTNRSurrogate`](BHPTNRSurrogate) | [GitHub](https://github.com/tousifislam/BHPTNRSurrogate) | not on PyPI | BHPT-NR surrogates for large mass ratio |
| [`gwModels`](gwModels) | [GitHub](https://github.com/tousifislam/gwModels) | [gwModels](https://pypi.org/project/gwModels/) | Eccentric higher-mode models, remnant fits, one interface over external models |
| [`WaSABI`](WaSABI) | [GitHub](https://github.com/BlackHolePerturbationToolkit/WaSABI) | not on PyPI | Self-force EMRI waveforms, in Mathematica |
| [`phenomxpy`](phenomxpy) | [GitLab](https://gitlab.com/imrphenom-dev/phenomxpy) | [phenomxpy](https://pypi.org/project/phenomxpy/) | The IMRPhenomT time-domain family in pure Python, a readable second lineage |
| [`WF4Py`](WF4Py) | [GitHub](https://github.com/CosmoStatGW/WF4Py) | not on PyPI | Frequency-domain models in pure numpy, vectorised over a whole catalogue |
| [`jax-nrsur7dq4-nn`](jax-nrsur7dq4-nn) | [GitHub](https://github.com/mpuerrer/jax-nrsur7dq4-nn) | not on PyPI | JAX neural emulator of NRSur7dq4, jit and vmap compatible |
| [`gw_eccentricity`](gw_eccentricity) | [GitHub](https://github.com/vijayvarma392/gw_eccentricity) | [gw-eccentricity](https://pypi.org/project/gw-eccentricity/) | Six eccentricity definitions, all valid, none agreeing |
| [`FastEMRIWaveforms`](FastEMRIWaveforms) | [GitHub](https://github.com/BlackHolePerturbationToolkit/FastEMRIWaveforms) | [fastemriwaveforms](https://pypi.org/project/fastemriwaveforms/) | EMRI waveforms on CPU or GPU from interchangeable trajectory, amplitude, mode-selection and summation modules |
| [`pyEFPE`](pyEFPE) | [GitHub](https://github.com/gmorras/pyEFPE) | not on PyPI | Frequency-domain PN inspiral for binaries both precessing and eccentric; no merger or ringdown |

### Black hole perturbation theory

| Map | Source | PyPI | What for |
|---|---|---|---|
| [`bhptoolkit`](bhptoolkit) | [GitHub](https://github.com/BlackHolePerturbationToolkit) | not on PyPI | Index of the Black Hole Perturbation Toolkit's twenty-four packages, with language and status |
| [`KerrGeoPy`](KerrGeoPy) | [GitHub](https://github.com/BlackHolePerturbationToolkit/KerrGeoPy) | [kerrgeopy](https://pypi.org/project/kerrgeopy/) | Bound and plunging Kerr geodesics: constants of motion, fundamental frequencies, trajectories |

### Building surrogates

| Map | Source | PyPI | What for |
|---|---|---|---|
| [`pysr`](pysr) | [GitHub](https://github.com/MilesCranmer/PySR) | [pysr](https://pypi.org/project/pysr/) | Symbolic regression over a Julia backend, returning a Pareto front of closed forms |
| [`gplearn`](gplearn) | [GitHub](https://github.com/trevorstephens/gplearn) | [gplearn](https://pypi.org/project/gplearn/) | Genetic-programming symbolic regression in pure Python, with protected operators |
| [`rompy`](rompy) | [Bitbucket](https://bitbucket.org/chadgalley/rompy) | [forked-rompy](https://pypi.org/project/forked-rompy/) | Greedy reduced bases, EIM and reduced-order quadrature; the reference implementation, unmaintained since 2018 |
| [`EigROQ`](EigROQ) | [GitHub](https://github.com/gmorras/EigROQ) | not on PyPI | ROQ construction by eigendecomposition, with EIM nodes improved by a local walk |
| [`JenpyROQ`](JenpyROQ) | [GitHub](https://github.com/GCArullo/JenpyROQ) | not on PyPI | Linear and quadratic ROQ bases built from a config file for a chosen parameter box |

### Waveform handling and analysis

| Map | Source | PyPI | What for |
|---|---|---|---|
| [`gwtools`](gwtools) | [Bitbucket](https://bitbucket.org/chadgalley/gwtools) | [gwtools](https://pypi.org/project/gwtools/) | Conversions, alignment, mismatch: the shared layer under most of the rest |
| [`gwModeller`](gwModeller) | [GitHub, restricted](https://github.com/tousifislam/gwModeller) | not on PyPI | PN expressions, six NR catalogs, eccentricity by paper, memory, hybridization |
| [`BHPTutils`](BHPTutils) | [GitHub, restricted](https://github.com/tousifislam/BHPTutils) | not on PyPI | ppBHPT data handling, denoising, NR calibration |
| [`gwMiner`](gwMiner) | [GitHub, restricted](https://github.com/tousifislam/gwMiner) | not on PyPI | Harmonic decomposition of eccentric waveforms, three ways |
| [`pycbc`](pycbc) | [GitHub](https://github.com/gwastro/pycbc) | [PyCBC](https://pypi.org/project/PyCBC/) | Matched filtering, PSDs, template banks, search and inference |
| [`cogwheel`](cogwheel) | [GitHub](https://github.com/jroulet/cogwheel) | [cogwheel-pe](https://pypi.org/project/cogwheel-pe/) | Parameter estimation by relative binning and marginalization |
| [`gwpy`](gwpy) | [GitHub](https://github.com/gwpy/gwpy) | [gwpy](https://pypi.org/project/gwpy/) | The general-purpose data library: series with units and epochs attached |
| [`bilby_pipe`](bilby_pipe) | [LIGO GitLab](https://git.ligo.org/lscsoft/bilby_pipe) | [bilby-pipe](https://pypi.org/project/bilby-pipe/) | One ini file into a full submittable bilby workflow |
| [`jim`](jim) | [GitHub](https://github.com/kazewong/jim) | [jimgw](https://pypi.org/project/jimgw/) | JAX inference with normalizing-flow enhanced MCMC |
| [`dot-PE`](dot-PE) | [GitHub](https://github.com/JonathanMushkin/dot-PE) | not on PyPI | Sampler-free inference and evidence by matrix multiplication |
| [`RIFT`](RIFT) | [GitHub](https://github.com/oshaughn/research-projects-RIT) | [RIFT](https://pypi.org/project/RIFT/) | Exact extrinsic marginalization, fitted intrinsic surface |
| [`gwfast`](gwfast) | [GitHub](https://github.com/CosmoStatGW/gwfast) | [gwfast](https://pypi.org/project/gwfast/) | Fisher forecasts for detector networks, in JAX with automatic differentiation |
| [`CHIMERA`](CHIMERA) | [GitHub](https://github.com/CosmoStatGW/CHIMERA) | [chimera-gw](https://pypi.org/project/chimera-gw/) | Hierarchical standard-siren cosmology, with or without a galaxy catalogue |
| [`GWFish`](GWFish) | [GitHub](https://github.com/janosch314/GWFish) | [GWFish](https://pypi.org/project/GWFish/) | Fisher forecasts with detector motion and localization as a primary output |
| [`gwbench`](gwbench) | [GitLab](https://gitlab.com/sborhanian/gwbench) | [gwbench](https://pypi.org/project/gwbench/) | Fisher forecasts with three derivative routes and Cutler-Vallisneri bias |
| [`bilby`](bilby) | [GitHub](https://github.com/bilby-dev/bilby) | [bilby](https://pypi.org/project/bilby/) | Bayesian inference: priors, likelihoods, seventeen samplers behind one interface, population modelling |
| [`dynesty`](dynesty) | [GitHub](https://github.com/joshspeagle/dynesty) | [dynesty](https://pypi.org/project/dynesty/) | Dynamic nested sampling, the sampler under most bilby runs |
| [`nessai`](nessai) | [GitHub](https://github.com/mj-will/nessai) | [nessai](https://pypi.org/project/nessai/) | Nested sampling with a normalizing-flow proposal trained during the run |
| [`pesummary`](pesummary) | [LIGO GitLab](https://git.ligo.org/lscsoft/pesummary) | [pesummary](https://pypi.org/project/pesummary/) | One file format for every sampler's output, posterior comparison and summary pages |
| [`games-rapid-pe`](games-rapid-pe) | [GitHub](https://github.com/gwastro/games-rapid-pe) | not on PyPI | Reproduction package for GAMES metric-based importance sampling; the sampler lives in PyCBC |
| [`flywheel`](flywheel) | [GitHub](https://github.com/JayWadekar/flywheel) | not on PyPI | Low-latency NSBH parameter estimation with higher modes, adapted from cogwheel |

### Numerical relativity codes and data

| Map | Source | PyPI | What for |
|---|---|---|---|
| [`sxs`](sxs) | [GitHub](https://github.com/sxs-collaboration/sxs) | [sxs](https://pypi.org/project/sxs/) | The SXS catalog: waveforms, horizons, metadata |
| [`scri`](scri) | [GitHub](https://github.com/moble/scri) | [scri](https://pypi.org/project/scri/) | BMS transformations, Bondi charges, asymptotic frames |
| [`mayawaves`](mayawaves) | [GitHub](https://github.com/MayaWaves/mayawaves) | [mayawaves](https://pypi.org/project/mayawaves/) | The Maya catalog and Einstein Toolkit postprocessing |
| [`spectre`](spectre) | [GitHub](https://github.com/sxs-collaboration/spectre) | not on PyPI | Task-based discontinuous Galerkin NR code built to replace SpEC, with Cauchy characteristic evolution |
| [`GRChombo`](GRChombo) | [GitHub](https://github.com/GRTLCollaboration/GRChombo) | not on PyPI | CCZ4 evolution on block-structured AMR, with matter and cosmology |
| [`Dendro-GR`](Dendro-GR) | [GitHub](https://github.com/paralab/Dendro-GR) | not on PyPI | Wavelet-adaptive octree BSSN on multiple GPUs, targeting mass ratios up to 100:1 |
| [`nrpy`](nrpy) | [GitHub](https://github.com/nrpy/nrpy) | [nrpy](https://pypi.org/project/nrpy/) | Symbolic NR code generation: SymPy in, C, CUDA, Einstein Toolkit thorns or JAX out |
| [`kuibit`](kuibit) | [GitHub](https://github.com/Sbozzolo/kuibit) | [kuibit](https://pypi.org/project/kuibit/) | Reading and analysing Einstein Toolkit output: grid functions, horizons, multipoles, waveforms |

### Remnants and ringdown

| Map | Source | PyPI | What for |
|---|---|---|---|
| [`gw_remnant`](gw_remnant) | [GitHub](https://github.com/tousifislam/gw_remnant) | [gw-remnant](https://pypi.org/project/gw-remnant/) | Remnant properties from flux integrals of a waveform |
| [`BHPTNR_Remnant`](BHPTNR_Remnant) | [GitHub](https://github.com/tousifislam/BHPTNR_Remnant) | [BHPTNRremnant](https://pypi.org/project/BHPTNRremnant/) | Remnant fits at large mass ratio |
| [`qnmfits`](qnmfits) | [GitHub](https://github.com/sxs-collaboration/qnmfits) | [qnmfits](https://pypi.org/project/qnmfits/) | Quasinormal mode fitting to ringdowns |
| [`gwtails`](gwtails) | [GitHub](https://github.com/tousifislam/gwtails) | [gwtails](https://pypi.org/project/gwtails/) | Late-time power-law tails after the ringdown |
| [`surfinBH`](surfinBH) | [GitHub](https://github.com/vijayvarma392/surfinBH) | [surfinBH](https://pypi.org/project/surfinBH/) | Remnant mass, spin and kick surrogate fits, with error estimates |
| [`ringdown`](ringdown) | [GitHub](https://github.com/maxisi/ringdown) | [ringdown](https://pypi.org/project/ringdown/) | Bayesian ringdown inference with the start time as a first-class choice |
| [`jaxqualin`](jaxqualin) | [GitHub](https://github.com/mhycheung/jaxqualin) | [jaxqualin](https://pypi.org/project/jaxqualin/) | Agnostic ringdown fitting with free frequencies and stability selection |
| [`qnm`](qnm) | [GitHub](https://github.com/BlackHolePerturbationToolkit/qnm) | [qnm](https://pypi.org/project/qnm/) | Kerr quasinormal frequencies, separation constants and mixing coefficients by Leaver's continued fraction |
| [`bayRing`](bayRing) | [GitHub](https://github.com/GCArullo/bayRing) | [bayRing](https://pypi.org/project/bayRing/) | Bayesian ringdown inference on NR waveforms by nested sampling, with start-time scans |

### Populations and dynamics

| Map | Source | PyPI | What for |
|---|---|---|---|
| [`gwGenealogy`](gwGenealogy) | [GitHub](https://github.com/tousifislam/gwGenealogy) | [gwGenealogy](https://pypi.org/project/gwGenealogy/) | Kicks, retention, hierarchical mergers, IMBH seed growth |
| [`Rapster`](Rapster) | [GitHub](https://github.com/Kkritos/Rapster) | not on PyPI | Cluster population synthesis with explicit formation channels |
| [`cBHBd`](cBHBd) | [GitHub](https://github.com/cBHBd/cBHBd) | [cbhbd](https://pypi.org/project/cbhbd/) | Cluster evolution in a tidal field, plus its BBH mergers |
| [`fastcluster_open`](fastcluster_open) | [GitLab](https://gitlab.com/micmap/fastcluster_open) | not on PyPI | Script-based cluster hierarchical mergers |
| [`precession`](precession) | [GitHub](https://github.com/dgerosa/precession) | [precession](https://pypi.org/project/precession/) | Multi-timescale precessing binary dynamics |
| [`COSMIC`](COSMIC) | [GitHub](https://github.com/COSMIC-PopSynth/COSMIC) | [cosmic-popsynth](https://pypi.org/project/cosmic-popsynth/) | Rapid binary population synthesis, BSE lineage |
| [`COMPAS`](COMPAS) | [GitHub](https://github.com/TeamCOMPAS/COMPAS) | not on PyPI | Rapid binary population synthesis, independent C++ implementation |
| [`CMC`](CMC) | [GitHub](https://github.com/ClusterMonteCarlo/CMC-COSMIC) | not on PyPI | Orbit-averaged Monte Carlo for dense star clusters |
| [`McFACTS`](McFACTS) | [GitHub](https://github.com/McFACTS/McFACTS) | [mcfacts](https://pypi.org/project/mcfacts/) | The full AGN disc channel, capture through merger |
| [`pAGN`](pAGN) | [GitLab](https://gitlab.com/aatrani/pagn) | [pagn](https://pypi.org/project/pagn/) | Parametric AGN disc solutions, the disc McFACTS migrates through |
| [`gwpopulation`](gwpopulation) | [GitHub](https://github.com/ColmTalbot/gwpopulation) | [gwpopulation](https://pypi.org/project/gwpopulation/) | Hierarchical population inference on numpy, cupy or jax |
| [`gwpopulation_pipe`](gwpopulation_pipe) | [LIGO GitLab](https://git.ligo.org/RatesAndPopulations/gwpopulation_pipe) | [gwpopulation-pipe](https://pypi.org/project/gwpopulation-pipe/) | The workflow layer: posterior collection and the selection function |
| [`gravpop`](gravpop) | [GitHub](https://github.com/potatoasad/gravpop) | [gravpop](https://pypi.org/project/gravpop/) | Population features at the edges of a bounded domain |
| [`POSYDON`](POSYDON) | [GitHub](https://github.com/POSYDON-code/POSYDON) | [posydon](https://pypi.org/project/posydon/) | Population synthesis on precomputed MESA grids with machine-learning interpolation |
| [`mobse`](mobse) | [GitLab](https://gitlab.com/micmap/mobse_open) | not on PyPI | MOBSE and MOSSE, a BSE and SSE derivative with metallicity-dependent winds, in Fortran |
| [`gaiamock`](gaiamock) | [GitHub](https://github.com/kareemelbadry/gaiamock) | not on PyPI | Forward model of Gaia epoch astrometry and its orbit-catalogue selection function |

### Lensing

| Map | Source | PyPI | What for |
|---|---|---|---|
| [`gw_lensing`](gw_lensing) | [GitHub](https://github.com/ezquiaga/gw_lensing) | not on PyPI | Optical depth, lensed-event rates, magnification bias |
| [`lensinggw`](lensinggw) | [GitLab](https://gitlab.com/gpagano/lensinggw) | [lensinggw](https://pypi.org/project/lensinggw/) | Image finding, time delays and Morse phases in geometric optics |
| [`glworia`](glworia) | [GitHub](https://github.com/mhycheung/glworia) | [glworia](https://pypi.org/project/glworia/) | The wave-optics amplification factor, where geometric optics fails |
| [`modwaveforms`](modwaveforms) | [GitHub](https://github.com/ezquiaga/modwaveforms) | not on PyPI | Lensed waveforms for bilby: Morse phase, caustics, point lens |
| [`lenstronomy`](lenstronomy) | [GitHub](https://github.com/lenstronomy/lenstronomy) | [lenstronomy](https://pypi.org/project/lenstronomy/) | The lens models and conventions the others are built on |

They answer different questions and the maps say which: how often lensing happens, which
images result, what if geometric optics fails, what the template looks like, and what the
lens model is.

### The differentiable JAX stack

| Map | Source | PyPI | What for |
|---|---|---|---|
| [`ripple`](ripple) | [GitHub](https://github.com/kazewong/ripple) | not on PyPI | Differentiable frequency-domain waveforms |
| [`JaxNRSur`](JaxNRSur) | [GitHub](https://github.com/kazewong/JaxNRSur) | not on PyPI | NR surrogates ported to JAX, accuracy inherited exactly |
| [`flowMC`](flowMC) | [GitHub](https://github.com/kazewong/flowMC) | [flowMC](https://pypi.org/project/flowMC/) | The normalizing-flow sampler under `jim` |
| [`jaxNR`](jaxNR) | [GitHub](https://github.com/kazewong/jaxNR) | not on PyPI | Experimental GPU numerical relativity in JAX |

### Searches, bursts and detector characterisation

| Map | Source | PyPI | What for |
|---|---|---|---|
| [`gstlal`](gstlal) | [LIGO GitLab](https://git.ligo.org/lscsoft/gstlal) | not on PyPI | Streaming matched-filter search as GStreamer elements |
| [`pycWB`](pycWB) | [LIGO GitLab](https://git.ligo.org/yumeng.xu/pycwb) | [PycWB](https://pypi.org/project/PycWB/) | Coherent WaveBurst unmodelled search, modular Python over a C++ core |
| [`bayeswave`](bayeswave) | [LIGO GitLab](https://git.ligo.org/lscsoft/bayeswave) | not on PyPI | Wavelet reconstruction separating signal, glitch and noise |
| [`pyomicron`](pyomicron) | [GitHub](https://github.com/gwpy/pyomicron) | [pyomicron](https://pypi.org/project/pyomicron/) | Workflow around the Omicron trigger generator |
| [`iDQ`](iDQ) | [LIGO GitLab](https://git.ligo.org/reed.essick/iDQ) | [idq](https://pypi.org/project/idq/) | Low-latency statistical data quality from auxiliary channels |
| [`gwIAS-HM`](gwIAS-HM) | [GitHub](https://github.com/JayWadekar/gwIAS-HM) | not on PyPI | The IAS search with higher modes, by mode-by-mode filtering |
| [`TIER_GW`](TIER_GW) | [GitHub](https://github.com/JayWadekar/TIER_GW) | not on PyPI | Machine-learning classifier that augments a search pipeline's detection statistic |

### Alerts, data access and kilonovae

| Map | Source | PyPI | What for |
|---|---|---|---|
| [`gwcelery`](gwcelery) | [LIGO GitLab](https://git.ligo.org/emfollow/gwcelery) | [gwcelery](https://pypi.org/project/gwcelery/) | The low-latency pipeline from detector triggers to public alerts |
| [`ligo-gracedb`](ligo-gracedb) | [LIGO GitLab](https://git.ligo.org/computing/gracedb/client) | [ligo-gracedb](https://pypi.org/project/ligo-gracedb/) | Python client for GraceDB, the database every candidate passes through |
| [`ligo.skymap`](ligo.skymap) | [LIGO GitLab](https://git.ligo.org/lscsoft/ligo.skymap) | [ligo.skymap](https://pypi.org/project/ligo.skymap/) | BAYESTAR rapid localization and the three-dimensional sky-map format |
| [`gwdatafind`](gwdatafind) | [LIGO GitLab](https://git.ligo.org/gwdatafind/gwdatafind) | [gwdatafind](https://pypi.org/project/gwdatafind/) | Frame-file discovery by observatory, frame type and time range |
| [`gwosc`](gwosc) | [LIGO GitLab](https://git.ligo.org/gwosc/client) | [gwosc](https://pypi.org/project/gwosc/) | Client for public GWOSC datasets, event GPS times and strain file URLs |
| [`kilonovanet`](kilonovanet) | [GitHub](https://github.com/klukosiute/kilonovanet) | [kilonovanet](https://pypi.org/project/kilonovanet/) | Conditional variational autoencoder surrogates for kilonova spectra |
| [`surrogate_kne`](surrogate_kne) | [GitHub](https://github.com/markoris/surrogate_kne) | not on PyPI | Gaussian process surrogates for kilonova multiband light curves |

### Pulsar timing, continuous waves and stochastic backgrounds

| Map | Source | PyPI | What for |
|---|---|---|---|
| [`enterprise`](enterprise) | [GitHub](https://github.com/nanograv/enterprise) | [enterprise-pulsar](https://pypi.org/project/enterprise-pulsar/) | NANOGrav's pulsar-timing-array signal model and likelihood |
| [`enterprise_extensions`](enterprise_extensions) | [GitHub](https://github.com/nanograv/enterprise_extensions) | [enterprise_extensions](https://pypi.org/project/enterprise_extensions/) | Standard PTA models, alternative overlap reduction functions, hypermodel selection |
| [`PTMCMCSampler`](PTMCMCSampler) | [GitHub](https://github.com/jellis18/PTMCMCSampler) | [ptmcmcsampler](https://pypi.org/project/ptmcmcsampler/) | Parallel-tempered MCMC that PTA likelihoods are run through |
| [`hasasia`](hasasia) | [GitHub](https://github.com/Hazboun6/hasasia) | [hasasia](https://pypi.org/project/hasasia/) | PTA sensitivity curves from the timing-model projection and noise model |
| [`cwinpy`](cwinpy) | [GitHub](https://github.com/cwinpy/cwinpy) | [cwinpy](https://pypi.org/project/cwinpy/) | Bayesian inference for continuous waves from known pulsars, built on bilby |
| [`PyFstat`](PyFstat) | [GitHub](https://github.com/PyFstat/PyFstat) | [pyfstat](https://pypi.org/project/pyfstat/) | F-statistic continuous-wave searches over LALSuite: grid, MCMC, semi-coherent, transient |
| [`soapcw`](soapcw) | [GitHub](https://github.com/jcbayley/soapcw) | [soapcw](https://pypi.org/project/soapcw/) | SOAP, a Viterbi search tracking a frequency path through the time-frequency plane |
| [`pygwb`](pygwb) | [LIGO GitLab](https://git.ligo.org/pygwb/pygwb) | [pygwb](https://pypi.org/project/pygwb/) | The LVK isotropic stochastic-background pipeline |

### LISA

| Map | Source | PyPI | What for |
|---|---|---|---|
| [`BBHx`](BBHx) | [GitHub](https://github.com/mikekatz04/BBHx) | [bbhx](https://pypi.org/project/bbhx/) | GPU massive black hole binary waveforms, LISA response and heterodyned likelihood |
| [`fastlisaresponse`](fastlisaresponse) | [GitHub](https://github.com/mikekatz04/lisa-on-gpu) | [fastlisaresponse](https://pypi.org/project/fastlisaresponse/) | GPU time-domain LISA response; the repository is named lisa-on-gpu |
| [`lisaanalysistools`](lisaanalysistools) | [GitHub](https://github.com/mikekatz04/LISAanalysistools) | [lisaanalysistools](https://pypi.org/project/lisaanalysistools/) | Sensitivity curves, orbits, data containers and global-fit sampling for LISA |
| [`lisabeta`](lisabeta) | [IN2P3 GitLab](https://gitlab.in2p3.fr/marsat/lisabeta) | [lisabeta](https://pypi.org/project/lisabeta/) | Fourier-domain LISA response and TDI, with Fisher and Bayesian inference |

### LLMs and gravitational wave physics

| Map | Source | PyPI | What for |
|---|---|---|---|
| [`gwBenchmarks`](gwBenchmarks) | [GitHub](https://github.com/tousifislam/gwBenchmarks) | not on PyPI | The benchmark suite these skills must not teach to |
| [`gwAgent`](gwAgent) | [GitHub](https://github.com/tousifislam/gwAgent) | not on PyPI | LLM-driven analytic surrogate discovery, and fast eccentric EOB dynamics |

"Restricted" means the repository did not answer an anonymous request when the map
was made. The map still describes the code, and the `SKILL.md` says so.

## Adding a map

1. Write `CODEMAP.md` from the repository, not from its documentation. Structure first,
   then a module guide, then dependencies, then a working entry point.
2. Write `SKILL.md`. The `description` says *when to load this*. In the conventions
   section, name the traps, the silent ones first.
3. Fill `mapped_against` with the version and date you actually read.
4. Give `repository`, `repository_access` and `pypi`, and echo the first and third in the
   Links table. Verify the URLs resolve rather than assuming the obvious one exists.
5. Keep every path relative to the software.
6. `python ../../run_checks.py` before opening a PR.
