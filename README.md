# gwSkills

Machine-readable gravitational-wave domain knowledge, for agents and for people.

The field's tacit knowledge has never been written down in one place. Which
eccentricity definition a paper means (there are three, and none is gauge
invariant), why your mismatch disagrees with someone else's by a factor of 23, which
of a model's quoted accuracies you can actually reproduce. It transmits through group
meetings and advisors. This is an attempt to encode it, with citations and with
executable checks.

Companion to [gwBenchmarks](https://github.com/tousifislam/gwBenchmarks)
(arXiv:2605.11269), which measures whether an LLM can do GW physics, and gwAgent
(arXiv:2605.11280), which shows an agentic workflow doing it.

## Layout

```
skills/
  knowledge/     fourteen layers of source-anchored physics
  ideas/         thirty-three open problems, each with the size of its gap derived
  software/      one hundred and eleven code maps, plus ecosystem crosswalks
  pitfalls/      eleven traps, each sprung by its own check rather than described
  scientific_practice/  how to think about science, anchored in this repository's own record
  negative_results/  a registry of nulls: what is ruled out, and what that does not imply
  GRAPH.md       the graph the three trees form, generated and checked
  REFERENCES.md  every source, and where it landed
run_checks.py    validates all three trees, and regenerates the graph
```

Everything a user loads is under [`skills/`](skills). Everything else at the top level is
about the repository rather than in it.

## Knowledge

Skills are composed from an atomic, source-anchored knowledge base. One file, one
result, with its assumptions, validity range and failure modes attached.

| Layer | Source | Files | Checks |
|---|---|---|---|
| [`01_fundamentals`](skills/knowledge/01_fundamentals) | Flanagan & Hughes (2005), arXiv:gr-qc/0501041v3; Anderson et al., arXiv:gr-qc/0008066 | 23 | 100 |
| [`02_binary_dynamics`](skills/knowledge/02_binary_dynamics) | Blanchet, *Living Reviews*, arXiv:1310.1528; Bern et al., arXiv:1908.01493; Kosower et al., arXiv:1811.10950; Schäfer & Jaranowski, arXiv:1805.07240 | 27 | 125 |
| [`03_waveform_modelling`](skills/knowledge/03_waveform_modelling) | LISA Consortium Waveform WG, arXiv:2311.01300v3; Tiglio & Villanueva, arXiv:2101.11608; the modern EOB, Phenom, surrogate and BOB literatures (60 papers, see layer sources) | 31 | 114 |
| [`04_black_holes`](skills/knowledge/04_black_holes) | Berti, Cardoso & Starinets, arXiv:0905.2975; Cardoso, Biswas & Sarkar, arXiv:2511.14841; Ezquiaga & van de Meent (2026) | 19 | 102 |
| [`05_environmental_effects`](skills/knowledge/05_environmental_effects) | Cardoso, Biswas & Sarkar, arXiv:2511.14841 | 4 | 22 |
| [`06_propagation_and_cosmology`](skills/knowledge/06_propagation_and_cosmology) | Ezquiaga & van de Meent (2026) | 3 | 13 |
| [`07_detection_and_inference`](skills/knowledge/07_detection_and_inference) | Ezquiaga & van de Meent (2026); Veitch et al., arXiv:1409.7215; Roulet et al., arXiv:2207.03508; Sathyaprakash & Schutz, arXiv:0903.0338; IAS, GstLAL and AresGW pipelines; NANOGrav pulsar_timing_school; SKAO PTA; GWTC-4.0 methods and IAS O3a priors, arXiv:2508.18081, 2201.02252; eccentric reanalyses, arXiv:2504.15833, 2404.14286 | 17 | 92 |
| [`08_black_hole_astrophysics`](skills/knowledge/08_black_hole_astrophysics) | Celoria, Oliveri, Sesana & Mapelli, arXiv:1807.11489; Ezquiaga & van de Meent (2026); Mandel & Broekgaarden, arXiv:2107.14239 | 15 | 80 |
| [`09_tests_of_general_relativity`](skills/knowledge/09_tests_of_general_relativity) | Yunes, Siemens & Yagi, arXiv:2408.05240; Dhanpal et al., arXiv:1804.03297; Islam et al., arXiv:1910.14259; Freire & Wex, arXiv:2407.16540 | 4 | 19 |
| [`10_numerical_relativity`](skills/knowledge/10_numerical_relativity) | Sperhake, arXiv:1411.3997; Centrella et al., arXiv:1010.5260; Winicour, arXiv:0810.1903; Cook, arXiv:gr-qc/0007085; Lehner & Pretorius, arXiv:1405.4840; Baumgarte & Shapiro, arXiv:gr-qc/0211028; Cardoso et al., arXiv:1409.0014; SXS, RIT and MAYA catalogues; Foucart, arXiv:2209.02538 | 9 | 42 |
| [`11_multimessenger`](skills/knowledge/11_multimessenger) | Corsi et al., *Front. Astron. Space Sci.* **11**, 1386748; Nicholl & Andreoni, arXiv:2410.18274; Powell & Lasky, arXiv:2410.12105; Singhal et al., arXiv:2204.05648; Metzger, arXiv:1910.01617; Kyutoku et al., arXiv:2110.06218 | 9 | 50 |
| [`12_machine_learning`](skills/knowledge/12_machine_learning) | Cuoco, Cavaglia, Heng, Keitel & Messenger, arXiv:2412.15046; the DINGO lineage (10 papers, see layer sources) | 12 | 41 |
| [`13_detector_characterization`](skills/knowledge/13_detector_characterization) | Nguyen et al., arXiv:2101.09935; Buikema et al., arXiv:2008.01301; Virgo DetChar, arXiv:2210.15633 and arXiv:2210.15634; Danilishin & Khalili, arXiv:1203.1706; plus 7 more, see layer sources | 7 | 29 |
| [`14_scattering_amplitudes`](skills/knowledge/14_scattering_amplitudes) | Buonanno et al., arXiv:2204.05194; Dlapa, Kälin, Liu, Neef & Porto, arXiv:2210.05541; Porto, Riva & Yang, arXiv:2409.05860; Georgoudis, Heissenberg & Russo, arXiv:2312.07452 and arXiv:2402.06361; Bini, Damour & Geralico, arXiv:2309.14925; Sen, arXiv:2408.08851; plus 6 more, see layer sources | 9 | 57 |

**The layer numbers began as reserved slots rather than a sequence**, so that a gap
would read as "not written yet" and never as "missing by accident". **They are now
contiguous and there are no gaps**: every slot in the original plan is written, and a
thirteenth reserved for scientific workflows was retired rather than filled, because
procedural knowledge about running an analysis belongs in `skills/software/` and has no open
primary source to anchor on.

| Slot | Topic | Status |
|---|---|---|
| 01 | fundamentals | written |
| 02 | binary dynamics | written |
| 03 | waveform modelling | written |
| 04 | black holes and ringdown | written |
| 05 | environmental effects | written |
| 06 | propagation, lensing and cosmology | written |
| 07 | detection, inference and populations | written |
| 08 | black hole astrophysics | written |
| 09 | tests of general relativity | written |
| 10 | numerical relativity | written |
| 11 | multimessenger and counterparts | written |
| 12 | machine learning and data-driven methods | written |

Each layer is anchored on **one open primary source** and stops where that source
stops. Layer 02 derives its results from layer 01 and cross-checks them against
Blanchet, so no equation in either layer is transcribed.

**910 physics checks, all passing** against LALSuite 7.26, PyCBC and SymPy, plus 154 in
`ideas/`, 24 in `pitfalls/`, 9 on the skill graph, 9 on scientific practice, 8 on the
negative-result registry, and 991 structural checks on the software maps and ecosystem crosswalks below.
**2105 in total.**

```
python run_checks.py
```

## Ideas

`knowledge/` records what is settled. [`skills/ideas/`](skills/ideas) records what is not:
thirty-three research problems drawn from the community white papers, one per file, in the
same format and with the same discipline applied to a different object.

| Domain | Source | Files | Checks |
|---|---|---|---|
| [`waveform_modelling`](skills/ideas/waveform_modelling) | LISA Consortium Waveform WG, arXiv:2311.01300 | 9 | 38 |
| [`astrophysics`](skills/ideas/astrophysics) | Amaro-Seoane et al., arXiv:2203.06016; Astro2020 decadal white papers | 7 | 36 |
| [`fundamental_physics`](skills/ideas/fundamental_physics) | Arun et al., arXiv:2205.01597 | 6 | 22 |
| [`data_analysis`](skills/ideas/data_analysis) | arXiv:2311.01300 Sec. 3; Cuoco et al., arXiv:2412.15046; Cornish et al., arXiv:1904.01438 | 6 | 32 |
| [`cosmology`](skills/ideas/cosmology) | Auclair et al., arXiv:2204.05434; Evans et al., arXiv:2306.13745 | 5 | 26 |

**These are not white-paper summaries.** The rule that governs `knowledge/`, derive rather
than transcribe, applies here to the stake: **an open problem without a number attached is
a topic, not a problem**, so every file derives the size of its own gap and checks it. The
white paper establishes *that* the community considers something open; the number saying
*how far* is built here. That is what lets two research directions be compared instead of
merely both admired.

Every file carries a validated `statement_strength`, because "the LISA Waveform Working
Group identifies X as an outstanding challenge" and "combining A and B might solve X" are
different kinds of sentence and only one can be cited. Three of the thirty-three are
`agent-generated-hypothesis` outright; nine carry at least one claim labelled that way.
**One file has been corrected by a source since it was written**, and says so at the top.

## Scientific practice

[`skills/scientific_practice/`](skills/scientific_practice) holds source-grounded views on
**how science should be done**, from twelve thinkers, ten of them scientists writing about their own practice:
Feynman on avoiding self-deception, Poincaré on telling a convention from a fact, Einstein
on where physical concepts come from, Platt on designing the experiment that excludes,
Medawar on whether a write-up shows its reasoning, Wigner on why borrowed mathematics fits,
Anderson on what cannot be derived from the level below, Dirac on whether beauty should
decide, Chandrasekhar on whether simplicity tracks truth, Pólya on what a passing check
is actually worth, and, labelled as philosophers rather than practitioners, Popper on what
would refute a claim and Kuhn on why asking when something was discovered usually has no
answer.

**They disagree, and the tree keeps the disagreement.** Dirac's strong form discounts
experimental disagreement as an artefact to be resolved; Einstein's makes experience the
sole arbiter. Both entries say so and name each other.

**It is deliberately not `personas/`.** A historical scientist cannot consent to an AI
persona, so nothing here impersonates: every file cites a **work**, records its author as a
`source_author` rather than as a voice, and is written in this repository's own prose. A
`personas/` tree, if it is ever built, is for living scientists who approved their own
profile, and merging the two would launder the absence of consent. The check refuses any
entry that declares a persona.

Philosophy cannot carry a derived number, so the tree has a rule that keeps it honest:

> **Every entry must name a place in this repository where the practice was followed or
> violated, and that place must exist.**

`observed_in` is validated, and at least two of the cited places must lie outside this
tree. An entry that cannot point at a concrete episode is a book note, and the check
rejects it. **The copyright rule is enforced too**: `source_status: commercial-excluded` fails the
build. Chandrasekhar's *Truth and Beauty* and Pólya's *How to Solve It* are commercial
books, and so are Popper's and Kuhn's canonical works. **All four were re-anchored on
journal-published primary sources by the same authors**, verified before writing, and in
every case the narrower source proved the better fit.

## Pitfalls

> A pitfall is a procedure, interpretation, assumption, convention or numerical choice
> that looks reasonable but can produce a scientifically wrong conclusion.

[`skills/pitfalls/`](skills/pitfalls) is separated from `negative_results/` by what it
claims. That tree says *X has been shown not to occur*; this one says
**if you do X this way, you can fool yourself.**

Every file carries a **`tempting_inference`**: the false step written as a syllogism, so
the break is visible rather than described.

```
premise      the mismatch between these two waveforms is 6.7e-4
conclusion   therefore they are interchangeable
             ^ at what total mass, against which noise curve?
```

And every file's check **springs the trap** instead of asserting it, constructing the case
where the inference fails and measuring how wrong it gets. Eleven pitfalls across four
domains, `24` checks. The validator refuses a `tempting_inference` that reads as a warning
rather than an inference, and refuses a pitfall with no demonstration.

**This is a first increment.** Eight further domains are named in the tree as deliberately
absent. The target is not a large number of warnings: the knowledge tree already carries
**1138 `Failure modes` bullets**, and a pitfall that only restates one has not earned its
file.

## Negative results

[`skills/negative_results/`](skills/negative_results) is a **registry, not a fourth tree**.
Checking a field-guide taxonomy of thirty negative results against the repository found
**24 of them already written**, scattered across eight knowledge layers and three idea
domains, so a directory restating them would create a second place for each to be wrong.

What the registry adds is what none of those files carried:

**`does_not_imply`**, for every entry. The failure mode of a null result is always the
same move, reading a bounded absence as a proven absence, and an entry that does not say
what it fails to rule out is refused by the check.

**`strength`**, separating two things that look alike. "The tidal Love numbers of a black
hole vanish" is a theorem under stated hypotheses; "no continuous-wave signal was
detected" is a bound under a search and an observing run. **The distinction is asserted
numerically**: an exact null is invariant under a change of observing time, an upper limit
falls as `T^(-1/2)`, and the check computes both rather than describing them.

It also records what is **absent**, and that has already paid twice. The registry opened
with seven entries having no home. The one it flagged as most consequential,
inverse-problem non-uniqueness, and the one it flagged as largest, continuous waves, were
both written immediately and are below. **The second added a source class the repository
did not have at all.** Five narrower gaps remain.

## Software

Physics tells you what a number means. It does not tell you which function returns it.
[`skills/software/`](skills/software) maps one hundred and eleven codes used in gravitational wave research, one directory each, so an
agent can reach for the right entry point without reading the repository first.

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

Each map is a `SKILL.md` (what the package is for, links, entry points, and the
conventions that bite) beside a `CODEMAP.md` (structure and module guide). Every
`SKILL.md` also carries a `domain:` list from a fixed vocabulary of twenty-one tags in six
families, so an agent can load the waveform maps, or the detection maps, without the
rest; the vocabulary is in [`skills/software/README.md`](skills/software/README.md#domain-tags).
Three rules hold across the tree, each enforced by a check:

**Every path is relative to the software, never to a machine.** No home directory, no
environment name, no `sys.path` from anyone's laptop.

**Every map names where the code lives.** A forge URL (GitHub, GitLab, Bitbucket, LIGO
GitLab) and an explicit answer to whether the package is on PyPI, either the project URL
or the words *not on PyPI*. A reader who cannot find the source cannot check the map.

**Every map is a snapshot, and the code is the authority.** Each skill declares the
version and date it was `mapped_against`, and ends by telling the reader to stop trusting
the map and go look, with the commands for doing so. The shared protocol is
[`skills/software/EXPLORATION.md`](skills/software/EXPLORATION.md). A map lists what was found; it
never proves what is absent, and "not in the code map" is not "the package cannot do it".

## What a skill is, and is not

A skill is **procedural knowledge and gotchas**: conventions, sign choices, units,
validity ranges, and the specific ways a correct-looking calculation goes wrong. It
is not an API reference, and it is not a compressed textbook. An agent already has
fuzzy textbook knowledge; what it lacks is precision.

The two layers differ in granularity, not in kind. A **skill** answers "what do I
need loaded before I compute a mismatch". A **knowledge file** answers "what
exactly is the quadrupole formula and when does it lie". Every knowledge file
carries the same eight sections, and two of them do the work: `Failure modes`, and
`Boundary of this source`, which names what its source does not settle and points
at the layer that does. That second section is what stops an agent extrapolating
past a paper's validity range on that paper's authority.

Every factual claim carries a citation to a specific numbered equation, or is
marked **[verified]** and reproduced by a check that runs. Claims about how software
behaves were established by running the software, not by reading its documentation.
That discipline has already paid: the `ln(4v)` absorption at 3PN in
`pn-inspiral-phasing` section 5, and the discrete time-grid floor in
`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md` section 3, were both found by experiment and are
not stated in any of the source texts.

## Findings worth the click

**This repository is its own evidence for Feynman's rule, and the record is not
flattering.** *Cargo Cult Science* asks for more than honesty: the obligation is to supply
what would let a reader conclude you are wrong. Four episodes here are recorded that way
rather than quietly edited. A file concluded that a non-spinning black hole can **never**
tidally disrupt a neutron star, from setting a coefficient to `1`, and asserted in its own
Assumptions section that a calibrated value would not change the sign; both halves were
false, the real threshold is `3.58` rather than `0.95`, and the file now opens with the
correction at v0.2.0. Another asserted a search formalism was "not established" when it had
been, and quantified at `4` to `7`. A third claimed a pulsar three times faster beats one
ten times closer, which is `9` against `10`; the check caught it and **the prose was
corrected rather than the assertion loosened**. A fourth was drafted at `30` and committed
at `18.6` because the committed check disagreed with a scratch run. And `REFERENCES.md`
records **twelve discrepancies found in published text**, which is the same obligation
pointed outward.
[`skills/scientific_practice/feynman/report_evidence_against_your_own_hypothesis.md`]

**A mismatch is not a property of a waveform pair.** Take one physical error, `0.5`
radians tapered over the last two gravitational-wave cycles before peak, hold it fixed,
and measure the mismatch of `IMRPhenomD` against itself with an aLIGO noise curve. It
gives `6.7e-4` at `10` solar masses and `1.25e-2` at `160`: **a factor of `18.6` from a
factor of one in the error.** And the direction is the reverse of the folklore that merger
errors hide inside an integrated overlap. They hide at **low** mass, where the
signal-to-noise ratio lives in the long inspiral, and are exposed at high mass where the
merger is the whole signal. The lightest row also sits below the `1.7e-3` discrete-grid
floor of a default `match` call, so the case where the error is best hidden is the case
the standard tool cannot resolve. A model validated at one total mass is not validated at
another.
[`skills/pitfalls/waveform_modeling/mismatch_depends_on_mass_and_psd.md`]

**A continuous-wave upper limit means nothing until it beats the spindown limit, and the
limit is easiest to beat where it is least interesting.** Assume counterfactually that
*all* of a pulsar's observed slowdown goes into gravitational waves; that bounds the strain
from timing alone, with no gravitational-wave data. Computing it from catalogue parameters
reproduces the published figures, `1.42e-24` for the Crab and `3.28e-24` for Vela. A search
whose limit sits **above** that has learned nothing. One that falls below it proves
`E_gw/E_rot < (h_UL/h_sd)^2`, so beating it by a factor of two establishes that **less than
`25 %`** of the slowdown is gravitational and the rest is magnetic dipole or wind. But the
spindown limit for the millisecond pulsar J0437-4715 corresponds to an ellipticity of
`6.3e-9`, **five orders of magnitude below what a crust could sustain**, because
`h_sd` falls with the spindown rate and recycled pulsars are the steadiest rotators known.
[`skills/knowledge/07_detection_and_inference/continuous_waves_and_the_spindown_limit.md`]

**No all-sky continuous-wave search is coherent, and the exponents say why.** Coherent
integration gains as `T^(1/2)` and incoherent power summing as `T^(1/4)`, so matching a
coherent search needs the **square** of the observing time: coherent four years equals
semi-coherent sixteen. But a coherent search must resolve frequency (`~T` templates),
spindown (`~T^2`) and sky position through Doppler modulation (`~T^2`), giving
`N ~ T^5`. **Doubling the observation multiplies the cost by `32` and the sensitivity by
`1.41`**, and one day to one year is a factor of `6.5e12` in templates. So at fixed
computing budget the achievable sensitivity **falls** as `T^(-19/4)`: a longer observation
can be worse. And the `T^(1/4)` is not a continuous-wave quirk, it is the exponent of
incoherent power summing, shared exactly with stochastic-background searches.
[`skills/knowledge/07_detection_and_inference/coherent_and_semicoherent_searches.md`]

**A fit that gets the frequency right to `0.08 %` gets the damping wrong by `34 %`, and
the residual gives no hint.** Fit a genuine two-mode ringdown, the fundamental plus `0.7`
of the first overtone, with a **single** damped sinusoid. The best such fit has a residual
of `5.8e-2`, which is unremarkable at signal-to-noise ratio `17`, so nothing about the fit
quality excludes it. The recovered frequency is within a part in a thousand of the true
fundamental and **the recovered damping rate is wrong by a third**, which means a remnant
mass read off that fit would be right and a remnant spin read off it would be badly wrong.
The mechanism is conditioning: the overtone damps in `4.07 M` against the fundamental's
`12.32 M`, so a two-mode fit starting at `t_0 = 20 M` is conditioned `21` times worse than
one starting at the peak, **while a fit using the well-separated `(3,3,0)` harmonic instead
does not degrade at all**, changing by `1.00` over the same range. And a two-mode fit to
data containing **no** overtone returns an overtone amplitude of `0.3` times the noise, at
every noise level, so an amplitude below that threshold is a fitting artefact quoted as a
measurement. Adding a mode can never worsen a nested fit, so the improvement is guaranteed
and carries no information.
[`skills/knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md`]

**The LISA waveform accuracy gap contains no physics.** The requirement is
`1 - M < 1/(N_s rho^2)`, giving `1.6e-3` for a loud event today and `1e-7` for ten stacked
massive black hole binaries. Numerical relativity delivers `1e-4`, which is **`16` times
better than needed today and `1000` times worse than needed then**, without having
changed. And the ratio of the two requirements factorises *exactly*, to machine precision:

```
1.6e-3 / 1.0e-7  =  (1000/25)^2  x  10  =  16000
```

**Signal-to-noise ratio squared, times the number of sources you stack. Neither factor is
a statement about gravity.** The models are not deficient in any way a waveform modeller
could have noticed by studying waveforms; the detector got louder and the criterion goes
as `rho^-2`. In phase the gap is `31.6`, the square root of `1000`, which is the number to
quote to anyone who has to close it. **A route that attacks `rho` rather than the models,
such as marginalising over model error, therefore addresses several problems at once**, and
that reweights the field's allocation of effort.
[`skills/ideas/waveform_modelling/lisa_waveform_accuracy_gap.md`]

**Transient resonances are three hundred times larger than the term the self-force
programme exists to compute.** The EMRI phase is `eps^-1 [Phi_0 + eps Phi_1 + ...]`, so
adiabatic order goes as `eps^-1`, resonance crossings as `eps^-1/2`, and post-adiabatic
order as `eps^0`. At `eps = 1e-5` that is `1e5` radians, `316` radians and `1` radian.
**Second-order self-force is the hard, expensive, well-organised programme to compute the
`1` radian term, while the `316` radian term is handled by an approximation nobody would
accept for the smaller one.** The ordering is not in dispute; the comparison is not usually
drawn. And post-adiabatic order clears the accuracy requirement by `141`, so **third order
is unnecessary by two orders of magnitude**: the theory has a floor and a ceiling one order
apart, which almost nothing else in waveform modelling does.
[`skills/ideas/waveform_modelling/beyond_adiabatic_emri_dynamics.md`]

**A hundred solar mass seed reaching a billion by redshift seven needs a ninety-five
percent duty cycle since the Big Bang.** Eddington growth e-folds in `45` Myr, so `16.1`
e-foldings take `725` Myr, and the universe is `761` Myr old at `z = 7` for Planck
parameters. **The margin is `36` Myr.** And the requirement is logarithmic in the seed mass,
so lowering the seed by a factor of `10` costs only `2.3` more e-foldings, `104` Myr, which
is a seventh of all the time there is. **The tension is severe and shallow at once**: it
cannot be fixed by adjusting the seed, and it can be fixed by any modest super-Eddington
episode.
[`skills/ideas/astrophysics/massive_black_hole_seeds.md`]

**Marginalising over waveform error costs exactly the signal-to-noise ratio that made the
source worth analysing.** Adding a model discrepancy in quadrature gives
`sigma_eff = sqrt(sigma^2 + b^2)`, which tends to `b` in the loud limit. So a LISA source
at `rho = 1000`, marginalised over an error that was `1 sigma` at `rho = 25`, measures
parameters **as well as a source at `rho = 25`, and stops improving with loudness
entirely.** That sounds like an argument against marginalising and is the opposite:
`sigma_eff -> b` means every factor of improvement in the model buys a factor on the error
bar, one for one, which is **not** true unmarginalised, where a better model merely shrinks
a bias nobody can see. **Marginalisation is not an alternative to accurate waveforms. It is
what makes improving them worth anything.**
[`skills/ideas/data_analysis/waveform_error_marginalization.md`]

**Every horizon test depends on the logarithm of where the surface is, so thirty orders of
magnitude buy a factor of four.** The echo delay goes as `4M |ln epsilon|` and the tidal
Love number as `1/|ln epsilon|`. Going from `epsilon = 1e-10` to `1e-40` changes either
observable by `|ln 1e-40|/|ln 1e-10| = 4.00` exactly. **And it is the same factor in both,
because it is the same logarithm, so the two channels are not independent probes.** A bound
of `epsilon < 1e-20` sounds overwhelming and is a statement that an `O(1)` quantity was
measured to tens of percent: **the exponent is an artefact of the parameterisation.** The
research problem is to find an observable that depends on `epsilon` as a power, and tidal
heating, where a horizon absorbs and a surface reflects, is the untaken candidate.
[`skills/ideas/fundamental_physics/horizon_tests.md`]

**The galactic confusion foreground ends where sources per frequency bin fall below one,
and that is a property of the population, not the detector.** A four-year mission resolves
`7.9` nHz; a gravitational-radiation-driven population thins as `f^(-8/3)`, so sources per
bin go as `f^(-11/3)`. Crossing one source per bin gives **`1.09` mHz**, produced from a
bandwidth and a power law with no noise curve involved. **A quieter instrument does not
move it.** A longer mission does, as `T^(-3/11)`, which is `1.21` for a doubling, and a
factor of `10` in the population's normalisation moves it by only `1.87`, so the answer is
robust to the thing that is least well known.
[`skills/ideas/data_analysis/overlapping_lisa_sources.md`]

**The decihertz gap is three independent science cases, and no white paper makes the
argument because each is written for one mission.** Superradiance probes boson masses
`mu ~ 1/M`, so the unreached range `1.3e-15` to `1.3e-12` eV is exactly the `1e2` to `1e5`
solar mass black holes nothing detects: **the boson mass gap and the black hole mass gap
are the same gap.** A primordial `30 + 30` merger at `z = 30`, which would be decisive
because it precedes star formation, is redshifted to `3.2` Hz, below the ground-based band.
And formation-channel eccentricity, `0.60` at `10` mHz, has decayed to `9e-4` by `10` Hz:
**the cleanest signature is `675` times larger in the band where there is no detector.**
[`skills/ideas/fundamental_physics/ultralight_fields.md`,
`skills/ideas/cosmology/primordial_black_holes.md`,
`skills/ideas/astrophysics/dense_cluster_dynamics.md`]

**A model that is unbiased today is biased at forty sigma at LISA loudness, having not
changed.** Systematic bias is a property of the model and does not shrink with the
signal-to-noise ratio; the statistical width goes as `1/rho`. So bias measured in standard
deviations grows **linearly** with `rho`: `1 sigma` at `25` is `40 sigma` at `1000`.
Stacking makes it worse, not better, because the noise averages down as `1/sqrt(N)` and a
shared waveform error does not average at all, giving `126 sigma` for ten sources. The
crossover is `rho ~ (1 - M)^(-1/2)`, which is **`100`** for the numerical-relativity floor:
above today's detections, an order of magnitude below LISA's.
[`skills/ideas/waveform_modelling/waveform_systematics_at_high_snr.md`]

**A globular cluster retains a merger remnant only if the two black holes were within
sixteen percent in mass, with no spin at all.** Maximising the non-spinning recoil fit gives
`175` km/s at mass ratio `0.36`, which **escapes a globular cluster by `3.5`**. Solving
`v(eta) = 50` km/s gives a retention threshold at mass ratio `0.84`. Adding spin only makes
it worse, and the superkick exceeds every environment in the table including a massive
galaxy. **So hierarchical growth needs a deeper potential, aligned spins, or near-equal
masses**, and the middle option is in tension with itself: the dynamical channel that
supplies repeated mergers is the one that randomises spins.
[`skills/ideas/astrophysics/hierarchical_black_hole_growth.md`]

**At mass ratio one hundred, neither method works.** Numerical relativity cost scales as
`(1+q)^3/q`, from the orbit count going as `1/eta` and the Courant time step as `1/(1+q)`:
`q = 100` is **`1288` times equal mass**, and `q = 10` to `q = 100` alone is `77`. The
post-adiabatic self-force expansion neglects `O(eps)` radians, which at `q = 100` is
`1e-2` against a requirement of `1.4e-3`: **short by `7.1`.** The domains do not overlap.
**And the gap is opened by the accuracy demand, not by the mass ratio**: at the
ground-based requirement the self-force wall moves from `q ~ 707` down to `q ~ 18` and the
gap closes, the wall having moved by exactly the ratio of the two signal-to-noise ratios.
[`skills/ideas/waveform_modelling/intermediate_mass_ratio_gap.md`]

**The millihertz band is an electroweak-scale collider, and the mapping involves no
astrophysics.** A first-order transition at `T_*` produces
`f_0 = 1.65e-5 Hz x (f_*/H_*) x (T_*/100 GeV) x (g_*/100)^(1/6)`. Inverting, **LISA's
`1e-4` to `1e-1` Hz is `60` GeV to `6e4` GeV**, three decades centred just above the
electroweak scale, while the QCD scale lands in the pulsar timing band. The degree-of-freedom
count enters as `g_*^(1/6)`, so a factor of `10` in it moves the frequency by `1.47`, less
than a bin. **But the electroweak prediction at `1.65e-4` Hz sits `6.6` times inside the
galactic confusion boundary derived above**, so the most important cosmological target in
the band is a foreground-separation problem rather than a sensitivity problem.
[`skills/ideas/cosmology/phase_transitions.md`]

**The first overtone is twenty-six times harder to resolve than the first higher harmonic,
and the harmonic is not there.** Running `qnm` at a remnant spin of `0.69`, the `(2,2,1)`
overtone sits `2.2 %` from the fundamental in frequency and the `(3,3,0)` harmonic sits
`58.5 %` away, so the required signal-to-noise ratio differs by `26`. **But the `(3,3)`
amplitude scales with the mass asymmetry and vanishes identically at equal mass.** The
well-separated mode is unexcited and the strongly excited mode is barely separated, and
which failure you get is set by the source's mass ratio rather than by anything the analyst
controls. The overtone is also the mode whose predicted frequency is least robust, since
the Kerr spectrum is unstable in exactly the overtones: **three problems for that route and
one for the other.**
[`skills/ideas/fundamental_physics/black_hole_spectroscopy_programme.md`]

**The choice of neutrino transport scheme decides whether a kilonova is predicted red or
blue.** The ejecta electron fraction sets the opacity, and the lanthanide threshold sits
at `Y_e ~ 0.25` with the blue/purple band spanning `0.25` to `0.35`, a width of `0.10`.
Foucart reports that leakage and two-moment schemes disagree by exactly that: `Delta Y_e
~ 0.1`. Propagating through layer 11's ladder, `Y_e = 0.20` gives `kappa = 30` and red,
`Y_e = 0.30` gives `kappa = 3` and blue, **a factor of ten in opacity and `2.59` in colour
temperature, from a numerical method.** The closure choice, which looks like the arbitrary
ingredient, is a few percent and crosses nothing; **omitting absorption is what bites.**
And the spread is a lower bound, since oscillations are outside the equations being
compared.
[`skills/knowledge/10_numerical_relativity/neutrino_transport_and_the_electron_fraction.md`]

**A kilonova's colour measures composition and essentially nothing else, and it is a
clock on the remnant.** Composing the luminosity and photosphere scalings gives
`T_eff ~ M^-0.163 v^-0.088 kappa^-0.413`: a factor of `30` in opacity moves the
temperature by `4.07`, two orders of magnitude in ejecta mass by only `2.11`, and the
velocity is almost irrelevant. That is what licenses "red" and "blue" kilonova as physical
categories. And Metzger's Table 4 puts the **disk wind in both rows**, separated by
whether the remnant collapsed promptly or survived: a surviving neutron star irradiates
the outflow with neutrinos, raising the electron fraction, lowering the opacity, turning
the transient blue. **So a colour is an equation-of-state measurement, taken with no
waveform and no tidal deformability.**
[`skills/knowledge/11_multimessenger/opacity_composition_and_the_kilonova_colour.md`]

**A kilonova is a poor scale for weighing ejecta, and the exponent says why.** Arnett's
law plus the `t^-1.3` r-process decay gives `L_peak ~ M^0.35 v^0.65 kappa^-0.65`, and all
three exponents follow from composing the peak timescale with the decay index rather than
from any fit. The mass dependence is weak because two effects nearly cancel: more ejecta
is more radioactive material, but it also peaks later, by which time the heating has
faded. Inverting, `M ~ L^2.86`, so **a factor of two in an observed peak luminosity is a
factor of seven in the inferred ejecta mass** and a factor of three is twenty-three. That
is the number to carry into any kilonova paper.
[`skills/knowledge/11_multimessenger/r_process_heating_and_the_kilonova_luminosity.md`]

**The Hulse-Taylor gravitational-wave test stopped improving in the 1990s, and the
limit is astrometry.** The observed orbital decay carries a Galactic-acceleration term
and a kinematic Shklovskii term, **both proportional to distance**, so more timing
improves the measurement and nothing about the subtraction. The test has sat at `0.3 %`
for decades. The Double Pulsar is ten times closer, a parallax gives `735 +/- 60 pc`, and
its test reaches `Pbdot_int/Pbdot_GR = 0.999963(63)`: **`0.0063 %`, a factor of `48`, and
the entire difference is knowing where the pulsar is.** Both systems' periastron advances
come out of the 1PN formula to three figures, `4.227` against `4.2` and `16.903` against
`16.9`.
[`skills/knowledge/09_tests_of_general_relativity/binary_pulsar_tests.md`]

**Blue and red kilonovae are one formula evaluated at two opacities.** The peak time is
`sqrt(3 M kappa / 4 pi beta v c)`, so a factor of `60` in opacity, lanthanide-free
against lanthanide-rich, is `7.75` in timescale, turning `0.77` days into `5.95`. **Every
dependence is a square root**, so the ejecta mass and velocity barely matter and the
opacity decides everything. Adiabatic expansion removes `2.5e-9` of the initial thermal
energy before transparency, so radioactive heating is not optional. And GW170817's
ten-hour delay was **`54 %`** of the blue component's rise and only `7 %` of the red's.
[`skills/knowledge/11_multimessenger/kilonova_timescales_and_the_opacity_split.md`]

**Run the light-ring congruence backwards and the merger falls out with nothing fitted.**
Quasinormal modes are the light ring, and the amplitude peak is the perturber crossing it;
BOB's answer to how both can be true is that they are one null congruence at different
times. Following it back to where it converges gives `A = A_p sech[gamma(t - t_p)]`, with
`gamma` and the asymptotic frequency from the remnant and everything else from continuity.
**No parameter is fitted to numerical relativity**, against `442` simulations for
`SEOBNRv5HM` and `1528` for `NRSur7dq4`. **Two factors of two hide in it**: the
empty-space transport law would give `sech^(1/2)`, a `20.8 M` ringdown instead of
`10.4 M`, and `gamma` is the damping rate, which is half the Lyapunov exponent
(`omega_I/(lambda/2)` converges to `0.999` by `l = 20`). Getting one right and the other
wrong is a factor of two.
[`skills/knowledge/03_waveform_modelling/backwards_one_body.md`]

**A sum of quasinormal modes is not the whole merger, and the leftover is what BOB was
describing.** The modes are not a complete set, so a residual must exist. Rational
filtering shows BOB captures exactly that residual, the **direct wave**, which is why it
beats a mode sum near the peak and agrees with it late. The direct wave's frequency is
**uncorrelated with the remnant's horizon frequency** and instead tracks the news
frequency at peak amplitude: it remembers the source, not the remnant. Which sharpens what
"adding overtones improves the fit" means, since part of what they improve is a component
that is not a mode.
[`skills/knowledge/03_waveform_modelling/the_direct_wave_and_what_bob_explains.md`]

**Ten percent sample efficiency is a proposal off by one and a half posterior widths.**
`DINGO-IS` reports a median efficiency of `10 %` over `42` events, two orders of
magnitude better than standard samplers. Inverting the `ESS/N = exp(-d^2)` law derived
elsewhere in the layer turns that into `1.52 sigma` for the network and `2.63 sigma` for
the samplers, which says the network gets the posterior's location and scale about right
and its shape somewhat wrong. **And the paper's two headline numbers are one statement**:
a `100x` efficiency gain and a `10x` reduction in log-evidence uncertainty are related by
`sigma_lnZ ~ 1/sqrt(ESS)` exactly, so quoting both as separate advantages double counts.
[`skills/knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md`]

**One of the two symmetries behind a thousandfold speedup is exact and the other is
broken by the antenna patterns.** A joint shift of the data and the coalescence time
leaves the likelihood unchanged to `1e-14`. A *relative* shift between detectors moves
the source around a delay ring, and the H1-L1 response ratio varies by a factor of
**`1.71`** around one such ring, computed from `lal`'s stored geometry. **That factor is
the whole content of the word "approximate"**: the timing half of a sky shift is exact
and the amplitude half is not.
[`skills/knowledge/12_machine_learning/equivariance_and_the_pose_of_the_data.md`]

**Below fifty solar masses, most of a numerical-relativity surrogate is not numerical
relativity.** Simulations are about twenty orbits long, and twenty orbits covers the
`20 Hz` band only above `51 M_sun`. At `NRHybSur3dq8`'s stated lower limit of
`2.25 M_sun` the signal has `3637` orbits, so **numerical relativity supplies `0.55 %` of
the waveform** and the rest is hybridized post-Newtonian and effective-one-body. The
quoted mismatch is against the model's own hybrids, so the hybridization error sits
outside it, and it dominates exactly where the NR fraction is smallest.
[`skills/knowledge/03_waveform_modelling/hybridisation_and_the_length_of_a_simulation.md`]

**The best surrogates are now more accurate than a default `match` call can measure.**
Every surrogate paper claims errors comparable to the simulations', which is a saturation
claim rather than an accuracy one. Against layer 10's SXS truncation mismatch of `1e-4`,
the newest eccentric surrogate has a median of `2e-5` and a maximum of `5e-4`: it
straddles the floor. And `2e-5` is **`85` times below** the default `pycbc.filter.match`
floor of `1.7e-3` from layer 07, and below the sub-sample floor of `2.3e-5` as well.
Three layers meet on one number.
[`skills/knowledge/03_waveform_modelling/surrogates_and_the_numerical_relativity_error_floor.md`]

**A rotation cannot change `ell`, so a quadrupole-only precessing model can never
produce an inertial `ell = 3`.** The Wigner matrices that twist a co-precessing waveform
into the inertial frame are block diagonal in `ell` and unitary within each block, to
`1e-14`. And at an opening angle of `0.7 rad` a co-precessing `(2,2)` puts **`32 %` of
its power into the inertial `(2,1)`**: most of a precessing binary's `(2,1)` is geometry,
not intrinsic emission. The rotation does break the equatorial-symmetry relation in the
inertial frame, but the recoil needs the co-precessing kind, which an aligned-spin input
does not have.
[`skills/knowledge/03_waveform_modelling/twisting_up_and_its_limits.md`]

**The spherical `(3,2)` ringdown channel is mostly leaked `(2,2)`.** Ringdown modes are
spheroidal and the data are spherical, so at a remnant spin of `0.69` the `(2,2)`
spheroidal carries `6.9 %` of its amplitude in the `l = 3` channel, and contamination
equals signal at `A22/A32 = 14.4`. Measured with `IMRPhenomXHM` the ratio runs `22` to
`49`, so the channel is **`1.5` to `3.4` times more contamination than signal**. At zero
spin the mixing is exactly zero, and only modes sharing `m` mix, which is why `(3,2)`
alone among the modelled modes needs the treatment.
[`skills/knowledge/03_waveform_modelling/ringdown_mode_mixing.md`]

**Freezing a logarithm before you Pade it costs a factor of three in waveform
accuracy.** EOB potentials are polynomials in `u = 1/r` whose coefficients are linear in
`log u`. The standard procedure treats `log u` as a constant, builds the Pade, then
substitutes it back, and the result is **rational in `log u`**, so re-expanding produces
`log^2`, `log^3` and an infinite tail. Both procedures reproduce the input series
exactly through the order they were built from and differ at the **first order beyond
it**, which is the only regime a resummation exists to supply. Fixing it moved
`TEOBResumS-Dali`'s median unfaithfulness from `1.06e-3` to `3.09e-4` with no new
physics and no new calibration.
[`skills/knowledge/03_waveform_modelling/resummation_and_the_logarithm_trap.md`]

**A waveform model that fills in negative-`m` modes by the symmetry relation predicts
exactly zero out-of-plane recoil.** Not approximately: `P_z / E = 7.6e-17`, because
`h_{l,-m} = (-1)^l conj(h_lm)` makes the radiated flux symmetric about the equator and
the momentum integrand odd. No amount of calibration supplies a structurally absent
degree of freedom, which is why `SEOBNRv5PHM` had a **`70 %` median recoil error** while
being accurate to a percent in mismatch. Computing the asymmetric modes takes it to
**`1 %`**.
[`skills/knowledge/03_waveform_modelling/equatorial_asymmetry_and_the_recoil.md`]

**Virgo did not detect GW170817, and that is why it was localized.** Computing the
antenna response from `lal`'s stored geometry at the actual sky position and time gives
`|F| = 0.304` for Virgo against `0.889` for Hanford: the source sat in a Virgo null, and
only `10 %` of the sky is that bad for it. The map shrank from `190` to `31 deg^2`, a
factor of `6.1`, **from a null result**. Because `F+^2 + Fx^2` is polarization
independent the inference needs no assumption about source orientation. That factor of
`6` took the candidate host list from eight galaxies to one.
[`skills/knowledge/11_multimessenger/sky_localization_and_the_informative_non_detection.md`]

**A coefficient set to one, entering to the three-halves power, reversed a conclusion.**
Whether a neutron-star black-hole merger produces light turns on tidal disruption
outside the innermost stable circular orbit, `q < (C_t/(C r_ISCO))^(3/2)`. Version 0.1.0
of that file set the tidal-radius coefficient `C_t` to one, obtained `q_max(0) = 0.95`,
and concluded that **a non-spinning black hole never disrupts a neutron star**. With the
fluid Roche value `C_t = 2.42` the threshold is `q_max(0) = 3.58`: a factor of `3.77`,
and the opposite conclusion. The corrected numbers sit `15` to `20 %` below an
independent mass-shedding condition, which is the right side to be on. **The error was
caught by ingesting a review that states the qualitative answer**, and the file now
leads with the correction.
[`skills/knowledge/11_multimessenger/what_emits_light_and_what_does_not.md`]

**A neural network trained as a classifier is a matched filter, exactly.** Binary
cross entropy is minimized by the class posterior, which is a strictly monotone
function of the likelihood ratio, so a converged network and a matched filter have
**identical** receiver operating characteristics: verified to `0.0` difference in both
false alarm rate and efficiency over `4e5` realizations. So "matching matched
filtering" is the ceiling, not an achievement, and a network's only room to win is
where the Gaussian-noise assumption fails. **The first mock data challenge found the
opposite**: parity on Gaussian noise, and a factor of `1.4` in distance behind PyCBC on
real O3 noise, which is `64 %` of the detectable volume.
[`skills/knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md`]

**A one-second analysis window keeps 64 % of a ten-second chirp, not 9 %.** The
concentration of signal-to-noise near merger means the duration fraction and the
information fraction differ by sevenfold, and over half the concentration comes from
the detector's rising low-frequency noise rather than from the waveform: with a flat
spectrum the same window keeps `30 %`. The window objection to machine-learning
searches is real and secondary, and cannot account for the benchmark gap.
[`skills/knowledge/12_machine_learning/signal_duration_and_the_analysis_window.md`]

**The published quadrupole formula in Flanagan & Hughes is wrong.** The journal
version and arXiv v1 and v2 print Eq. (4.23) with the transverse projection only,
omitting the `-(1/2) P_kl P_ij` trace removal, so the result is not a TT metric
perturbation. arXiv v3 corrects it. **The error is invisible in the paper's own
worked example**, because Sec. 4.4 evaluates on the orbital axis, where the omitted
term vanishes identically; off axis the spurious trace reaches exactly the
magnitude of the waveform. The DOI resolves to the uncorrected version, so any
agent retrieving the citation gets the wrong equation.
[`skills/knowledge/01_fundamentals/tt_projection_operator.md`]

**Mismatch below about `1e-3` may be measuring your time grid.** `pycbc.filter.match`
aligns waveforms only on the discrete sample grid by default, leaving a floor of
`1.7e-3` at half-sample offset. Sub-sample interpolation reduces it by a factor of
75. Any accuracy claim at the `1e-4` level needs that flag on.
[`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md`]

**Quasinormal modes are not a complete set, so an N-overtone ringdown fit is not a
projection.** A mode decaying in time necessarily blows up in space, making QNMs
non-normalisable: "it is in general impossible to represent regular initial data on
the spacetime as a sum of QNMs." Adding overtones improves a fit generically, which
is not the same as detecting them. [`skills/knowledge/04_black_holes`]

**LISA's massive-black-hole accuracy requirement is below what a standard match
calculation can measure.** The `1e-7` mismatch target implied by `1/(N_s SNR^2)` is
17,000 times below the default `pycbc.filter.match` floor, and still 227 times
below the floor sub-sample interpolation reaches. Neither the LISA waveform white
paper nor the matched-filtering literature states this; it follows from putting the
two side by side, and it means a default `match` call cannot verify the
requirement it is being used to check.
[`skills/knowledge/03_waveform_modelling`]

**The Hulse-Taylor orbital decay falls out with no free parameters.** Feeding the
measured masses, period and eccentricity of PSR B1913+16 into the leading-order
quadrupole result gives `<dP/dt> = -2.40e-12`, the observed value. The chain runs
from the Isaacson stress tensor through the quadrupole formula to an orbit average,
entirely inside this repository, and every link is checked. Drop the eccentricity
enhancement factor `f(0.6171) = 11.9` and the prediction is an order of magnitude
out. [`skills/knowledge/02_binary_dynamics/peters_mathews_enhancement.md`]

**The paper LALSuite cites for its detector response has a 1000 km error.**
Anderson, Brady, Creighton & Flanagan (2001) Eq. (B13) prints the WGS-84 local
radius with `cos(phi)` where it needs `cos^2(phi)`. The two forms agree exactly at
the equator and at the poles and diverge in between. The squared form reproduces
`lal`'s stored detector locations to a centimetre; the printed form does not.
[`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md`]

**Einstein Telescope's sky-averaged response is `3/20`, not `1/5`.** Its arms open
at 60 degrees, and `<F+^2> = sin^2(zeta)/5`. Using the familiar `1/5` overestimates
by 33 percent. [`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md`]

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

The format is an authoring discipline, not a lock-in. The content is prose and
equations, readable directly and exportable to other agent frameworks or to plain
retrieval context.

## Maturity tags

- **validated**, every claim cited or verified, checks pass in CI
- **provisional**, claims sourced but some unverified against software
- **contributed-unreviewed**, submitted, not yet reviewed

Never trust a skill above its tag.

## Reproducibility

If agents do science, the skill set is part of the methods section. Pin the skill
versions your agent had, so a paper can state exactly what it knew. Skill versions
are semantic and per-skill, and the intent is that a manifest hash over the set is
citable.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: original prose only, a citation
with an equation number for every factual claim, a runnable check for every
behavioural claim, and nothing that teaches a gwBenchmarks task.

## Sources

Knowledge layers are built from **open sources only**, each layer anchored on one
primary reference and stopping where that reference stops. `ideas/` is anchored on
community white papers only, for the same reason in a different form: a working group
stating that a problem is open is evidence about the field's position, and an ordinary
paper arguing that its own subject matters is not. Layer 01 is Flanagan &
Hughes (2005). Later layers are anchored on Blanchet's *Living Reviews*, Peters &
Mathews, Anderson, Brady, Creighton & Flanagan (2001), and Teukolsky; the full map
is in each layer's README.

Commercial textbooks are **private cross-checking references only**. They are consulted
to confirm that a result is standard, and are never the source from which content is
constructed.

No source text is redistributed here. Everything is original prose with precise
citations, in the manner of a review article.
