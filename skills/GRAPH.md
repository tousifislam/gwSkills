# The skill graph

**Generated. Do not edit.** Rebuild with

```
python skills/_graph/build_graph.py
```

`run_checks.py` regenerates this file and fails if what is committed differs, so a
stale graph is a failing build rather than a misleading document.

Nodes are knowledge and idea files. Edges are declared dependencies: `requires:` and
`used_by:` in the frontmatter, resolved against the set of identifiers that actually
exist. Software maps are not nodes, because a package is not a claim; they appear as
attachments instead.

## Scale

|  | count |
|---|---|
| Knowledge files | 195 |
| Ideas files | 33 |
| Pitfalls files | 11 |
| Scientific practice files | 13 |
| **Nodes** | **252** |
| `requires` edges declared | 593 |
| `used_by` edges declared | 140 |
| **Dependency edges, union** | **630** |
| `[[wiki-link]]` references in prose | 456 |
| Software attachments | 142 |
| Packages mapped | 112 |

## Structure

**The graph is acyclic**: 0 cycles. This is checked rather than assumed,
because a cycle means either an identifier repointed onto its own file or two files
each claiming to be the other's foundation. Three existed when this was first run and
all three were defects.

**0 isolated nodes.** Every file has at least one edge or one prose link,
so nothing sits in the set without being reachable from it.

Longest dependency chain: **25** steps from a foundation to a leaf.

### Depth distribution

| depth | files | examples |
|---|---|---|
| 0 | 14 | `causal-structure-and-penrose-diagrams`, `cluster-formation-and-fragmentation`, `conventions-and-units`, ... |
| 1 | 14 | `bayesian-parameter-estimation-and-the-fisher-matrix`, `binary-pulsar-tests`, `chandrasekhar-limit-and-degenerate-stars`, ... |
| 2 | 12 | `gauge-transformations-and-lorenz-gauge`, `higher-mode-searches`, `kerr-qnm-spectrum`, ... |
| 3 | 22 | `backwards-one-body`, `black-hole-response-and-late-time-tails`, `calibration-uncertainty-and-what-it-biases`, ... |
| 4 | 20 | `amortized-inference-and-the-training-prior`, `bob-validation-and-the-superkick-disagreement`, `catalogue-error-budgets`, ... |
| 5 | 18 | `conditioning-on-the-noise-and-the-analysis-settings`, `curved-background-perturbations`, `eim-nodes-are-not-optimal-nodes`, ... |
| 6 | 4 | `geometric-optics-regime`, `importance-sampling-and-the-sample-efficiency`, `quadrupole-formula`, ... |
| 7 | 5 | `effective-stress-energy-tensor`, `geodesic-deviation-and-detector-response`, `multipole-moments-and-radiation`, ... |
| 8 | 3 | `burst-sources-and-the-energy-distance-wall`, `circular-binary-strain`, `quadrupole-luminosity` |
| 9 | 2 | `circular-binary-flux`, `gw-frequency-bands` |
| 10 | 5 | `chirp-mass`, `cmb-and-inflationary-background`, `continuous-waves-and-the-spindown-limit`, ... |
| 11 | 10 | `circular-orbital-decay`, `coherent-and-semicoherent-searches`, `cosmological-propagation-and-standard-sirens`, ... |
| 12 | 15 | `amplitudes-to-classical-observables`, `antenna-patterns-and-network-geometry`, `exotic-compact-objects`, ... |
| 13 | 17 | `common-envelope-and-supernova-kicks`, `dynamical-hardening-and-gw-crossover`, `end-to-end-population-inference`, ... |
| 14 | 14 | `circular-orbit-energy-and-flux`, `counterpart-searches-and-the-galaxy-count`, `faster-high-accuracy-waveforms`, ... |
| 15 | 11 | `boundary-to-bound-map`, `core-collapse-and-evaporation`, `final-mass-and-spin`, ... |
| 16 | 12 | `amplitude-and-mpm-waveforms-agree-once-frames-match`, `black-hole-spectroscopy`, `effective-one-body-foundations`, ... |
| 17 | 14 | `alignment-window-dependence`, `bondi-accretion-and-nuclear-length-scales`, `early-universe-backgrounds`, ... |
| 18 | 14 | `black-hole-spectroscopy-programme`, `cosmic-strings`, `eccentric-eob-and-generic-orbits`, ... |
| 19 | 10 | `a-claim-that-cannot-fail-says-nothing`, `dense-cluster-dynamics`, `eccentric-phenom-models`, ... |
| 20 | 6 | `eccentric-inspiral-matched-to-a-circular-merger`, `eccentric-pe-priors-and-anomalies`, `eccentric-precessing-binaries`, ... |
| 21 | 4 | `beyond-adiabatic-emri-dynamics`, `intermediate-mass-ratio-gap`, `strong-inference`, ... |
| 22 | 2 | `discovery-is-a-process-not-an-event`, `generic-emri-waveforms` |
| 23 | 1 | `environmental-effects-in-waveforms` |
| 24 | 2 | `massive-black-hole-environments`, `modified-gravity-waveforms` |
| 25 | 1 | `multiband-binary-evolution` |

## The map

Edges with weight below 3 are omitted for legibility.

```mermaid
graph LR
  subgraph knowledge
    g01fundamentals["01 fundamentals"]
    g02binarydynamics["02 binary dynamics"]
    g03waveformmodelling["03 waveform modelling"]
    g04blackholes["04 black holes"]
    g05environmentaleffects["05 environments"]
    g06propagationandcosmology["06 propagation"]
    g07detectionandinference["07 inference"]
    g08blackholeastrophysics["08 BH astrophysics"]
    g09testsofgeneralrelativity["09 tests of GR"]
    g10numericalrelativity["10 numerical relativity"]
    g11multimessenger["11 multimessenger"]
    g12machinelearning["12 machine learning"]
    g13detectorcharacterization["13 detector characterization"]
    g14scatteringamplitudes["14 scattering amplitudes"]
  end
  subgraph ideas
    ganderson["Anderson"]
    gastrophysics["astrophysics"]
    gchandrasekhar["chandrasekhar"]
    gcosmology["cosmology"]
    gdataanalysis["data analysis"]
    gdirac["Dirac"]
    geinstein["Einstein"]
    gfeynman["Feynman"]
    gfundamentalphysics["fundamental physics"]
    gkuhn["kuhn"]
    gmedawar["Medawar"]
    gparameterestimation["pitfalls: PE"]
    gplatt["Platt"]
    gpoincare["Poincare"]
    gpolya["polya"]
    gpopper["popper"]
    gringdown["ringdown"]
    gsurrogatemodeling["pitfalls: surrogates"]
    gwaveformmodeling["pitfalls: waveforms"]
    gwaveformmodelling["waveform modelling"]
    gwigner["Wigner"]
  end
  gastrophysics -->|24| g08blackholeastrophysics
  gwaveformmodelling -->|20| g03waveformmodelling
  gfundamentalphysics -->|17| g04blackholes
  gdataanalysis -->|16| g07detectionandinference
  g02binarydynamics -->|12| g01fundamentals
  g14scatteringamplitudes -->|12| g02binarydynamics
  gsurrogatemodeling -->|8| g03waveformmodelling
  gastrophysics -->|7| g02binarydynamics
  gcosmology -->|7| g07detectionandinference
  gringdown -->|7| g04blackholes
  gcosmology -->|6| g08blackholeastrophysics
  gfundamentalphysics -->|6| g09testsofgeneralrelativity
  gwaveformmodelling -->|6| g02binarydynamics
  g05environmentaleffects -->|5| g04blackholes
  g07detectionandinference -->|5| g02binarydynamics
  g08blackholeastrophysics -->|5| g02binarydynamics
  g12machinelearning -->|5| g07detectionandinference
  gdataanalysis -->|5| gwaveformmodelling
  gwaveformmodelling -->|5| g04blackholes
  g03waveformmodelling -->|4| g02binarydynamics
  g07detectionandinference -->|4| g01fundamentals
  gcosmology -->|4| g01fundamentals
  gcosmology -->|4| g11multimessenger
  gdataanalysis -->|4| g03waveformmodelling
  gdataanalysis -->|4| g12machinelearning
  gparameterestimation -->|4| g07detectionandinference
  gwaveformmodeling -->|4| g03waveformmodelling
  gwaveformmodeling -->|4| g07detectionandinference
  g07detectionandinference -->|3| g04blackholes
  g11multimessenger -->|3| g08blackholeastrophysics
  gchandrasekhar -->|3| g04blackholes
  geinstein -->|3| g03waveformmodelling
  gfundamentalphysics -->|3| g02binarydynamics
  gfundamentalphysics -->|3| gwaveformmodelling
  gwaveformmodelling -->|3| g07detectionandinference
```

### Who depends on whom

Row depends on column. Knowledge layers are numbered; idea domains are `WM` waveform modelling, `FP` fundamental physics, `A` astrophysics, `C` cosmology, `DA` data analysis.

|  | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 | 13 | 14 | A | A | C | C | DA | D | E | F | FP | K | M | PP | P | P | P | P | R | PS | PW | WM | W |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **01 fundamentals** | 38 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **02 binary dynamics** | 12 | 46 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **03 waveform modelling** |  | 4 | 56 | 2 |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **04 black holes** |  | 2 |  | 36 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **05 environments** |  | 2 |  | 5 | 2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **06 propagation** | 1 | 1 |  |  |  | 3 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **07 inference** | 4 | 5 | 2 | 3 |  | 1 | 29 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **08 BH astrophysics** |  | 5 |  | 2 |  |  |  | 16 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **09 tests of GR** |  | 1 |  | 1 | 1 |  | 1 |  | 3 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **10 numerical relativity** |  |  |  |  |  |  |  |  |  | 14 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **11 multimessenger** | 2 | 1 | 1 |  |  | 1 | 2 | 3 |  |  | 9 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **12 machine learning** | 1 |  |  |  |  |  | 5 |  |  |  | 1 | 12 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **13 detector characterization** |  |  |  |  |  |  |  |  |  |  |  |  | 7 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **14 scattering amplitudes** |  | 12 |  |  |  |  |  |  |  |  |  |  |  | 12 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Anderson** |  | 1 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **astrophysics** | 2 | 7 | 2 | 1 | 2 | 1 | 2 | 24 |  |  | 1 |  |  |  |  | 2 |  |  | 2 |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  | 2 |  |
| **chandrasekhar** |  |  |  | 3 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **cosmology** | 4 |  |  |  |  | 2 | 7 | 6 |  |  | 4 |  |  |  |  |  |  | 2 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |
| **data analysis** | 1 | 1 | 4 |  |  |  | 16 |  |  |  | 1 | 4 |  |  |  |  |  |  | 2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 5 |  |
| **Dirac** |  |  | 2 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Einstein** |  |  | 3 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Feynman** |  |  |  |  |  |  | 2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  | 1 |  |
| **fundamental physics** | 1 | 3 | 2 | 17 |  |  |  | 1 | 6 |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |  |  |  |  |  |  |  |  |  |  | 3 |  |
| **kuhn** |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| **Medawar** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **pitfalls: PE** |  |  | 1 |  |  |  | 4 |  |  |  |  | 1 |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |
| **Platt** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |
| **Poincare** |  | 1 |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **polya** |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |
| **popper** |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **ringdown** |  | 1 | 1 | 7 |  |  | 2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |
| **pitfalls: surrogates** |  |  | 8 |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **pitfalls: waveforms** |  | 1 | 4 |  |  |  | 4 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |
| **waveform modelling** |  | 6 | 20 | 5 | 2 |  | 3 |  | 2 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 6 |  |
| **Wigner** |  | 1 |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

## Load-bearing files

The twenty most depended-upon, by number of files built on them.

| dependents | id | group | title |
|---|---|---|---|
| 17 | `waveform-accuracy-requirements` | 03 waveform modelling | How accurate a waveform model has to be |
| 15 | `pn-order-counting` | 02 binary dynamics | What nPN means, and where each effect first enters |
| 14 | `matched-filtering-optimality` | 07 inference | Why the optimal filter is the signal itself, and why that makes  |
| 13 | `bayesian-parameter-estimation-and-the-fisher-matrix` | 07 inference | Errors fall as one over SNR, and correlations always make them w |
| 12 | `kerr-qnm-spectrum` | 04 black holes | The Kerr spectrum, Zeeman splitting, and the mirror-mode trap |
| 10 | `light-ring-and-the-eikonal-correspondence` | 04 black holes | The light ring, and why a ringdown frequency is an orbital frequ |
| 10 | `quasinormal-mode-definition` | 04 black holes | What a quasinormal mode is, and what it is not |
| 10 | `surrogates-and-the-numerical-relativity-error-floor` | 03 waveform modelling | A surrogate at the simulation error floor cannot be improved by  |
| 9 | `circular-orbital-decay` | 02 binary dynamics | Orbital decay, the chirp, and the coalescence time |
| 8 | `gw-frequency-bands` | 01 fundamentals | Frequency bands, and why each edge is where it is |
| 8 | `posterior-sampling-and-calibration` | 07 inference | How to know a posterior is right, and the one factor that limits |
| 8 | `stochastic-background-detection` | 07 inference | A search whose sensitivity grows as the fourth root of time |
| 7 | `formation-channels` | 08 BH astrophysics | The two formation channels, and what distinguishes them |
| 7 | `hierarchical-population-inference` | 07 inference | The denominator is the whole problem |
| 7 | `inverse-problems-and-non-uniqueness` | 07 inference | A fit that is good is not a decomposition that is right, and the |
| 7 | `modelling-approach-domains` | 03 waveform modelling | Which waveform formalism is valid where |
| 7 | `phenomenological-construction` | 03 waveform modelling | Phenom solves no equation of motion, so calibration is not one i |
| 6 | `chirp-mass` | 02 binary dynamics | The chirp mass, and which frame it is in |
| 6 | `circular-binary-flux` | 02 binary dynamics | Power radiated by a circular binary |
| 6 | `circular-binary-strain` | 01 fundamentals | Strain from a circular binary |

## Foundations and leaves

**14 foundations**, which declare no dependencies of their own. These
are where the set bottoms out, and each should be anchored directly on a primary
source rather than on another file.

**63 leaves**, which nothing yet builds on: 28 in
`knowledge/` and 15 in `ideas/`. A leaf is not a defect. It is either
the current edge of the set or a result nothing has needed yet.

**The ideas tree is not a flat list.** 18 of 33 open
problems have another open problem built on them, so the research directions form a
graph of their own rather than thirty independent entries. The most depended-upon are
below, and they are the ones worth solving first on structural grounds alone.

| dependents | open problem | depended on by |
|---|---|---|
| 6 | `waveform-systematics-at-high-snr` | `high-snr-parameter-estimation`, `report-evidence-against-your-own-hypothesis`, `standard-sirens`, `strong-field-consistency-tests`, `waveform-error-marginalization`, `waveform-systematics-as-parameter-bias` |
| 4 | `global-fit-problem` | `galactic-ultracompact-binaries`, `more-is-different`, `overlapping-lisa-sources`, `unmodelled-discovery-space` |
| 4 | `lisa-waveform-accuracy-gap` | `faster-high-accuracy-waveforms`, `low-mismatch-is-not-pointwise-accuracy`, `strong-field-consistency-tests`, `waveform-error-marginalization` |
| 3 | `environmental-effects-in-waveforms` | `massive-black-hole-environments`, `modified-gravity-waveforms`, `multiband-binary-evolution` |
| 3 | `second-order-self-force-waveforms` | `beyond-adiabatic-emri-dynamics`, `generic-emri-waveforms`, `intermediate-mass-ratio-gap` |
| 2 | `black-hole-spectroscopy-programme` | `good-qnm-fit-not-qnm-detection`, `strong-field-consistency-tests` |

## Layer inversions

The layer numbers claim an order of construction, so an edge from a lower layer to a
higher one is worth looking at. There are **5**.

| file | in | depends on | in | declared by |
|---|---|---|---|---|
| `antenna-patterns-and-network-geometry` | 01 fundamentals | `inclination-and-polarization-amplitudes` | 02 binary dynamics | `used_by` |
| `backwards-one-body` | 03 waveform modelling | `light-ring-and-the-eikonal-correspondence` | 04 black holes | `requires` |
| `the-direct-wave-and-what-bob-explains` | 03 waveform modelling | `light-ring-and-the-eikonal-correspondence` | 04 black holes | `requires` |
| `tidal-phase-and-the-love-number` | 03 waveform modelling | `tov-equation-and-maximum-masses` | 08 BH astrophysics | `requires` |
| `continuous-waves-and-the-spindown-limit` | 07 inference | `tov-equation-and-maximum-masses` | 08 BH astrophysics | `requires` |

**4 are real and are not defects.** A ringdown result genuinely built on the
light ring belongs in the waveform layer while the light ring belongs with black
holes, and the numbering cannot express that without duplicating one of them.

**1 comes from `used_by` rather than `requires`**, which is the direction
recorded below as unmaintained. That edge asserts a dependency the depending file does
not itself declare, so it is an artefact of the reverse index rather than a claim
either file makes.

## What the ideas tree reaches into

Each idea declares the knowledge it is built on, so this is a measure of how much of
the established set a research problem actually needs.

| domain | problems | knowledge files pulled in | layers spanned |
|---|---|---|---|
| astrophysics | 7 | 28 | 9 |
| cosmology | 5 | 15 | 5 |
| data analysis | 6 | 17 | 6 |
| fundamental physics | 6 | 21 | 6 |
| waveform modelling | 9 | 30 | 7 |

**85 of 195 knowledge files** are pulled
in by at least one open problem. The remainder are not unused; they are used by other
knowledge files, and the difference is a rough measure of how much of the set is
foundational rather than close to the research frontier.

## Software attachments

| package | files naming it |
|---|---|
| `bilby` | 19 |
| `lalsuite` | 13 |
| `pycbc` | 13 |
| `cogwheel` | 12 |
| `gwsurrogate` | 9 |
| `bhptoolkit` | 7 |
| `qnm` | 7 |
| `cBHBd` | 6 |
| `qnmfits` | 6 |
| `BHPTNRSurrogate` | 5 |
| `FastEMRIWaveforms` | 5 |
| `Rapster` | 5 |
| `fastcluster_open` | 4 |
| `pyseobnr` | 4 |
| `sxs` | 4 |
| `KerrGeoPy` | 3 |
| `gwfast` | 3 |
| `scri` | 3 |
| `gwGenealogy` | 2 |
| `precession` | 2 |
| `teobresums` | 2 |
| `BHPTNR_Remnant` | 1 |
| `BHPTutils` | 1 |
| `CHIMERA` | 1 |
| `gw_remnant` | 1 |
| `gwtools` | 1 |
| `jax-nrsur7dq4-nn` | 1 |
| `phenomxpy` | 1 |
| `pyEFPE` | 1 |

**29 of 112 mapped packages** are
named by a file. A package nobody names is not unused either, since the maps are
reference material in their own right, but it does mean no result or open problem in
this set currently routes through it.

## A known asymmetry

`requires` is maintained and `used_by` is not. There are
**593** declared `requires` edges against
**140** declared `used_by`, and
**37** of the latter are not confirmed by a `requires` on the other
side. Those are not false statements. "A is used by B" can be true while B's own
`requires` list is incomplete, and the incomplete side is the one that drifted.

**So the reverse index below is derived from the union and supersedes `used_by` for
looking anything up.** The `used_by` field is kept because it is occasionally the only
record that a relationship was noticed, and it is never trusted alone.

### Reverse index

What each file is used by, derived. Files with no dependents are omitted.

| file | depended on by |
|---|---|
| `amortized-inference-and-the-training-prior` | `conditioning-on-the-noise-and-the-analysis-settings`, `importance-sampling-and-the-sample-efficiency`, `neural-posterior-estimation-in-practice`, `prior-dominated-posterior`, `rapid-inference` |
| `amplitudes-to-classical-observables` | `in-in-formalism-and-the-conservative-dissipative-split`, `mathematics-developed-elsewhere-fits`, `scattering-observables-and-the-pm-programme`, `waveform-from-the-five-point-amplitude-and-the-cut` |
| `antenna-patterns-and-network-geometry` | `equivariance-and-the-pose-of-the-data`, `sky-localization-and-the-informative-non-detection` |
| `backwards-one-body` | `bob-validation-and-the-superkick-disagreement`, `mathematical-beauty-as-a-guide`, `the-direct-wave-and-what-bob-explains`, `theoretical-concepts-are-constructed` |
| `bayesian-parameter-estimation-and-the-fisher-matrix` | `amortized-inference-and-the-training-prior`, `degeneracy-removing-coordinates-and-folding`, `global-fit-problem`, `hierarchical-population-inference`, `high-snr-parameter-estimation`, `inverse-problems-and-non-uniqueness`, `pe-priors-lvk-and-ias`, `posterior-sampling-and-calibration`, `prior-dominated-posterior`, `the-distance-inclination-degeneracy-and-alert-vetting`, `waveform-error-marginalization`, `waveform-systematics-as-parameter-bias`, `waveform-systematics-at-high-snr` |
| `beyond-adiabatic-emri-dynamics` | `generic-emri-waveforms` |
| `binary-pulsar-tests` | `modified-gravity-waveforms` |
| `black-hole-response-and-late-time-tails` | `horizon-tests`, `spectral-instability-and-echoes` |
| `black-hole-spectroscopy` | `black-hole-spectroscopy-programme`, `multipolar-no-hair-test` |
| `black-hole-spectroscopy-programme` | `good-qnm-fit-not-qnm-detection`, `strong-field-consistency-tests` |
| `bob-validation-and-the-superkick-disagreement` | `hierarchical-black-hole-growth` |
| `bondi-accretion-and-nuclear-length-scales` | `massive-black-hole-environments`, `massive-black-hole-mass-measurements`, `massive-black-hole-seeds` |
| `boundary-to-bound-map` | `tails-make-the-conservative-dynamics-nonlocal-at-4pm` |
| `burst-sources-and-the-energy-distance-wall` | `cosmic-strings`, `unmodelled-discovery-space` |
| `catalogue-error-budgets` | `lisa-waveform-accuracy-gap`, `surrogate-more-accurate-than-training-data` |
| `causal-structure-and-penrose-diagrams` | `definition-of-a-black-hole`, `horizon-tests` |
| `chandrasekhar-limit-and-degenerate-stars` | `galactic-ultracompact-binaries`, `primordial-black-holes`, `tov-equation-and-maximum-masses` |
| `chirp-mass` | `circular-orbital-decay`, `cosmological-propagation-and-standard-sirens`, `galactic-ultracompact-binaries`, `inclination-and-polarization-amplitudes`, `multiband-binary-evolution`, `taylor-approximants` |
| `choosing-coordinates` | `the-2005-breakthrough` |
| `circular-binary-flux` | `chirp-mass`, `circular-orbit-energy-and-flux`, `circular-orbital-decay`, `effacement-and-tidal-effects`, `peters-mathews-enhancement`, `pn-order-counting` |
| `circular-binary-strain` | `chirp-mass`, `circular-binary-flux`, `gw-frequency-bands`, `inclination-and-polarization-amplitudes`, `mismatch-in-practice`, `taylor-approximants` |
| `circular-orbit-energy-and-flux` | `final-mass-and-spin`, `orbital-stability-criterion`, `spin-orbit-and-spin-spin`, `taylor-approximants` |
| `circular-orbital-decay` | `dynamical-hardening-and-gw-crossover`, `galactic-ultracompact-binaries`, `innermost-circular-orbit`, `mismatch-in-practice`, `multiband-binary-evolution`, `overlapping-lisa-sources`, `post-adiabatic-hereditary-integrals`, `pulsar-timing-residuals-and-noise`, `taylor-approximants` |
| `cluster-formation-and-fragmentation` | `chandrasekhar-limit-and-degenerate-stars`, `hierarchical-black-hole-growth`, `seeds-and-the-high-redshift-growth-problem`, `star-cluster-dynamics` |
| `cmb-and-inflationary-background` | `early-universe-backgrounds`, `phase-transitions` |
| `common-envelope-and-supernova-kicks` | `galactic-ultracompact-binaries`, `roche-lobes-and-mass-transfer` |
| `continuous-waves-and-the-spindown-limit` | `coherent-and-semicoherent-searches` |
| `conventions-and-units` | `metric-perturbation-and-linearization`, `quadrupole-formula` |
| `core-collapse-and-evaporation` | `intermediate-mass-black-holes`, `massive-black-hole-seeds` |
| `cosmological-propagation-and-standard-sirens` | `gw170817-and-the-speed-of-gravity`, `hierarchical-population-inference`, `massive-black-hole-seeds`, `phase-transitions`, `standard-sirens`, `wave-lensing-and-the-morse-phase` |
| `counterpart-searches-and-the-galaxy-count` | `kilonova-timescales-and-the-opacity-split`, `real-time-inference-for-neutron-star-mergers`, `standard-sirens` |
| `curved-background-perturbations` | `effective-stress-energy-tensor`, `geometric-optics-regime` |
| `data-quality-vetoes-and-the-marginal-event` | `duty-factor-and-coincident-observing-time`, `environmental-coupling-and-event-validation`, `what-detchar-does-and-at-what-latency` |
| `definition-of-a-black-hole` | `exotic-compact-objects`, `horizon-tests` |
| `degeneracy-removing-coordinates-and-folding` | `high-snr-parameter-estimation` |
| `detection-thresholds-and-coincidence` | `coherent-and-semicoherent-searches`, `higher-mode-searches`, `learned-classifiers-and-the-likelihood-ratio`, `search-pipeline-architecture`, `stochastic-background-detection`, `unmodelled-discovery-space` |
| `detector-characterization-and-noise-subtraction` | `the-mlgwsc-benchmark` |
| `duty-factor-and-coincident-observing-time` | `the-noise-budget-and-where-sensitivity-comes-from` |
| `dynamical-friction-and-accretion` | `environmental-dephasing`, `environmental-effects-in-waveforms`, `exact-black-holes-in-matter`, `massive-black-hole-environments` |
| `dynamical-hardening-and-gw-crossover` | `dense-cluster-dynamics`, `massive-black-hole-binaries`, `star-cluster-dynamics` |
| `early-universe-backgrounds` | `cosmic-strings`, `phase-transitions` |
| `eccentric-eob-and-generic-orbits` | `eccentric-pe-priors-and-anomalies`, `eccentric-phenom-models`, `eccentric-precessing-binaries`, `eccentric-surrogates-and-the-radial-phase` |
| `eccentric-phenom-models` | `eccentric-pe-priors-and-anomalies`, `eccentric-precessing-binaries` |
| `eccentric-precessing-binaries` | `strong-inference` |
| `eccentric-surrogates-and-the-radial-phase` | `eccentric-inspiral-matched-to-a-circular-merger`, `eccentric-precessing-binaries` |
| `eccentricity-evolution` | `dense-cluster-dynamics`, `dynamical-hardening-and-gw-crossover`, `eccentric-pe-priors-and-anomalies`, `formation-channels`, `multiband-binary-evolution`, `quasi-keplerian-eccentricities` |
| `effacement-and-tidal-effects` | `exotic-compact-objects`, `more-is-different` |
| `effective-one-body-foundations` | `eccentric-eob-and-generic-orbits`, `eob-waveform-models`, `equatorial-asymmetry-and-the-recoil`, `post-minkowskian-eob-waveforms`, `resummation-and-the-logarithm-trap`, `theoretical-concepts-are-constructed` |
| `effective-stress-energy-tensor` | `burst-sources-and-the-energy-distance-wall`, `quadrupole-luminosity` |
| `empirical-interpolation-and-reduced-order-quadrature` | `eim-nodes-are-not-optimal-nodes`, `faster-high-accuracy-waveforms`, `generic-emri-waveforms`, `hp-greedy-and-local-reduced-bases`, `the-parametric-fit-is-the-remaining-free-choice` |
| `environmental-coupling-and-event-validation` | `what-detchar-does-and-at-what-latency` |
| `environmental-dephasing` | `environmental-effects-in-waveforms`, `massive-black-hole-environments`, `parametrized-post-einsteinian-framework` |
| `environmental-effects-in-waveforms` | `massive-black-hole-environments`, `modified-gravity-waveforms`, `multiband-binary-evolution` |
| `eob-beyond-general-relativity` | `modified-gravity-waveforms` |
| `eob-waveform-models` | `post-minkowskian-eob-waveforms`, `seobnrv5-construction` |
| `equatorial-asymmetry-and-the-recoil` | `hierarchical-black-hole-growth`, `twisting-up-and-its-limits` |
| `excitation-factors` | `black-hole-spectroscopy`, `black-hole-spectroscopy-programme`, `good-qnm-fit-not-qnm-detection`, `inverse-problems-and-non-uniqueness`, `overtone-start-time-dependence`, `spherical-spheroidal-mode-mixing` |
| `faster-high-accuracy-waveforms` | `global-fit-problem`, `rapid-inference` |
| `final-mass-and-spin` | `black-hole-spectroscopy`, `black-hole-spectroscopy-programme`, `hierarchical-black-hole-growth`, `massive-black-hole-growth`, `strong-field-consistency-tests`, `ultralight-fields` |
| `first-law-and-self-force-comparison` | `second-order-self-force-waveforms`, `the-adm-hamiltonian-lineage` |
| `fitting-factor-and-detection-rate` | `eccentric-inspiral-matched-to-a-circular-merger` |
| `formation-channels` | `common-envelope-and-supernova-kicks`, `dense-cluster-dynamics`, `dynamical-hardening-and-gw-crossover`, `hierarchical-black-hole-growth`, `massive-black-hole-growth`, `multiband-binary-evolution`, `primordial-black-holes` |
| `gauge-invariant-metric-decomposition` | `local-definition-of-gws`, `poisson-vs-wave-equations` |
| `gauge-transformations-and-lorenz-gauge` | `gauge-invariant-metric-decomposition`, `linearized-einstein-equations`, `retarded-solution-and-far-zone`, `transverse-traceless-gauge` |
| `generic-emri-waveforms` | `environmental-effects-in-waveforms` |
| `geodesic-deviation-and-detector-response` | `antenna-patterns-and-network-geometry` |
| `geometric-optics-regime` | `cmb-and-inflationary-background`, `effective-stress-energy-tensor`, `short-wave-expansion` |
| `global-fit-problem` | `galactic-ultracompact-binaries`, `more-is-different`, `overlapping-lisa-sources`, `unmodelled-discovery-space` |
| `good-qnm-fit-not-qnm-detection` | `the-first-principle-is-not-to-fool-yourself`, `verification-is-not-proof` |
| `gw-frequency-bands` | `cmb-and-inflationary-background`, `continuous-waves-and-the-spindown-limit`, `cosmic-strings`, `intermediate-mass-black-holes`, `multiband-binary-evolution`, `overlapping-lisa-sources`, `phase-transitions`, `ultralight-fields` |
| `gw-polarizations` | `geodesic-deviation-and-detector-response`, `spherical-harmonic-modes`, `test-mass-motion-and-proper-distance` |
| `gw170817-and-the-speed-of-gravity` | `counterpart-searches-and-the-galaxy-count` |
| `hellings-downs-correlation` | `cosmic-strings`, `early-universe-backgrounds`, `massive-black-hole-environments`, `pulsar-timing-residuals-and-noise` |
| `hierarchical-black-hole-growth` | `dense-cluster-dynamics`, `intermediate-mass-black-holes` |
| `hierarchical-population-inference` | `dense-cluster-dynamics`, `end-to-end-population-inference`, `pe-priors-lvk-and-ias`, `primordial-black-holes`, `prior-dominated-posterior`, `standard-sirens`, `waveform-systematics-at-high-snr` |
| `high-snr-parameter-estimation` | `waveform-systematics-as-parameter-bias` |
| `higher-mode-searches` | `multipolar-no-hair-test`, `search-pipeline-architecture` |
| `horizon-tests` | `exotic-compact-objects` |
| `hybridisation-and-the-length-of-a-simulation` | `alignment-window-dependence`, `intermediate-mass-ratio-gap` |
| `importance-sampling-and-the-sample-efficiency` | `rapid-inference` |
| `inclination-and-polarization-amplitudes` | `antenna-patterns-and-network-geometry`, `mismatch-in-practice`, `spherical-harmonic-modes`, `the-distance-inclination-degeneracy-and-alert-vetting` |
| `initial-data-and-junk-radiation` | `catalogue-error-budgets`, `waveform-extraction-and-the-error-budget` |
| `innermost-circular-orbit` | `beyond-adiabatic-emri-dynamics`, `effective-one-body-foundations`, `intermediate-mass-black-holes`, `massive-black-hole-growth`, `orbital-stability-criterion` |
| `inverse-problems-and-non-uniqueness` | `a-claim-that-cannot-fail-says-nothing`, `good-qnm-fit-not-qnm-detection`, `kilonova-surrogates-and-the-ejecta-tension`, `overtone-start-time-dependence`, `report-evidence-against-your-own-hypothesis`, `the-first-principle-is-not-to-fool-yourself`, `verification-is-not-proof` |
| `irreducible-mass-and-energy-extraction` | `final-mass-and-spin`, `spectral-instability-and-echoes`, `superradiance`, `teukolsky-asymptotics-and-boundary-conditions` |
| `kerr-geodesics-and-the-carter-constant` | `beyond-adiabatic-emri-dynamics`, `generic-emri-waveforms`, `photon-orbits-and-the-black-hole-shadow`, `second-order-self-force-waveforms` |
| `kerr-qnm-spectrum` | `black-hole-spectroscopy`, `black-hole-spectroscopy-programme`, `excitation-factors`, `final-mass-and-spin`, `inverse-problems-and-non-uniqueness`, `overtone-start-time-dependence`, `seeds-and-the-high-redshift-growth-problem`, `spherical-spheroidal-mode-mixing`, `spherical-vs-spheroidal-harmonics`, `superradiance`, `teukolsky-equation`, `ultralight-fields` |
| `kilonova-timescales-and-the-opacity-split` | `kilonova-surrogates-and-the-ejecta-tension`, `r-process-heating-and-the-kilonova-luminosity` |
| `learned-classifiers-and-the-likelihood-ratio` | `the-mlgwsc-benchmark` |
| `light-ring-and-the-eikonal-correspondence` | `backwards-one-body`, `black-hole-response-and-late-time-tails`, `black-hole-spectroscopy`, `dynamical-friction-and-accretion`, `exact-black-holes-in-matter`, `mathematics-developed-elsewhere-fits`, `photon-orbits-and-the-black-hole-shadow`, `spectral-instability-and-echoes`, `the-direct-wave-and-what-bob-explains`, `tidally-perturbed-black-holes` |
| `linearized-einstein-equations` | `retarded-solution-and-far-zone`, `transverse-traceless-gauge` |
| `lisa-analysis-regime` | `faster-high-accuracy-waveforms`, `global-fit-problem`, `lisa-waveform-accuracy-gap`, `modelling-approach-domains`, `overlapping-lisa-sources`, `unmodelled-discovery-space` |
| `lisa-waveform-accuracy-gap` | `faster-high-accuracy-waveforms`, `low-mismatch-is-not-pointwise-accuracy`, `strong-field-consistency-tests`, `waveform-error-marginalization` |
| `local-definition-of-gws` | `geometric-optics-regime` |
| `massive-black-hole-binaries` | `massive-black-hole-environments`, `massive-black-hole-seeds` |
| `massive-black-hole-growth` | `bondi-accretion-and-nuclear-length-scales`, `massive-black-hole-binaries`, `massive-black-hole-environments`, `massive-black-hole-seeds`, `seeds-and-the-high-redshift-growth-problem` |
| `massive-black-hole-mass-measurements` | `intermediate-mass-black-holes`, `ultralight-fields` |
| `massive-black-hole-seeds` | `strong-inference` |
| `matched-filtering-optimality` | `bayesian-parameter-estimation-and-the-fisher-matrix`, `coherent-and-semicoherent-searches`, `continuous-waves-and-the-spindown-limit`, `detection-thresholds-and-coincidence`, `hellings-downs-correlation`, `high-snr-parameter-estimation`, `higher-mode-searches`, `inverse-problems-and-non-uniqueness`, `learned-classifiers-and-the-likelihood-ratio`, `mismatch-depends-on-mass-and-psd`, `mismatch-in-practice`, `search-pipeline-architecture`, `stochastic-background-detection`, `unmodelled-discovery-space` |
| `matter-and-the-astrophysical-reach` | `neutrino-transport-and-the-electron-fraction` |
| `merger-rate-densities` | `dense-cluster-dynamics`, `early-universe-backgrounds`, `hierarchical-black-hole-growth`, `primordial-black-holes`, `r-process-heating-and-the-kilonova-luminosity` |
| `metric-perturbation-and-linearization` | `curved-background-perturbations`, `gauge-transformations-and-lorenz-gauge`, `linearized-einstein-equations` |
| `mismatch-in-practice` | `alignment-window-dependence`, `high-snr-parameter-estimation`, `lisa-waveform-accuracy-gap`, `low-mismatch-is-not-pointwise-accuracy`, `mismatch-depends-on-mass-and-psd` |
| `modelling-approach-domains` | `backwards-one-body`, `effective-one-body-foundations`, `intermediate-mass-ratio-gap`, `more-is-different`, `phenomenological-construction`, `self-force-information-in-eob`, `surrogates-and-the-numerical-relativity-error-floor` |
| `modified-gravity-waveforms` | `multiband-binary-evolution` |
| `multibanding-and-the-phase-curvature` | `faster-high-accuracy-waveforms` |
| `multipolar-no-hair-test` | `black-hole-spectroscopy-programme`, `strong-field-consistency-tests` |
| `multipolar-post-minkowskian-construction` | `amplitude-and-mpm-waveforms-agree-once-frames-match`, `tails-and-hereditary-integrals` |
| `multipole-moments-and-radiation` | `circular-binary-strain`, `continuous-waves-and-the-spindown-limit` |
| `neural-posterior-estimation-and-js-divergence` | `amortized-inference-and-the-training-prior`, `neural-posterior-estimation-in-practice`, `rapid-inference` |
| `neural-posterior-estimation-in-practice` | `end-to-end-population-inference`, `equivariance-and-the-pose-of-the-data`, `importance-sampling-and-the-sample-efficiency`, `real-time-inference-for-neutron-star-mergers` |
| `nonlinear-memory` | `soft-expansion-fixes-memory-and-tails-from-momenta-alone` |
| `opacity-composition-and-the-kilonova-colour` | `kilonova-surrogates-and-the-ejecta-tension` |
| `orbital-precession-and-the-carrier-phase` | `beyond-adiabatic-emri-dynamics`, `eccentric-precessing-binaries` |
| `orbital-stability-criterion` | `effective-one-body-foundations` |
| `overlapping-lisa-sources` | `early-universe-backgrounds`, `galactic-ultracompact-binaries` |
| `parametrized-post-einsteinian-framework` | `environmental-effects-in-waveforms`, `modified-gravity-waveforms` |
| `pe-priors-lvk-and-ias` | `eccentric-pe-priors-and-anomalies` |
| `perturbation-theory-calibrated-to-numerical-relativity` | `intermediate-mass-ratio-gap` |
| `peters-mathews-enhancement` | `eccentricity-evolution` |
| `phenomenological-construction` | `eccentric-phenom-models`, `multibanding-and-the-phase-curvature`, `ringdown-mode-mixing`, `stationary-phase-and-the-time-domain-families`, `theoretical-concepts-are-constructed`, `tidal-phase-and-the-love-number`, `twisting-up-and-its-limits` |
| `pn-order-counting` | `circular-orbit-energy-and-flux`, `effacement-and-tidal-effects`, `environmental-dephasing`, `environmental-effects-in-waveforms`, `innermost-circular-orbit`, `modified-gravity-waveforms`, `multipolar-post-minkowskian-construction`, `nonlinear-memory`, `parametrized-post-einsteinian-framework`, `post-minkowskian-expansion`, `quasi-keplerian-eccentricities`, `regularization-and-ambiguity-parameters`, `spin-supplementary-conditions`, `tails-and-hereditary-integrals`, `taylor-approximants` |
| `poisson-vs-wave-equations` | `geodesic-deviation-and-detector-response`, `local-definition-of-gws` |
| `post-adiabatic-hereditary-integrals` | `circular-orbit-energy-and-flux`, `tails-make-the-conservative-dynamics-nonlocal-at-4pm` |
| `post-minkowskian-expansion` | `amplitudes-to-classical-observables`, `boundary-to-bound-map`, `post-minkowskian-eob-waveforms`, `scattering-observables-and-the-pm-programme` |
| `posterior-sampling-and-calibration` | `degeneracy-removing-coordinates-and-folding`, `global-fit-problem`, `high-snr-parameter-estimation`, `neural-posterior-estimation-and-js-divergence`, `pe-priors-lvk-and-ias`, `prior-dominated-posterior`, `rapid-inference`, `waveform-error-marginalization` |
| `primordial-black-holes` | `a-claim-that-cannot-fail-says-nothing`, `strong-inference` |
| `quadrupole-formula` | `circular-binary-strain`, `continuous-waves-and-the-spindown-limit`, `multipole-moments-and-radiation`, `quadrupole-luminosity`, `self-gravitating-sources`, `taylor-approximants` |
| `quadrupole-luminosity` | `amplitude-and-mpm-waveforms-agree-once-frames-match`, `circular-binary-flux`, `eccentricity-evolution`, `peters-mathews-enhancement`, `radiation-reaction-enters-through-angular-momentum-first` |
| `quasi-keplerian-eccentricities` | `eccentric-pe-priors-and-anomalies`, `eccentric-precessing-binaries`, `some-structures-are-conventions` |
| `quasinormal-mode-definition` | `black-hole-response-and-late-time-tails`, `black-hole-spectroscopy`, `excitation-factors`, `good-qnm-fit-not-qnm-detection`, `inverse-problems-and-non-uniqueness`, `kerr-qnm-spectrum`, `light-ring-and-the-eikonal-correspondence`, `overtone-start-time-dependence`, `schwarzschild-qnm-spectrum`, `teukolsky-equation` |
| `r-process-heating-and-the-kilonova-luminosity` | `opacity-composition-and-the-kilonova-colour` |
| `radiation-reaction-enters-through-angular-momentum-first` | `in-in-formalism-and-the-conservative-dissipative-split`, `tails-make-the-conservative-dynamics-nonlocal-at-4pm` |
| `real-time-inference-for-neutron-star-mergers` | `rapid-inference` |
| `reduced-basis-and-the-greedy-algorithm` | `empirical-interpolation-and-reduced-order-quadrature`, `faster-high-accuracy-waveforms`, `hp-greedy-and-local-reduced-bases`, `surrogate-more-accurate-than-training-data`, `surrogates-and-the-numerical-relativity-error-floor`, `surrogates-for-exotic-compact-objects` |
| `regularization-and-ambiguity-parameters` | `first-law-and-self-force-comparison` |
| `report-evidence-against-your-own-hypothesis` | `the-paper-misrepresents-the-reasoning` |
| `resummation-and-the-logarithm-trap` | `eccentric-eob-and-generic-orbits`, `mathematical-beauty-as-a-guide`, `seobnrv5-construction` |
| `retarded-solution-and-far-zone` | `multipolar-post-minkowskian-construction`, `quadrupole-formula` |
| `ringdown-mode-mixing` | `multibanding-and-the-phase-curvature`, `spherical-vs-spheroidal-harmonics` |
| `roche-lobes-and-mass-transfer` | `galactic-ultracompact-binaries` |
| `scattering-observables-and-the-pm-programme` | `boundary-to-bound-map`, `radiation-reaction-enters-through-angular-momentum-first`, `test-body-scattering-angle-and-the-pm-coefficients`, `waveform-from-the-five-point-amplitude-and-the-cut` |
| `schwarzschild-qnm-spectrum` | `black-hole-spectroscopy`, `kerr-qnm-spectrum`, `light-ring-and-the-eikonal-correspondence` |
| `search-pipeline-architecture` | `coherent-and-semicoherent-searches`, `unmodelled-discovery-space` |
| `second-order-self-force-waveforms` | `beyond-adiabatic-emri-dynamics`, `generic-emri-waveforms`, `intermediate-mass-ratio-gap` |
| `seeds-and-the-high-redshift-growth-problem` | `intermediate-mass-black-holes`, `massive-black-hole-seeds`, `primordial-black-holes` |
| `self-force-information-in-eob` | `second-order-self-force-waveforms` |
| `self-gravitating-sources` | `circular-binary-strain` |
| `seobnrv5-construction` | `eob-beyond-general-relativity`, `self-force-information-in-eob` |
| `short-wave-expansion` | `cosmological-propagation-and-standard-sirens`, `wave-lensing-and-the-morse-phase` |
| `sky-localization-and-the-informative-non-detection` | `counterpart-searches-and-the-galaxy-count`, `standard-sirens` |
| `soft-expansion-fixes-memory-and-tails-from-momenta-alone` | `amplitude-and-mpm-waveforms-agree-once-frames-match` |
| `spectral-instability-and-echoes` | `black-hole-spectroscopy`, `black-hole-spectroscopy-programme`, `exact-black-holes-in-matter`, `horizon-tests`, `simplicity-as-a-mark-of-truth` |
| `spherical-harmonic-modes` | `black-hole-spectroscopy-programme`, `frequency-domain-sign-conventions`, `spherical-spheroidal-mode-mixing`, `spherical-vs-spheroidal-harmonics` |
| `spherical-spheroidal-mode-mixing` | `black-hole-spectroscopy`, `some-structures-are-conventions`, `spherical-vs-spheroidal-harmonics` |
| `spin-orbit-and-spin-spin` | `orbital-precession-and-the-carrier-phase`, `taylor-approximants` |
| `spin-supplementary-conditions` | `first-law-and-self-force-comparison`, `formation-channels`, `orbital-precession-and-the-carrier-phase`, `spin-orbit-and-spin-spin` |
| `star-cluster-dynamics` | `core-collapse-and-evaporation`, `dense-cluster-dynamics`, `hierarchical-black-hole-growth`, `intermediate-mass-black-holes` |
| `stationary-phase-and-the-time-domain-families` | `frequency-domain-sign-conventions`, `twisting-up-and-its-limits` |
| `stochastic-background-detection` | `coherent-and-semicoherent-searches`, `cosmic-strings`, `early-universe-backgrounds`, `global-fit-problem`, `hellings-downs-correlation`, `overlapping-lisa-sources`, `phase-transitions`, `unmodelled-discovery-space` |
| `superradiance` | `exotic-compact-objects`, `teukolsky-asymptotics-and-boundary-conditions`, `ultralight-fields` |
| `surrogates-and-the-numerical-relativity-error-floor` | `eccentric-surrogates-and-the-radial-phase`, `hybridisation-and-the-length-of-a-simulation`, `lisa-waveform-accuracy-gap`, `mean-error-hides-worst-case`, `mismatch-depends-on-mass-and-psd`, `remnant-surrogates`, `surrogate-more-accurate-than-training-data`, `surrogates-for-exotic-compact-objects`, `the-dimensionality-wall-in-surrogate-training`, `the-parametric-fit-is-the-remaining-free-choice` |
| `tails-and-hereditary-integrals` | `circular-orbit-energy-and-flux`, `nonlinear-memory`, `post-adiabatic-hereditary-integrals`, `soft-expansion-fixes-memory-and-tails-from-momenta-alone`, `tails-make-the-conservative-dynamics-nonlocal-at-4pm` |
| `tails-make-the-conservative-dynamics-nonlocal-at-4pm` | `in-in-formalism-and-the-conservative-dissipative-split` |
| `taylor-approximants` | `alignment-window-dependence`, `environmental-dephasing` |
| `test-body-scattering-angle-and-the-pm-coefficients` | `boundary-to-bound-map` |
| `test-mass-motion-and-proper-distance` | `geodesic-deviation-and-detector-response` |
| `testing-strategy-and-theory-requirements` | `binary-pulsar-tests`, `modified-gravity-waveforms`, `multipolar-no-hair-test`, `parametrized-post-einsteinian-framework`, `strong-field-consistency-tests`, `waveform-systematics-at-high-snr` |
| `teukolsky-equation` | `generic-emri-waveforms`, `kerr-geodesics-and-the-carter-constant`, `second-order-self-force-waveforms`, `simplicity-as-a-mark-of-truth`, `spherical-spheroidal-mode-mixing`, `teukolsky-asymptotics-and-boundary-conditions` |
| `the-2005-breakthrough` | `discovery-is-a-process-not-an-event`, `matter-and-the-astrophysical-reach`, `numerical-relativity-beyond-waveforms`, `waveform-extraction-and-the-error-budget` |
| `the-3plus1-decomposition-and-hyperbolicity` | `choosing-coordinates`, `initial-data-and-junk-radiation`, `matter-and-the-astrophysical-reach`, `numerical-relativity-beyond-waveforms`, `the-2005-breakthrough`, `waveform-extraction-and-the-error-budget` |
| `the-dimensionality-wall-in-surrogate-training` | `eccentric-precessing-binaries`, `hp-greedy-and-local-reduced-bases`, `mean-error-hides-worst-case`, `perturbation-theory-calibrated-to-numerical-relativity`, `surrogate-more-accurate-than-training-data` |
| `the-distance-inclination-degeneracy-and-alert-vetting` | `counterpart-searches-and-the-galaxy-count`, `standard-sirens` |
| `the-first-principle-is-not-to-fool-yourself` | `the-paper-misrepresents-the-reasoning` |
| `the-mlgwsc-benchmark` | `signal-duration-and-the-analysis-window` |
| `the-noise-budget-and-where-sensitivity-comes-from` | `calibration-uncertainty-and-what-it-biases`, `quantum-noise-and-the-standard-quantum-limit` |
| `the-paper-misrepresents-the-reasoning` | `discovery-is-a-process-not-an-event` |
| `the-parametric-fit-is-the-remaining-free-choice` | `eim-nodes-are-not-optimal-nodes`, `kilonova-surrogates-and-the-ejecta-tension`, `surrogates-for-exotic-compact-objects` |
| `tidal-phase-and-the-love-number` | `exotic-compact-objects` |
| `tov-equation-and-maximum-masses` | `continuous-waves-and-the-spindown-limit`, `formation-channels`, `opacity-composition-and-the-kilonova-colour`, `primordial-black-holes`, `tidal-phase-and-the-love-number`, `what-emits-light-and-what-does-not` |
| `transverse-traceless-gauge` | `curved-background-perturbations`, `gw-polarizations`, `local-definition-of-gws`, `test-mass-motion-and-proper-distance`, `tt-projection-operator` |
| `tt-projection-operator` | `inclination-and-polarization-amplitudes`, `quadrupole-formula`, `quadrupole-luminosity`, `spherical-harmonic-modes` |
| `twisting-up-and-its-limits` | `eccentric-precessing-binaries` |
| `vanishing-tidal-love-numbers` | `exotic-compact-objects`, `horizon-tests`, `mathematical-beauty-as-a-guide`, `simplicity-as-a-mark-of-truth`, `tidally-perturbed-black-holes` |
| `waveform-accuracy-requirements` | `eccentric-inspiral-matched-to-a-circular-merger`, `empirical-interpolation-and-reduced-order-quadrature`, `eob-waveform-models`, `fitting-factor-and-detection-rate`, `intermediate-mass-ratio-gap`, `lisa-analysis-regime`, `lisa-waveform-accuracy-gap`, `low-mismatch-is-not-pointwise-accuracy`, `mean-error-hides-worst-case`, `mismatch-depends-on-mass-and-psd`, `modelling-approach-domains`, `second-order-self-force-waveforms`, `surrogates-for-exotic-compact-objects`, `the-parametric-fit-is-the-remaining-free-choice`, `waveform-error-marginalization`, `waveform-systematics-as-parameter-bias`, `waveform-systematics-at-high-snr` |
| `waveform-extraction-and-the-error-budget` | `catalogue-error-budgets` |
| `waveform-from-the-five-point-amplitude-and-the-cut` | `amplitude-and-mpm-waveforms-agree-once-frames-match`, `soft-expansion-fixes-memory-and-tails-from-momenta-alone` |
| `waveform-systematics-at-high-snr` | `high-snr-parameter-estimation`, `report-evidence-against-your-own-hypothesis`, `standard-sirens`, `strong-field-consistency-tests`, `waveform-error-marginalization`, `waveform-systematics-as-parameter-bias` |
| `what-emits-light-and-what-does-not` | `counterpart-searches-and-the-galaxy-count`, `intermediate-mass-black-holes` |
