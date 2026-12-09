# gwSkills

[![Website](https://img.shields.io/badge/Website-tousifislam.com%2FgwSkills-0b5d63)](https://tousifislam.com/gwSkills/)
[![arXiv](https://img.shields.io/badge/arXiv-2612.10543-b31b1b)](https://arxiv.org/abs/2612.10543)

Machine-readable gravitational-wave domain knowledge, for agents and for people.

Much of the field's working knowledge is passed on in group meetings rather than written
down: which eccentricity definition a paper means (there are three, and none is gauge
invariant), why one mismatch disagrees with another by a factor of 23, which of a model's
quoted accuracies can be reproduced. gwSkills encodes it as agent skills, with citations
and executable checks.

The library and its use by coding agents are described in Islam, Zhou & Wadekar,
[arXiv:2612.10543](https://arxiv.org/abs/2612.10543), and Islam & Wadekar,
[arXiv:2612.10544](https://arxiv.org/abs/2612.10544); see [Citing](#citing).

## Sister repositories

[![gwBenchmarks](https://img.shields.io/badge/GitHub-gwBenchmarks-181717?logo=github)](https://github.com/tousifislam/gwBenchmarks)
[![kickbench](https://img.shields.io/badge/GitHub-kickbench-181717?logo=github)](https://github.com/tousifislam/kickbench-tutorial/tree/main/kickbench)
[![GWAgent](https://img.shields.io/badge/GitHub-GWAgent-181717?logo=github)](https://github.com/tousifislam/GWAgent)

- gwBenchmarks: benchmark suite measuring whether LLM coding agents can do high-precision gravitational-wave modelling (arXiv:2605.11269).
- kickbench: tutorial for the black-hole recoil benchmark of arXiv:2612.10544, with agents run with and without skills and a validation loop.
- GWAgent: agentic workflow that builds interpretable analytic surrogates from simulation data (arXiv:2605.11280).

## Layout

```
skills/
  knowledge/         fourteen layers of source-anchored physics
  ideas/             thirty-three open problems, each with the size of its gap derived
  software/          one hundred and eleven code maps, plus ecosystem crosswalks
  pitfalls/          eleven traps, each demonstrated by its own check
  negative_results/  a registry of nulls: what is ruled out, and what that does not imply
  GRAPH.md           the dependency graph across the trees, generated and checked
  REFERENCES.md      every source, and where it is used
FINDINGS.md          selected results, each linked to its file
run_checks.py        runs every check and verifies the generated graph
```

Everything an agent loads is under [`skills/`](skills).

## Knowledge

Skills are composed from an atomic, source-anchored knowledge base: one file, one result,
with its assumptions, validity range and failure modes attached.

| Layer | Source | Files | Checks |
|---|---|---|---|
| [`01_fundamentals`](skills/knowledge/01_fundamentals) | Flanagan & Hughes (2005), arXiv:gr-qc/0501041v3; Anderson et al., arXiv:gr-qc/0008066 | 23 | 100 |
| [`02_binary_dynamics`](skills/knowledge/02_binary_dynamics) | Blanchet, *Living Reviews*, arXiv:1310.1528; Bern et al., arXiv:1908.01493; Kosower et al., arXiv:1811.10950; Schäfer & Jaranowski, arXiv:1805.07240 | 27 | 125 |
| [`03_waveform_modelling`](skills/knowledge/03_waveform_modelling) | LISA Consortium Waveform WG, arXiv:2311.01300v3; Tiglio & Villanueva, arXiv:2101.11608; the modern EOB, Phenom, surrogate and BOB literatures (60 papers, see layer sources) | 36 | 149 |
| [`04_black_holes`](skills/knowledge/04_black_holes) | Berti, Cardoso & Starinets, arXiv:0905.2975; Cardoso, Biswas & Sarkar, arXiv:2511.14841; Ezquiaga & van de Meent (2026) | 19 | 102 |
| [`05_environmental_effects`](skills/knowledge/05_environmental_effects) | Cardoso, Biswas & Sarkar, arXiv:2511.14841 | 4 | 22 |
| [`06_propagation_and_cosmology`](skills/knowledge/06_propagation_and_cosmology) | Ezquiaga & van de Meent (2026) | 3 | 13 |
| [`07_detection_and_inference`](skills/knowledge/07_detection_and_inference) | Ezquiaga & van de Meent (2026); Veitch et al., arXiv:1409.7215; Roulet et al., arXiv:2207.03508; Sathyaprakash & Schutz, arXiv:0903.0338; IAS, GstLAL and AresGW pipelines; NANOGrav pulsar_timing_school; SKAO PTA; GWTC-4.0 methods and IAS O3a priors, arXiv:2508.18081, 2201.02252; eccentric reanalyses, arXiv:2504.15833, 2404.14286 | 17 | 92 |
| [`08_black_hole_astrophysics`](skills/knowledge/08_black_hole_astrophysics) | Celoria, Oliveri, Sesana & Mapelli, arXiv:1807.11489; Ezquiaga & van de Meent (2026); Mandel & Broekgaarden, arXiv:2107.14239 | 15 | 80 |
| [`09_tests_of_general_relativity`](skills/knowledge/09_tests_of_general_relativity) | Yunes, Siemens & Yagi, arXiv:2408.05240; Dhanpal et al., arXiv:1804.03297; Islam et al., arXiv:1910.14259; Freire & Wex, arXiv:2407.16540 | 4 | 19 |
| [`10_numerical_relativity`](skills/knowledge/10_numerical_relativity) | Sperhake, arXiv:1411.3997; Centrella et al., arXiv:1010.5260; Winicour, arXiv:0810.1903; Cook, arXiv:gr-qc/0007085; Lehner & Pretorius, arXiv:1405.4840; Baumgarte & Shapiro, arXiv:gr-qc/0211028; Cardoso et al., arXiv:1409.0014; SXS, RIT and MAYA catalogues; Foucart, arXiv:2209.02538 | 9 | 42 |
| [`11_multimessenger`](skills/knowledge/11_multimessenger) | Corsi et al., *Front. Astron. Space Sci.* **11**, 1386748; Nicholl & Andreoni, arXiv:2410.18274; Powell & Lasky, arXiv:2410.12105; Singhal et al., arXiv:2204.05648; Metzger, arXiv:1910.01617; Kyutoku et al., arXiv:2110.06218 | 10 | 58 |
| [`12_machine_learning`](skills/knowledge/12_machine_learning) | Cuoco, Cavaglia, Heng, Keitel & Messenger, arXiv:2412.15046; the DINGO lineage (10 papers, see layer sources) | 12 | 41 |
| [`13_detector_characterization`](skills/knowledge/13_detector_characterization) | Nguyen et al., arXiv:2101.09935; Buikema et al., arXiv:2008.01301; Virgo DetChar, arXiv:2210.15633 and arXiv:2210.15634; Danilishin & Khalili, arXiv:1203.1706; plus 7 more, see layer sources | 7 | 29 |
| [`14_scattering_amplitudes`](skills/knowledge/14_scattering_amplitudes) | Buonanno et al., arXiv:2204.05194; Dlapa, Kälin, Liu, Neef & Porto, arXiv:2210.05541; Porto, Riva & Yang, arXiv:2409.05860; Georgoudis, Heissenberg & Russo, arXiv:2312.07452 and arXiv:2402.06361; Bini, Damour & Geralico, arXiv:2309.14925; Sen, arXiv:2408.08851; plus 6 more, see layer sources | 9 | 57 |

Each layer is anchored on one open primary source and stops where that source stops.
Layer 02 derives its results from layer 01 and cross-checks them against Blanchet.

The knowledge layers carry 929 physics checks, run against LALSuite 7.26, PyCBC and SymPy.
With 154 checks in `ideas/`, 24 in `pitfalls/`, 9 on the skill graph, 8 on the
negative-result registry, 4 on the generated map and indexes, and 1009 structural checks on
the software maps and ecosystem crosswalks, there are 2137 in total, all passing:

```
python run_checks.py
```

## Ideas

[`skills/ideas/`](skills/ideas) holds thirty-three open research problems drawn from the
community white papers, one per file, in the same format as `knowledge/`.

| Domain | Source | Files | Checks |
|---|---|---|---|
| [`waveform_modelling`](skills/ideas/waveform_modelling) | LISA Consortium Waveform WG, arXiv:2311.01300 | 9 | 38 |
| [`astrophysics`](skills/ideas/astrophysics) | Amaro-Seoane et al., arXiv:2203.06016; Astro2020 decadal white papers | 7 | 36 |
| [`fundamental_physics`](skills/ideas/fundamental_physics) | Arun et al., arXiv:2205.01597 | 6 | 22 |
| [`data_analysis`](skills/ideas/data_analysis) | arXiv:2311.01300 Sec. 3; Cuoco et al., arXiv:2412.15046; Cornish et al., arXiv:1904.01438 | 6 | 32 |
| [`cosmology`](skills/ideas/cosmology) | Auclair et al., arXiv:2204.05434; Evans et al., arXiv:2306.13745 | 5 | 26 |

Every file derives the size of its own gap and checks it. The white paper establishes that
the community considers a problem open; the derived number states how far it is from
solved, so two research directions can be compared.

Every file carries a validated `statement_strength`, separating "the LISA Waveform Working
Group identifies X as an outstanding challenge" from "combining A and B might solve X".
Three of the thirty-three are `agent-generated-hypothesis` outright; nine carry at least
one claim labelled that way. One file has been corrected by a source since it was written,
and records the correction in its version line.

## Pitfalls

> A pitfall is a procedure, interpretation, assumption, convention or numerical choice
> that looks reasonable but can produce a scientifically wrong conclusion.

[`skills/pitfalls/`](skills/pitfalls) records mistakes, where `negative_results/` records
nulls. Every file carries a **`tempting_inference`**: the false step written as a
syllogism.

```
premise      the mismatch between these two waveforms is 6.7e-4
conclusion   therefore they are interchangeable
             ^ at what total mass, against which noise curve?
```

Every file's check constructs the case where the inference fails and measures how wrong it
gets. There are eleven pitfalls across four domains, with `24` checks. The validator
rejects a `tempting_inference` written as a warning rather than an inference, and a pitfall
with no demonstration. The knowledge tree carries a further 1304 `Failure modes` items.

## Negative results

[`skills/negative_results/`](skills/negative_results) is a registry rather than a fourth
tree. Of a field-guide taxonomy of thirty negative results, 24 were already written,
across eight knowledge layers and three idea domains, so the registry points to them
instead of restating them. Each entry adds two fields:

**`does_not_imply`**: what the null fails to rule out. The common misreading of a null
result is to treat a bounded absence as a proven absence, and the check rejects an entry
without this field.

**`strength`**: whether the null is a theorem or a bound. "The tidal Love numbers of a
black hole vanish" is a theorem under stated hypotheses; "no continuous-wave signal was
detected" is a bound under a search and an observing run. The check computes the
difference: an exact null is invariant under a change of observing time, and an upper limit
falls as `T^(-1/2)`.

The registry also lists gaps. It opened with seven entries having no home; the two it
flagged first, inverse-problem non-uniqueness and continuous waves, have since been written,
and five narrower gaps remain.

## Software

[`skills/software/`](skills/software) maps one hundred and eleven codes used in
gravitational-wave research, one directory each, so an agent can find the right entry
point without reading the repository first.

| Group | Maps |
|---|---|
| Waveform models | `lalsuite`, `pyseobnr`, `teobresums`, `gwsurrogate`, `BHPTNRSurrogate`, `gwModels`, `WaSABI`, `phenomxpy`, `WF4Py`, `jax-nrsur7dq4-nn` |
| Eccentricity and remnants | `gw_eccentricity`, `surfinBH`, `gw_remnant`, `BHPTNR_Remnant` |
| Waveform handling and analysis | `gwtools`, `gwModeller`, `BHPTutils`, `gwMiner`, `pycbc`, `cogwheel`, `gwpy` |
| Parameter estimation | `bilby`, `bilby_pipe`, `jim`, `dot-PE`, `RIFT`, `ringdown`, `jaxqualin` |
| Lensing | `gw_lensing`, `lensinggw`, `glworia`, `modwaveforms`, `lenstronomy` |
| Differentiable JAX stack | `ripple`, `JaxNRSur`, `flowMC`, `jaxNR` |
| Searches and detector characterisation | `gstlal`, `pycWB`, `bayeswave`, `pyomicron`, `iDQ`, `gwIAS-HM` |
| Forecasting and cosmology | `gwfast`, `GWFish`, `gwbench`, `CHIMERA`, `gwpopulation`, `gwpopulation_pipe`, `gravpop` |
| Numerical relativity data | `sxs`, `scri`, `mayawaves` |
| Remnants and ringdown | `gw_remnant`, `BHPTNR_Remnant`, `qnmfits`, `gwtails`, `ringdown` |
| Populations and dynamics | `gwGenealogy`, `Rapster`, `cBHBd`, `fastcluster_open`, `precession`, `COSMIC`, `COMPAS`, `CMC`, `McFACTS`, `pAGN` |
| LLMs and GW physics | `gwBenchmarks`, `gwAgent` |
| Symbolic regression | `pysr`, `gplearn` |

The table lists a selection; the full list is in [`skills/software/README.md`](skills/software/README.md).
Each map is a `SKILL.md` (what the package is for, links, entry points, and its
conventions) beside a `CODEMAP.md` (structure and module guide). Every `SKILL.md` also
carries a `domain:` list from a fixed vocabulary of twenty-one tags in six families, so an
agent can load the waveform maps, or the detection maps, without the rest; the vocabulary
is in [`skills/software/README.md`](skills/software/README.md#domain-tags). Three rules hold
across the tree, each enforced by a check:

**Paths.** Every path is relative to the package, never to a machine: no home directory,
environment name or `sys.path` entry.

**Location.** Every map gives a forge URL (GitHub, GitLab, Bitbucket, LIGO GitLab) and
states whether the package is on PyPI, either with the project URL or the words
*not on PyPI*.

**Version.** Each skill declares the version and date it was `mapped_against`, and ends
with the commands for checking the installed code against the map. The shared protocol is
[`skills/software/EXPLORATION.md`](skills/software/EXPLORATION.md). "Not in the code map"
does not mean the package cannot do it.

## What a skill contains

A skill holds procedural knowledge: conventions, sign choices, units, validity ranges, and
the specific ways a correct-looking calculation goes wrong. It is neither an API reference
nor a compressed textbook.

A skill answers "what do I need loaded before I compute a mismatch"; a knowledge file
answers "what is the quadrupole formula and where does it fail". Every knowledge file
carries the same eight sections, including `Failure modes` and `Boundary of this source`,
which names what its source does not settle and points to the layer that does, so an agent
does not extrapolate past a paper's validity range.

Every factual claim cites a specific numbered equation or is reproduced by a check that
runs. Claims about how software behaves were established by running the software. Two
results were found this way and are not stated in any of the source texts: the `ln(4v)`
absorption at 3PN in `pn-inspiral-phasing` section 5, and the discrete time-grid floor in
`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md` section 3.

## Findings

Selected results, each linked to the file that derives and checks it, are collected in
[FINDINGS.md](FINDINGS.md).

## Using them

Skills are authored as `SKILL.md` with YAML frontmatter, the Anthropic Agent Skills
format. Each directory is self-contained:

```
knowledge/<NN>_<topic>/
├── README.md                the layer index
├── <result>.md              one file per physical result
├── scripts/check_*.py       executable validation
└── references/sources.md    full citations, and what the source does not settle

ideas/<domain>/
├── README.md                the domain index, and the gap in one number each
├── <problem>.md             one file per research problem, schema in ideas/SCHEMA.md
└── scripts/check_*.py       derives the size of the gap, and fails if it is misstated

software/<package>/
├── SKILL.md                 what it is for, links, entry points, traps
└── CODEMAP.md               structure and module guide, repository-relative
```

The content is prose and equations, readable directly and exportable to other agent
frameworks or to plain retrieval context.

## Maturity tags

Knowledge, pitfall and software files carry one of:

- **validated**: every claim cited or verified, checks pass
- **provisional**: claims sourced, some not yet verified against software
- **contributed-unreviewed**: submitted, not yet reviewed

Idea files use a separate vocabulary for the state of the problem
(`established-open-problem`, `active-research`, `emerging`), defined in
[`skills/ideas/SCHEMA.md`](skills/ideas/SCHEMA.md).

## Reproducibility

An agent's skill set belongs in the methods section. Pin the skill versions your agent
had, so a paper can state what it knew; versions are semantic and per skill. The
experiments in arXiv:2612.10543 used commit `17a6843` of this repository.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: original prose only, a citation with an
equation number for every factual claim, a runnable check for every behavioural claim, and
nothing that teaches a gwBenchmarks task.

## Sources

Knowledge layers are built from open sources only, each layer anchored on one primary
reference and stopping where that reference stops. `ideas/` is anchored on community white
papers only: a working group stating that a problem is open is evidence about the field's
position, and an ordinary paper arguing for its own subject is not. Layer 01 is Flanagan &
Hughes (2005). Later layers are anchored on Blanchet's *Living Reviews*, Peters & Mathews,
Anderson, Brady, Creighton & Flanagan (2001), and Teukolsky; the full map is in each
layer's README.

Commercial textbooks are used only as private cross-checks, to confirm that a result is
standard, and never as the source from which content is constructed. No source text is
redistributed here: everything is original prose with precise citations, in the manner of
a review article.

## Citing

If you use gwSkills, please cite:

```bibtex
@article{Islam:2026gwskills,
  author        = {Islam, Tousif and Zhou, Zihan and Wadekar, Digvijay},
  title         = {{gwSkills: Curated skills and low-cost Jev routing close the weak-to-frontier agent gap in gravitational-wave research}},
  year          = {2026},
  eprint        = {2612.10543},
  archivePrefix = {arXiv},
  primaryClass  = {gr-qc}
}

@inproceedings{Islam:2026recoil,
  author        = {Islam, Tousif and Wadekar, Digvijay},
  title         = {{Validating Autonomous Scientific Modeling: Agent Skills and Black-Hole Recoil Prediction}},
  booktitle     = {Proc. 2026 IEEE International Conference on Big Data (IEEE BigData), 1st Workshop on AI for Autonomous Experimental Science},
  year          = {2026},
  eprint        = {2612.10544},
  archivePrefix = {arXiv},
  primaryClass  = {gr-qc}
}
```

## License

Code (`run_checks.py` and every `.py` check script and generator) is released under the
MIT License; all other content is released under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [LICENSE](LICENSE) and
[LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0).
