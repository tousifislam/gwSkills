# gwSkills

Machine-readable gravitational-wave domain knowledge, for agents and for people.

The field's tacit knowledge has never been written down in one place. Which
eccentricity definition a paper means (there are three, and none is gauge
invariant), why your mismatch disagrees with someone
else's by a factor of 23, that Maggiore and LALSuite define the polarization angle
with opposite sign. It transmits through group meetings and advisors. This is an
attempt to encode it, with citations and with executable checks.

Companion to [gwBenchmarks](https://github.com/tousifislam/gwBenchmarks)
(arXiv:2605.11269), which measures whether an LLM can do GW physics, and gwAgent
(arXiv:2605.11280), which shows an agentic workflow doing it.

Every source used, and where each one landed, is listed in
[`REFERENCES.md`](REFERENCES.md).

## Knowledge

Skills are composed from an atomic, source-anchored knowledge base. One file, one
result, with its assumptions, validity range and failure modes attached.

| Layer | Source | Files | Checks |
|---|---|---|---|
| [`01_fundamentals`](knowledge/01_fundamentals) | Flanagan & Hughes (2005), arXiv:gr-qc/0501041v3; Anderson et al., arXiv:gr-qc/0008066 | 23 | 100 |
| [`02_binary_dynamics`](knowledge/02_binary_dynamics) | Blanchet, *Living Reviews*, arXiv:1310.1528; Bern et al., arXiv:1908.01493; Kosower et al., arXiv:1811.10950; Schäfer & Jaranowski, arXiv:1805.07240 | 27 | 125 |
| [`03_waveform_modelling`](knowledge/03_waveform_modelling) | LISA Consortium Waveform WG, arXiv:2311.01300v3; Tiglio & Villanueva, arXiv:2101.11608; the modern EOB, Phenom, surrogate and BOB literatures (60 papers, see layer sources) | 31 | 114 |
| [`04_black_holes`](knowledge/04_black_holes) | Berti, Cardoso & Starinets, arXiv:0905.2975; Cardoso, Biswas & Sarkar, arXiv:2511.14841; Ezquiaga & van de Meent (2026) | 19 | 102 |
| [`05_environmental_effects`](knowledge/05_environmental_effects) | Cardoso, Biswas & Sarkar, arXiv:2511.14841 | 4 | 22 |
| [`06_propagation_and_cosmology`](knowledge/06_propagation_and_cosmology) | Ezquiaga & van de Meent (2026) | 3 | 13 |
| [`07_detection_and_inference`](knowledge/07_detection_and_inference) | Ezquiaga & van de Meent (2026); Veitch et al., arXiv:1409.7215; Roulet et al., arXiv:2207.03508; Sathyaprakash & Schutz, arXiv:0903.0338; IAS, GstLAL and AresGW pipelines; NANOGrav pulsar_timing_school; SKAO PTA | 12 | 60 |
| [`08_black_hole_astrophysics`](knowledge/08_black_hole_astrophysics) | Celoria, Oliveri, Sesana & Mapelli, arXiv:1807.11489; Ezquiaga & van de Meent (2026); Mandel & Broekgaarden, arXiv:2107.14239 | 15 | 80 |
| [`09_tests_of_general_relativity`](knowledge/09_tests_of_general_relativity) | Yunes, Siemens & Yagi, arXiv:2408.05240; Dhanpal et al., arXiv:1804.03297; Islam et al., arXiv:1910.14259; Freire & Wex, arXiv:2407.16540 | 4 | 19 |
| [`10_numerical_relativity`](knowledge/10_numerical_relativity) | Sperhake, arXiv:1411.3997; Centrella et al., arXiv:1010.5260; Winicour, arXiv:0810.1903; Cook, arXiv:gr-qc/0007085; Lehner & Pretorius, arXiv:1405.4840; Baumgarte & Shapiro, arXiv:gr-qc/0211028; Cardoso et al., arXiv:1409.0014; SXS, RIT and MAYA catalogues; Foucart, arXiv:2209.02538 | 9 | 42 |
| [`11_multimessenger`](knowledge/11_multimessenger) | Corsi et al., *Front. Astron. Space Sci.* **11**, 1386748; Nicholl & Andreoni, arXiv:2410.18274; Powell & Lasky, arXiv:2410.12105; Singhal et al., arXiv:2204.05648; Metzger, arXiv:1910.01617; Kyutoku et al., arXiv:2110.06218 | 9 | 50 |
| [`12_machine_learning`](knowledge/12_machine_learning) | Cuoco, Cavaglia, Heng, Keitel & Messenger, arXiv:2412.15046; the DINGO lineage (10 papers, see layer sources) | 12 | 41 |

**The layer numbers began as reserved slots rather than a sequence**, so that a gap
would read as "not written yet" and never as "missing by accident". **They are now
contiguous and there are no gaps**: every slot in the original plan is written, and a
thirteenth reserved for scientific workflows was retired rather than filled, because
procedural knowledge about running an analysis belongs in `software/` and has no open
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

**770 physics checks, all passing** against LALSuite 7.26, PyCBC and SymPy, plus 239
structural checks on the software maps below.

```
python run_checks.py
```

## Software

Physics tells you what a number means. It does not tell you which function returns it.
[`software/`](software) maps twenty-nine gravitational wave codes, one directory each, so an
agent can reach for the right entry point without reading the repository first.

| Group | Maps |
|---|---|
| Waveform models | `lalsuite`, `pyseobnr`, `teobresums`, `gwsurrogate`, `BHPTNRSurrogate`, `gwModels`, `WaSABI` |
| Building surrogates | `pySurrogate`, `surrogate_modeling` |
| Waveform handling and analysis | `gwtools`, `gwModeller`, `BHPTutils`, `gwMiner`, `pycbc`, `cogwheel` |
| Numerical relativity data | `sxs`, `scri`, `mayawaves` |
| Remnants and ringdown | `gw_remnant`, `BHPTNR_Remnant`, `qnmfits`, `gwtails` |
| Populations and dynamics | `gwGenealogy`, `Rapster`, `cBHBd`, `fastcluster_open`, `precession` |
| LLMs and GW physics | `gwBenchmarks`, `gwAgent` |

Each map is a `SKILL.md` (what the package is for, links, entry points, and the
conventions that bite) beside a `CODEMAP.md` (structure and module guide). Three rules
hold across the tree, each enforced by a check:

**Every path is relative to the software, never to a machine.** No home directory, no
environment name, no `sys.path` from anyone's laptop.

**Every map names where the code lives.** A forge URL (GitHub, GitLab, Bitbucket, LIGO
GitLab) and an explicit answer to whether the package is on PyPI, either the project URL
or the words *not on PyPI*. A reader who cannot find the source cannot check the map.

**Every map is a snapshot, and the code is the authority.** Each skill declares the
version and date it was `mapped_against`, and ends by telling the reader to stop trusting
the map and go look, with the commands for doing so. The shared protocol is
[`software/EXPLORATION.md`](software/EXPLORATION.md). A map lists what was found; it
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
`matched-filtering-and-mismatch` section 3, were both found by experiment and are
not stated in any of the source texts.

## Findings worth the click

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
[`knowledge/10_numerical_relativity/neutrino_transport_and_the_electron_fraction.md`]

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
[`knowledge/11_multimessenger/opacity_composition_and_the_kilonova_colour.md`]

**A kilonova is a poor scale for weighing ejecta, and the exponent says why.** Arnett's
law plus the `t^-1.3` r-process decay gives `L_peak ~ M^0.35 v^0.65 kappa^-0.65`, and all
three exponents follow from composing the peak timescale with the decay index rather than
from any fit. The mass dependence is weak because two effects nearly cancel: more ejecta
is more radioactive material, but it also peaks later, by which time the heating has
faded. Inverting, `M ~ L^2.86`, so **a factor of two in an observed peak luminosity is a
factor of seven in the inferred ejecta mass** and a factor of three is twenty-three. That
is the number to carry into any kilonova paper.
[`knowledge/11_multimessenger/r_process_heating_and_the_kilonova_luminosity.md`]

**The Hulse-Taylor gravitational-wave test stopped improving in the 1990s, and the
limit is astrometry.** The observed orbital decay carries a Galactic-acceleration term
and a kinematic Shklovskii term, **both proportional to distance**, so more timing
improves the measurement and nothing about the subtraction. The test has sat at `0.3 %`
for decades. The Double Pulsar is ten times closer, a parallax gives `735 +/- 60 pc`, and
its test reaches `Pbdot_int/Pbdot_GR = 0.999963(63)`: **`0.0063 %`, a factor of `48`, and
the entire difference is knowing where the pulsar is.** Both systems' periastron advances
come out of the 1PN formula to three figures, `4.227` against `4.2` and `16.903` against
`16.9`.
[`knowledge/09_tests_of_general_relativity/binary_pulsar_tests.md`]

**Blue and red kilonovae are one formula evaluated at two opacities.** The peak time is
`sqrt(3 M kappa / 4 pi beta v c)`, so a factor of `60` in opacity, lanthanide-free
against lanthanide-rich, is `7.75` in timescale, turning `0.77` days into `5.95`. **Every
dependence is a square root**, so the ejecta mass and velocity barely matter and the
opacity decides everything. Adiabatic expansion removes `2.5e-9` of the initial thermal
energy before transparency, so radioactive heating is not optional. And GW170817's
ten-hour delay was **`54 %`** of the blue component's rise and only `7 %` of the red's.
[`knowledge/11_multimessenger/kilonova_timescales_and_the_opacity_split.md`]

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
[`knowledge/03_waveform_modelling/backwards_one_body.md`]

**A sum of quasinormal modes is not the whole merger, and the leftover is what BOB was
describing.** The modes are not a complete set, so a residual must exist. Rational
filtering shows BOB captures exactly that residual, the **direct wave**, which is why it
beats a mode sum near the peak and agrees with it late. The direct wave's frequency is
**uncorrelated with the remnant's horizon frequency** and instead tracks the news
frequency at peak amplitude: it remembers the source, not the remnant. Which sharpens what
"adding overtones improves the fit" means, since part of what they improve is a component
that is not a mode.
[`knowledge/03_waveform_modelling/the_direct_wave_and_what_bob_explains.md`]

**Ten percent sample efficiency is a proposal off by one and a half posterior widths.**
`DINGO-IS` reports a median efficiency of `10 %` over `42` events, two orders of
magnitude better than standard samplers. Inverting the `ESS/N = exp(-d^2)` law derived
elsewhere in the layer turns that into `1.52 sigma` for the network and `2.63 sigma` for
the samplers, which says the network gets the posterior's location and scale about right
and its shape somewhat wrong. **And the paper's two headline numbers are one statement**:
a `100x` efficiency gain and a `10x` reduction in log-evidence uncertainty are related by
`sigma_lnZ ~ 1/sqrt(ESS)` exactly, so quoting both as separate advantages double counts.
[`knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md`]

**One of the two symmetries behind a thousandfold speedup is exact and the other is
broken by the antenna patterns.** A joint shift of the data and the coalescence time
leaves the likelihood unchanged to `1e-14`. A *relative* shift between detectors moves
the source around a delay ring, and the H1-L1 response ratio varies by a factor of
**`1.71`** around one such ring, computed from `lal`'s stored geometry. **That factor is
the whole content of the word "approximate"**: the timing half of a sky shift is exact
and the amplitude half is not.
[`knowledge/12_machine_learning/equivariance_and_the_pose_of_the_data.md`]

**Below fifty solar masses, most of a numerical-relativity surrogate is not numerical
relativity.** Simulations are about twenty orbits long, and twenty orbits covers the
`20 Hz` band only above `51 M_sun`. At `NRHybSur3dq8`'s stated lower limit of
`2.25 M_sun` the signal has `3637` orbits, so **numerical relativity supplies `0.55 %` of
the waveform** and the rest is hybridized post-Newtonian and effective-one-body. The
quoted mismatch is against the model's own hybrids, so the hybridization error sits
outside it, and it dominates exactly where the NR fraction is smallest.
[`knowledge/03_waveform_modelling/hybridisation_and_the_length_of_a_simulation.md`]

**The best surrogates are now more accurate than a default `match` call can measure.**
Every surrogate paper claims errors comparable to the simulations', which is a saturation
claim rather than an accuracy one. Against layer 10's SXS truncation mismatch of `1e-4`,
the newest eccentric surrogate has a median of `2e-5` and a maximum of `5e-4`: it
straddles the floor. And `2e-5` is **`85` times below** the default `pycbc.filter.match`
floor of `1.7e-3` from layer 07, and below the sub-sample floor of `2.3e-5` as well.
Three layers meet on one number.
[`knowledge/03_waveform_modelling/surrogates_and_the_numerical_relativity_error_floor.md`]

**A rotation cannot change `ell`, so a quadrupole-only precessing model can never
produce an inertial `ell = 3`.** The Wigner matrices that twist a co-precessing waveform
into the inertial frame are block diagonal in `ell` and unitary within each block, to
`1e-14`. And at an opening angle of `0.7 rad` a co-precessing `(2,2)` puts **`32 %` of
its power into the inertial `(2,1)`**: most of a precessing binary's `(2,1)` is geometry,
not intrinsic emission. The rotation does break the equatorial-symmetry relation in the
inertial frame, but the recoil needs the co-precessing kind, which an aligned-spin input
does not have.
[`knowledge/03_waveform_modelling/twisting_up_and_its_limits.md`]

**The spherical `(3,2)` ringdown channel is mostly leaked `(2,2)`.** Ringdown modes are
spheroidal and the data are spherical, so at a remnant spin of `0.69` the `(2,2)`
spheroidal carries `6.9 %` of its amplitude in the `l = 3` channel, and contamination
equals signal at `A22/A32 = 14.4`. Measured with `IMRPhenomXHM` the ratio runs `22` to
`49`, so the channel is **`1.5` to `3.4` times more contamination than signal**. At zero
spin the mixing is exactly zero, and only modes sharing `m` mix, which is why `(3,2)`
alone among the modelled modes needs the treatment.
[`knowledge/03_waveform_modelling/ringdown_mode_mixing.md`]

**Freezing a logarithm before you Pade it costs a factor of three in waveform
accuracy.** EOB potentials are polynomials in `u = 1/r` whose coefficients are linear in
`log u`. The standard procedure treats `log u` as a constant, builds the Pade, then
substitutes it back, and the result is **rational in `log u`**, so re-expanding produces
`log^2`, `log^3` and an infinite tail. Both procedures reproduce the input series
exactly through the order they were built from and differ at the **first order beyond
it**, which is the only regime a resummation exists to supply. Fixing it moved
`TEOBResumS-Dali`'s median unfaithfulness from `1.06e-3` to `3.09e-4` with no new
physics and no new calibration.
[`knowledge/03_waveform_modelling/resummation_and_the_logarithm_trap.md`]

**A waveform model that fills in negative-`m` modes by the symmetry relation predicts
exactly zero out-of-plane recoil.** Not approximately: `P_z / E = 7.6e-17`, because
`h_{l,-m} = (-1)^l conj(h_lm)` makes the radiated flux symmetric about the equator and
the momentum integrand odd. No amount of calibration supplies a structurally absent
degree of freedom, which is why `SEOBNRv5PHM` had a **`70 %` median recoil error** while
being accurate to a percent in mismatch. Computing the asymmetric modes takes it to
**`1 %`**.
[`knowledge/03_waveform_modelling/equatorial_asymmetry_and_the_recoil.md`]

**Virgo did not detect GW170817, and that is why it was localized.** Computing the
antenna response from `lal`'s stored geometry at the actual sky position and time gives
`|F| = 0.304` for Virgo against `0.889` for Hanford: the source sat in a Virgo null, and
only `10 %` of the sky is that bad for it. The map shrank from `190` to `31 deg^2`, a
factor of `6.1`, **from a null result**. Because `F+^2 + Fx^2` is polarization
independent the inference needs no assumption about source orientation. That factor of
`6` took the candidate host list from eight galaxies to one.
[`knowledge/11_multimessenger/sky_localization_and_the_informative_non_detection.md`]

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
[`knowledge/11_multimessenger/what_emits_light_and_what_does_not.md`]

**A neural network trained as a classifier is a matched filter, exactly.** Binary
cross entropy is minimized by the class posterior, which is a strictly monotone
function of the likelihood ratio, so a converged network and a matched filter have
**identical** receiver operating characteristics: verified to `0.0` difference in both
false alarm rate and efficiency over `4e5` realizations. So "matching matched
filtering" is the ceiling, not an achievement, and a network's only room to win is
where the Gaussian-noise assumption fails. **The first mock data challenge found the
opposite**: parity on Gaussian noise, and a factor of `1.4` in distance behind PyCBC on
real O3 noise, which is `64 %` of the detectable volume.
[`knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md`]

**A one-second analysis window keeps 64 % of a ten-second chirp, not 9 %.** The
concentration of signal-to-noise near merger means the duration fraction and the
information fraction differ by sevenfold, and over half the concentration comes from
the detector's rising low-frequency noise rather than from the waveform: with a flat
spectrum the same window keeps `30 %`. The window objection to machine-learning
searches is real and secondary, and cannot account for the benchmark gap.
[`knowledge/12_machine_learning/signal_duration_and_the_analysis_window.md`]

**The published quadrupole formula in Flanagan & Hughes is wrong.** The journal
version and arXiv v1 and v2 print Eq. (4.23) with the transverse projection only,
omitting the `-(1/2) P_kl P_ij` trace removal, so the result is not a TT metric
perturbation. arXiv v3 corrects it. **The error is invisible in the paper's own
worked example**, because Sec. 4.4 evaluates on the orbital axis, where the omitted
term vanishes identically; off axis the spurious trace reaches exactly the
magnitude of the waveform. The DOI resolves to the uncorrected version, so any
agent retrieving the citation gets the wrong equation.
[`knowledge/01_fundamentals/tt_projection_operator.md`]

**Maggiore and LALSuite define the polarization angle with opposite sign.**
`psi_LAL = -psi_Maggiore`, verified to `4.4e-16` over 1000 sky-and-angle samples.
The error is silent, because the observed strain is correct in either convention as
long as you do not mix them. It surfaces as a polarization posterior mirrored about
zero. [`gw-conventions-crosswalk` axis 5]

**Mismatch below about `1e-3` may be measuring your time grid.** `pycbc.filter.match`
aligns waveforms only on the discrete sample grid by default, leaving a floor of
`1.7e-3` at half-sample offset. Sub-sample interpolation reduces it by a factor of
75. Any accuracy claim at the `1e-4` level needs that flag on.
[`matched-filtering-and-mismatch` section 3]

**Quasinormal modes are not a complete set, so an N-overtone ringdown fit is not a
projection.** A mode decaying in time necessarily blows up in space, making QNMs
non-normalisable: "it is in general impossible to represent regular initial data on
the spacetime as a sum of QNMs." Adding overtones improves a fit generically, which
is not the same as detecting them. [`knowledge/04_black_holes`]

**LISA's massive-black-hole accuracy requirement is below what a standard match
calculation can measure.** The `1e-7` mismatch target implied by `1/(N_s SNR^2)` is
17,000 times below the default `pycbc.filter.match` floor, and still 227 times
below the floor sub-sample interpolation reaches. Neither the LISA waveform white
paper nor the matched-filtering literature states this; it follows from putting the
two side by side, and it means a default `match` call cannot verify the
requirement it is being used to check.
[`knowledge/03_waveform_modelling`]

**The Hulse-Taylor orbital decay falls out with no free parameters.** Feeding the
measured masses, period and eccentricity of PSR B1913+16 into the leading-order
quadrupole result gives `<dP/dt> = -2.40e-12`, the observed value. The chain runs
from the Isaacson stress tensor through the quadrupole formula to an orbit average,
entirely inside this repository, and every link is checked. Drop the eccentricity
enhancement factor `f(0.6171) = 11.9` and the prediction is an order of magnitude
out. [`knowledge/02_binary_dynamics/peters_mathews_enhancement.md`]

**The paper LALSuite cites for its detector response has a 1000 km error.**
Anderson, Brady, Creighton & Flanagan (2001) Eq. (B13) prints the WGS-84 local
radius with `cos(phi)` where it needs `cos^2(phi)`. The two forms agree exactly at
the equator and at the poles and diverge in between. The squared form reproduces
`lal`'s stored detector locations to a centimetre; the printed form does not.
[`gw-detector-response` section 2]

**Einstein Telescope's sky-averaged response is `3/20`, not `1/5`.** Its arms open
at 60 degrees, and `<F+^2> = sin^2(zeta)/5`. Using the familiar `1/5` overestimates
by 33 percent. [`gw-detector-response` section 5]

## Using them

Skills are authored as `SKILL.md` with YAML frontmatter, the Anthropic Agent Skills
format. Each directory is self-contained:

```
knowledge/<NN>_<topic>/
├── README.md                the layer index
├── <result>.md              one file per physical result
├── scripts/check_*.py       executable validation
└── references/sources.md    full citations, and what the source does not settle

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
primary reference and stopping where that reference stops. Layer 01 is Flanagan &
Hughes (2005). Later layers are anchored on Blanchet's *Living Reviews*, Peters &
Mathews, Anderson, Brady, Creighton & Flanagan (2001), and Teukolsky; the full map
is in each layer's README.

Commercial textbooks are **private cross-checking references only**. Maggiore,
Poisson & Will, and Creighton & Anderson are consulted to confirm that a result is
standard, and are never the source from which content is constructed. The one
exception is `gw-conventions-crosswalk`, whose subject *is* what the textbooks
disagree about: citing a source in order to document its convention is not the same
as building content from it.

No source text is redistributed here. Everything is original prose with precise
citations, in the manner of a review article.
