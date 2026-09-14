# Sources for layer 07

## `EvdM`

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen.
https://the-center-of-gravity.com/documents/522/

**This layer takes Sec. 7.2 only.** Sec. 7.1, on detector hardware, is not used.
Chapters 1, 2, 3, 4 and 6 are used in layers 04, 06 and 08.

| Section | Content | Knowledge file |
|---|---|---|
| 7.2.1, Eqs. (7.2.1)-(7.2.13) | the random-walk argument, the optimal filter, the Gaussian likelihood | `matched_filtering_optimality.md` |
| 7.2.2, Eqs. (7.2.30)-(7.2.53) | Bayes, the likelihood, maximum likelihood, the Fisher matrix | `bayesian_parameter_estimation_and_the_fisher_matrix.md` |
| 7.2.3, Eqs. (7.2.68)-(7.2.71) | hyper-parameters, selection effects, measurement uncertainty | `hierarchical_population_inference.md` |

`EvdM` Sec. 7.2.1 follows a standard textbook derivation of the optimal filter, and
Sec. 7.2.3 refers to Mandel, Farr & Gair (2019) for the hierarchical formalism.
**Neither underlying reference is used directly here.** The derivation is reproduced
from `EvdM` and checked independently.

### Citing a document under active revision

**This source is not version-stable**: no arXiv identifier, no DOI, and its Prelude
says it is "very much under construction". The copy used is dated **3 March 2026**,
retrieved 2026-09-01, with

```
sha256 = 01e36a5dbdf70479a93f6c14ed674a2b75b9316f7a763a7eeace8ec8fa7ca5a9
```

Equation numbers will drift; `scripts/check_inference.py` demonstrates every result
by computation, so the checks survive renumbering.

## `Veitch`

Veitch, J., Raymond, V., Farr, B., Farr, W. M., Graff, P. *et al.* (2015). "Robust
parameter estimation for compact binaries with ground-based gravitational-wave
observations using the LALInference software library." *Phys. Rev. D* **91**, 042003.
arXiv:1409.7215. **Open access.**

## `Ashton`

Ashton, G., Huebner, M., Lasky, P. D., Talbot, C., Ackley, K. *et al.* (2019).
"Bilby: A user-friendly Bayesian inference library for gravitational-wave astronomy."
*ApJS* **241**, 27. arXiv:1811.02042. **Open access.**

## `Roulet`

Roulet, J., Olsen, S., Mushkin, J., Islam, T., Venumadhav, T., Zackay, B. and
Zaldarriaga, M. (2022). "Removing degeneracy and multimodality in gravitational wave
source parameters." *Phys. Rev. D* **106**, 123015. arXiv:2207.03508.
**Open access.**

| Source | Content | Knowledge file |
|---|---|---|
| Veitch V, VI | samplers, evidence discrepancy, P-P calibration, cost | `posterior_sampling_and_calibration.md` |
| Ashton | the Bilby interface and its population module | `posterior_sampling_and_calibration.md` |
| Roulet III, IV, V, Eqs. (4), (5), (27b), (30)-(33) | degeneracy-removing coordinates, discrete symmetries, folding | `degeneracy_removing_coordinates_and_folding.md` |

**These three are version-stable**, unlike `EvdM`: all have DOIs and published
versions, and the arXiv identifiers are pinned to the versions used, v2, v1 and v2
respectively.

## Results derived here rather than taken from the sources

- **A P-P plot is blind to waveform systematics.** `Veitch` states the calibration
  hypothesis but does not separate its two failure modes. That a shared
  injection-recovery bias cancels exactly, leaving a diagonal plot, is demonstrated
  here.
- **The direction of the calibration failure.** A prior narrower than nature produces
  systematic **under-coverage** at every credible level, so the intervals are
  over-confident rather than merely wrong. Shown here by simulation.
- **Diagonalizing removes the correlation penalty exactly.** `Roulet` motivates its
  coordinates qualitatively; that rotating to the Fisher eigenbasis drives the
  inflation factor `(Gamma^-1)_ii Gamma_ii` to exactly 1, while the determinant is
  invariant, connects it to
  `bayesian_parameter_estimation_and_the_fisher_matrix.md` and is established here.

## `SS`

Sathyaprakash, B. S. and Schutz, B. F. (2009). "Physics, Astrophysics and Cosmology
with Gravitational Waves." *Living Reviews in Relativity* **12**, 2. arXiv:0903.0338.
DOI 10.12942/lrr-2009-2. **Open access.**

A 137-page review whose scope is far wider than this layer. **Only its detection
statistics and stochastic-background sections are used**; its treatment of sources,
the two-body problem, black hole spectroscopy and cosmography duplicates layers 02,
04, 06 and 08, which are anchored on better sources.

| Section | Content | Knowledge file |
|---|---|---|
| 4.8, Eqs. (71), (72) | trials factor, threshold, coincidence, network counting | `detection_thresholds_and_coincidence.md` |
| 4.7.3, 8.1, 8.1.1, Eqs. (133), (134) | `Omega_gw`, the strain conversion, cross-correlation | `stochastic_background_detection.md` |

**Dated in places.** `SS` is from 2009 and its event-rate expectations and detector
status are superseded. **The statistics are not**, and only the statistics are used.

### Results derived here rather than taken from `SS`

- **The threshold grows logarithmically with the trials factor.** `SS` computes the
  single number `7.5 sigma`. That one template gives `6.54` and a million gives
  `8.36`, so a million-fold larger bank costs under two sigma, is computed here.
- **Coincidence is worth more than bank size.** That two coincident `5 sigma` events
  equal one `7.38 sigma` event, a gain exceeding the entire million-template penalty,
  is established here.
- **`N >= 4` is the smallest network that can check itself.** `SS` gives the `2N - 1`
  count and says "four or more"; that `N = 3` is exactly determined with zero
  redundancy is made explicit.

## `IAS`, `GST`, `ARES`

Venumadhav, T., Zackay, B., Roulet, J., Dai, L. and Zaldarriaga, M. (2019). *Phys.
Rev. D* **100**, 023011. arXiv:1902.10341v2. **Open access.**

Cannon, K., Caudill, S., Chan, C., Cousins, B., Creighton, J. D. E. *et al.* (2021).
"GstLAL: A software framework for gravitational wave discovery." *SoftwareX* **14**,
100680. arXiv:2010.05082v1. **Open access.**

Koloniari, A. E., Koursoumpa, E. C., Nousi, P., Lampropoulos, P., Passalis, N.
*et al.* (2025). "New Gravitational Wave Discoveries Enabled by Machine Learning."
*Mach. Learn.: Sci. Technol.* arXiv:2407.07820v1. **Open access.**

| Source | Content | Knowledge file |
|---|---|---|
| IAS II, III A-III L, Table I | pipeline stages, banks, PSD drift, coincidence, coherent score | `search_pipeline_architecture.md` |
| GST | streaming architecture, low latency, template count | `search_pipeline_architecture.md` |
| ARES | ResNet search, training range, injection-based significance | `search_pipeline_architecture.md` |

## `WB`, `WP`

Wadekar, D., Venumadhav, T., Mehta, A. K., Roulet, J., Olsen, S., Zackay, B.
*et al.* (2024). *Phys. Rev. D* **110**, 084035. arXiv:2310.15233v2.
**Open access.**

Wadekar, D., Venumadhav, T., Roulet, J., Mehta, A. K., Zackay, B. *et al.* (2024).
*Phys. Rev. D* **110**, 044063. arXiv:2405.17400v2. **Open access.**

| Source | Content | Knowledge file |
|---|---|---|
| WB I, II | the dimensional cost argument, mode-by-mode banks | `higher_mode_searches.md` |
| WP III, IV | ranking statistic, allowed-combination constraint, band eraser | `higher_mode_searches.md` |

### Results derived here rather than taken from these five

- **Filtering modes separately is exact.** Asserted by `WB`; demonstrated here from
  the linearity of the inner product for arbitrary `(iota, phi0)`.
- **The allowed mode ratios form a one-parameter curve.** The phase drops out of the
  mode magnitudes, so the achievable ratios depend on `iota` alone. That random
  triples are generically far from that curve, and the background cost of ignoring
  it, are computed here.
- **The mode suppression is a power law**, `1.449 iota` and `1.775 iota^2`.
- **The bank-splitting gain is `0.77 sigma`** for `IAS`'s sparsest bank, and
  **`0.55 sigma`** is what `GST`'s `96x` larger bank costs. Both follow from the
  trials-factor calculation and are not in the papers.
- **The time-slide bound improves as `T^-2`.**
- **`ARES`'s training range is two independent constraints**, not nested.

### Positions not taken

**GW151216**, reported by `IAS` from public O1 data, has been debated in the
literature. It is cited as a matter of record only; nothing here depends on its
significance. The claim used is that independent pipelines produce different
candidate lists from identical data.

**No comparative pipeline sensitivities** are quoted anywhere. That would need
matched injection sets and consistent significance definitions.

## `PTS`, `SKAO`

NANOGrav, **`pulsar_timing_school`**, https://github.com/nanograv/pulsar_timing_school.
A teaching repository of Jupyter notebooks and exercises from IPTA and NANOGrav
schools. Used: `materials/pulsar_data_analysis/pulsar_timing_demo.ipynb` for the
generative model and likelihood, `materials/cit-busyweek/day4` for the
Hellings-Downs matrix and the power-law spectral density in `day4funcs.py`, and
`day2` for the noise model.

**This is a code and teaching resource, not a paper**, and has no version identifier.
The material used is stable textbook content, and every result taken from it is
re-derived in `scripts/check_pulsar_timing.py`. The Hellings-Downs form as stated
there cites Lee, Jenet & Price (2008), *ApJ* **684**, 1304, Eq. (A30); the result
originates with Hellings & Downs (1983), *ApJ* **265**, L39.

Shannon, R. M. *et al.* (2026). "The SKAO Pulsar Timing Array." arXiv:2607.03059v1,
in *Advancing Astrophysics with the SKA II*. **Open access.** Used for the two-part
structure of the background signal and the noise taxonomy only.

| Source | Content | Knowledge file |
|---|---|---|
| PTS day4, `day4funcs.py` | the Hellings-Downs matrix, power-law spectral density | `hellings_downs_correlation.md`, `pulsar_timing_residuals_and_noise.md` |
| PTS `pulsar_timing_demo` | residuals, design matrix, marginalization, optimal statistic | `pulsar_timing_residuals_and_noise.md`, `hellings_downs_correlation.md` |
| SKAO Sec. 2 | common red noise against correlated background; noise taxonomy | both |

### Results derived here rather than taken from either

- **The Hellings-Downs curve averages to exactly zero over an isotropic sky.**
  Verified symbolically; the three terms give `-3/8`, `-1/8`, `+1/2`. Neither source
  states it, and it matters: **the mean pair correlation is not the discriminator**,
  the angular structure is.
- **A linear correlation against separation is the wrong statistic.** The curve is
  non-monotonic, so that statistic is near zero for a genuine background too. Binned
  angular structure separates the cases; shown here.
- **`gamma = 13/3` derived from Peters.** The teaching materials give `alpha = -2/3`
  as the massive-black-hole-binary value. That it follows from `dt/df ~ f^(-11/3)`
  in `skills/knowledge/02_binary_dynamics/circular_orbital_decay.md` and
  `h ~ f^(2/3)`, so the nanohertz spectral index **is** Peters' formula, is assembled
  here.
- **The timing model is a frequency-dependent filter.** Demonstrated by projecting a
  red timeseries orthogonally to a quadratic design matrix: steep red noise loses
  most of its variance, white noise essentially none.

## Relation to the existing skill

`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md` covers the practical side: computing
matches with PyCBC, the discrete time-grid floor, `f_low` dominance, power-spectral-
density construction traps, and the mismatch-to-rate-loss relation. **There is no
overlap in content.** That skill uses the inner product; this layer derives it and
says what its assumptions are.

## Results derived here rather than taken from `EvdM`

- **`(Gamma^-1)_ii >= 1/Gamma_ii`.** `EvdM` gives the Fisher matrix and its inverse
  without distinguishing marginalized from conditional errors. The inequality, the
  equality condition, and the size of the gap for a correlated pair are established
  here.
- **The direction of the two population biases.** `EvdM` writes both corrections but
  does not say what each one does. That selection moves the location while ignored
  measurement error broadens the width is demonstrated here by simulation.

## Still needed

- **Signal-consistency statistics.** The chi-squared style tests that do much of the
  glitch rejection in production pipelines. `search_pipeline_architecture.md` names
  the stage; no source used derives the statistics.
- **`p_astro` construction**, `IAS` Sec. III L, and its dependence on an assumed
  astrophysical rate.
- **The marginalization over `(iota, phi0)`** that turns three mode timeseries into
  one statistic, and the empirical template-dependent background of `WP`.
- **Machine learning inside waveform modelling.** `WB` uses it to generate `(3,3)`
  and `(4,4)` from a given `(2,2)` and to compress `(2,2)` banks. This is machine
  learning as a waveform tool rather than a classifier, and it is not covered.
- **Known failure modes of Fisher forecasts** at moderate signal-to-noise, which are
  well documented in the literature and not covered by any source used here.
- **Rate inference.** The hierarchical likelihood given is for the population shape;
  the absolute merger rate needs an inhomogeneous Poisson treatment.
- **The sampling-prior division** in hierarchical inference, a standard trap that
  `EvdM` does not mention. Recorded as an assumption in the file.
- **Detector hardware**, `EvdM` Sec. 7.1, including the interferometer response,
  noise budget and the detector network.

## Added without a primary source

`inverse_problems_and_non_uniqueness.md` is **derived rather than transcribed**, and has
no anchoring paper. Its conditioning argument is standard numerical linear algebra, its
mode frequencies were computed by running `qnm` 0.4.4 at `a = 0.69`, and the
non-completeness result it complements is anchored in layer 04 on Berti, Cardoso &
Starinets (2009), arXiv:0905.2975.

It was written to close a gap identified by the internal gwSkills negative-result field
guide, which listed inverse-problem non-uniqueness among the results this repository did
not carry. **The gap was visible only because
`skills/negative_results/REGISTRY.md` records what is absent as well as what is present.**

What it does not settle: how to fix non-uniqueness. Bayesian model selection with an
explicit parameter penalty, physically motivated amplitude priors and joint fits across
events are all responses, and none is evaluated. The numbers are for one remnant spin and
one window family; the scalings are general and the values are not.

## Continuous waves

`continuous_waves_and_the_spindown_limit.md` and `coherent_and_semicoherent_searches.md`
are anchored on

  Riles, K. (2023). *Searches for Continuous-Wave Gravitational Radiation*.
  *Living Reviews in Relativity* **26**, 3. arXiv:2206.06447v2.
  DOI 10.1007/s41114-023-00044-3. **Open access.**

They were written to close the largest gap recorded in
`skills/negative_results/REGISTRY.md`, where continuous waves appeared as an entry with no
home: the whole source class was absent from this repository rather than merely a null
result about it.

Every number is computed from the formulae rather than quoted, which is how the spindown
limits can be checked: the derived values for the Crab and Vela reproduce the published
figures of `1.42e-24` and `3.28e-24`.

**A first draft claimed that a pulsar three times faster beats one ten times closer.** It
does not, `9` against `10`, and the check caught it. The corrected statement is about the
population rather than a pair: `f_rot^2` spans `26` times more dynamic range across the
observed population than `1/d` does.

What these files do not settle: what ellipticity a neutron star crust can actually
sustain, which is an equation-of-state question this repository does not cover and which
the bounds are only interesting relative to; accreting systems, where the spindown
argument does not apply in the same form; and the optimal segment length for a given
computing budget, which is a search-design question `Riles` reviews rather than derives.

## Priors

`pe_priors_lvk_and_ias.md` is anchored on three papers and three code bases.

  `GWTC4`: Abac, A. G. *et al.* (LIGO Scientific, Virgo and KAGRA Collaborations) (2025).
  "GWTC-4.0: Methods for Identifying and Characterizing Gravitational-wave Transients."
  *ApJL* **1004**, L21. arXiv:2508.18081. **Open access.** Sec. 5.5 states the priors; Secs. 5.9.1 and 5.9.2 give the settings for
  O4a candidates and summarises GWTC-2.1 and GWTC-3.

  `IAS`: Olsen, S., Venumadhav, T., Mushkin, J., Roulet, J., Zackay, B. and Zaldarriaga, M.
  (2022). "New binary black hole mergers in the LIGO-Virgo O3a data." *Phys. Rev. D*
  **106** (2022). arXiv:2201.02252. **Open access.** Table I and the discussion of the spin prior.

  `Roulet`, above, Appendix B, Eqs. (B2), (B3), for the aligned-spin difference under the
  flat effective-spin prior.

Consulted for single statements: GWTC-3 (arXiv:2111.03606) for the NSBH mass-ratio default
and the prior dependence of `chi_p`; GWTC-2.1 (arXiv:2108.01045) for its distance prior and
cosmology; Zackay et al. (2019), arXiv:1902.10331, which introduced the flat effective-spin
prior; Olsen et al. (2021), arXiv:2106.13821, which compares it with the isotropic prior;
Callister (2021), arXiv:2104.09508, for analytic forms of the induced `chi_eff` and `chi_p`
priors.

Code read at: bilby `ae1fdf0` (2026-09-11), `bilby/gw/prior.py` and `bilby/gw/prior_files/`;
bilby_pipe `be6c770` (2026-09-01), `bilby_pipe/data_files/` and `input.py`; cogwheel
`fdede2f` (2026-04-07), `cogwheel/gw_prior/`.

**Every consequence is computed rather than quoted**, in `scripts/check_priors.py`.

**What these do not settle:** how much each prior moves individual catalogue events, which
the catalogue papers do not tabulate, and the calibration-prior implementation error that
`GWTC4` Sec. 5.9.3 reports for LHO and LLO in earlier catalogues.

## Eccentric analyses

`eccentric_pe_priors_and_anomalies.md` is anchored on four analyses of LVK data and two code
bases.

  `Planas`: Planas, M. de Ll., Ramos-Buades, A., García-Quirós, C. *et al.* (2025).
  "Eccentric or circular? A reanalysis of binary black hole gravitational wave events for
  orbital eccentricity signatures." *Phys. Rev. D* **112**. arXiv:2504.15833.
  **Open access.** Sec. II, Eqs. (2.4)-(2.7) for `e_GW` and `l_GW`, and the priors.

  `Gupte`: Gupte, N., Ramos-Buades, A., Buonanno, A. *et al.* (2025). "Evidence for
  eccentricity in the population of binary black holes observed by LIGO-Virgo-KAGRA."
  *Phys. Rev. D* **112**. arXiv:2404.14286. **Open access.** Secs. III, IV A.

  Romero-Shaw, I. M., Lasky, P. D. and Thrane, E. (2022). "Four eccentric mergers increase
  the evidence that LIGO-Virgo-KAGRA's binary black holes form dynamically." *ApJ* **940**.
  arXiv:2206.14695. **Open access.**

  Ramos-Buades, A., Buonanno, A. and Gair, J. (2023). "Bayesian inference of binary black
  holes with inspiral-merger-ringdown waveforms using two eccentric parameters."
  *Phys. Rev. D* **108**. arXiv:2309.15528. **Open access.** Sec. III.

Consulted for single statements: Knee et al. (2022), arXiv:2207.14346, for the SEOBNRE to
TEOBResumS eccentricity mapping and its log-uniform prior; Clarke et al. (2022),
arXiv:2206.14006, for the resolvability of the argument of periapsis; Romero-Shaw et al.
(2019), arXiv:1909.05466, for the original log-uniform eccentricity prior with reweighting.

Code read at: pyseobnr 0.3.6, `generate_waveform.py` and `models/SEOBNRv5EHM.py`;
TEOBResumS `758342d` (2026-07-10), `C/src/TEOBResumSPars.c`, `C/src/TEOBResumS.h` and
`Python/Examples/`.

**Every consequence is computed rather than quoted**, in `scripts/check_eccentric_priors.py`,
including the Bayes-factor sensitivity, the anomaly transformation by Kepler's equation and
the reference-frequency conversion by Peters' evolution. **A first draft of the anomaly check
used a true anomaly unwrapped to `(0, 2 pi)` and reported that pericentre is favoured; the
wrapped calculation shows the opposite**, and the file states the corrected direction.

**What these do not settle:** eccentric and precessing analyses together, which none of the
anchors perform, and astrophysical priors on the eccentric fraction.
