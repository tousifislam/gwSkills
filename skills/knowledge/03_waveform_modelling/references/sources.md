# Sources for layer 03

## `LWG`

LISA Consortium Waveform Working Group. "Waveform Modelling for the Laser
Interferometer Space Antenna." arXiv:**2311.01300v3** (1 May 2026).

A community white paper reviewing the state of waveform models for LISA sources
and the development still needed. Roughly 140 pages with over 100 named
contributors.

**This is a review, not a primary source.** It is used here for the things a review
does better than a primary paper: the accuracy criteria that connect data analysis
to modelling, the taxonomy of modelling approaches and their domains, and the
statement of what makes LISA analysis structurally different. Where it reports a
derivation, the primary reference is cited in the file.

Sections used:

| Section | Content | Knowledge file |
|---|---|---|
| 3.1, Eq. (5) | likelihood, data representation, LISA versus LVK | `lisa_analysis_regime.md` |
| 3.2, Eqs. (1), (2) | the three error channels, mismatch criteria | `waveform_accuracy_requirements.md` |
| 3.2.1, Eq. (6) | fitting factor, range, rate, semi-coherent searches | `fitting_factor_and_detection_rate.md` |
| 3.2.2 | `1/SNR^2` and `1/(N_s SNR^2)`, the MBHB and SOBHB examples | `waveform_accuracy_requirements.md` |
| 3.2.3 | contamination from imperfectly subtracted loud sources | `waveform_accuracy_requirements.md` |
| 4 introduction, Fig. 2 | NR, PN, PM, GSF, EOB, Phenom and their domains | `modelling_approach_domains.md` |

## `BD`, `RB`, `RIE`: the effective-one-body sources

Buonanno, A. and Damour, T. (1999). "Effective one-body approach to general
relativistic two-body dynamics." *Phys. Rev. D* **59**, 084006.
arXiv:gr-qc/9811091. **Open access.** The founding paper: Secs. IV and V,
Eqs. (4.1), (4.22)-(4.26), (5.5), (5.6). Used for
`effective_one_body_foundations.md`.

Ramos-Buades, A. et al. (2023). "SEOBNRv5PHM." arXiv:2303.18046. **Open access.**
Calibration content, the 1543-waveform validation, and the model comparison.

Riemenschneider, G. et al. (2021). "TEOBResumS: assessment of consistent
next-to-quasicircular corrections and post-adiabatic approximation." 
arXiv:2104.07533. **Open access.** NQC corrections, the post-adiabatic solver, and
the 611-simulation comparison.

Both model papers are used for `eob_waveform_models.md`. Their numbers are tied to
the NR catalogues, mass ranges and detector noise of their time and will date; the
structural content will not.

## A note on Eq. (1)

The text extraction of this paper renders the radical in `SNR = sqrt(<h|h>)` as a
stray character, which makes Eq. (1) appear to read `SNR = <h|h>`. **It does not.**
The typeset equation is correct. Recorded here because the same class of extraction
artifact produced two genuine findings elsewhere in this repository, and it is worth
distinguishing an artifact from an error.

## Derived here, not taken from the source

The conversion between a cumulative phase error and a mismatch,

```
1 - M = (delta_phi)^2 / 24        for a linear dephasing across a segment
```

is derived and verified in `scripts/check_accuracy_requirements.py`. `LWG` draws
Fig. 2 in phase error and states its requirements in mismatch, without connecting
the two. The relation is what makes the figure and the requirements commensurable.

## Cross-layer results

The comparison between the MBHB accuracy requirement and the measurable mismatch
floor combines `LWG` Sec. 3.2.2 with the discrete time-grid floor established in
`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md`, the time-grid floor. Neither source states the
consequence; it follows from putting them side by side, and it is checked.

## `TV`

Tiglio, M. and Villanueva, A. (2021). "Reduced Order and Surrogate Models for
Gravitational Waves." *Living Reviews in Relativity* **25**, 2. arXiv:2101.11608v1.
**Open access.** 93 pages.

| Section | Content | Knowledge file |
|---|---|---|
| 7, 8, Eq. (60), Alg. 1 | Kolmogorov `n`-width, the greedy algorithm | `reduced_basis_and_the_greedy_algorithm.md` |
| 9, 10, Eqs. (91), (92) | interpolation, EIM nodes, Lebesgue constants | `empirical_interpolation_and_reduced_order_quadrature.md` |
| 11, 13, 14 | surrogates, reduced order quadratures, the `L/n` speedup | `empirical_interpolation_and_reduced_order_quadrature.md` |

**Only a fraction of the review is used.** Not used: PCA and POD (Secs. 4, 5),
spectral expansions (Sec. 6), the catalogue of specific surrogate models (Sec. 12),
the `LALInference` implementation (Sec. 14.2), compressed likelihoods, and the
conditioning, scalability and parallelization discussions.

### Results derived here rather than taken from `TV`

- **The greedy algorithm implemented and its convergence measured.** `TV` states
  exponential convergence; `scripts/check_reduced_order.py` runs the algorithm on a
  parametrized family, reaches `1.5e-7` in twelve elements, and shows a log-linear fit
  beats a log-log one, so the decay is exponential rather than power-law.
- **A random basis of the same size is far worse.** `TV` remarks that random sampling
  converges sublinearly; the comparison at fixed basis size is made here.
- **The spectral advantage has a crossover.** At very small `n` the power law is the
  smaller of the two. `TV` does not mention it, and it matters: a two- or
  three-element basis cannot diagnose the decay class.
- **Runge's phenomenon demonstrated.** Equispaced polynomial interpolation of
  `1/(1+25x^2)` gets *worse* with more nodes while Chebyshev gets better, which is the
  concrete content of the Lebesgue constants of Eqs. (91), (92).

### What is not quoted

**No accuracy claims for any specific surrogate model.** `TV` Sec. 12 catalogues them
and reports speedups; those numbers move with each model release. The `L/n` speedup is
an operation count and does not.

## `BMPP`

Buonanno, A., Mogull, G., Patil, R. and Pompili, L. (2024). "Post-Minkowskian Theory
Meets the Spinning Effective-One-Body Approach for Bound-Orbit Waveforms."
arXiv:2405.19181v2. **Open access.** A five-page letter with supplemental material.

| Content | Knowledge file |
|---|---|
| the scattering-angle matching, the 5PM potentials, the NR comparison | `post_minkowskian_eob_waveforms.md` |

### What is quoted and what is not

**The `441` simulations and the qualitative comparison are quoted**; no mismatch
number is. `BMPP`'s own wording is a median "somewhat lower" than a similarly
calibrated `SEOBNRv5`, and the check asserts what that does and does not mean: a
lower median leaves a large minority of individual cases worse, **[verified]** over
many realizations. **Which model has the single worst case is sampling noise at this
sample size and is deliberately not asserted.**

The explicit potential coefficients live in an ancillary Mathematica file and are not
reproduced.

## The modern effective-one-body literature

Fourteen papers, all open access, covering the `SEOBNRv5` and `TEOBResumS-Dali`
generations and the directions they are being extended in. Attribution is per claim in
each file's `Source` section.

| Tag | Reference | Knowledge file |
|---|---|---|
| `PBEK` | Pompili, Buonanno, Estellés, Khalil *et al.* (2026), arXiv:2303.18039v2, `SEOBNRv5HM` | `seobnrv5_construction.md` |
| `KBE` | Khalil, Buonanno, Estellés *et al.* (2023), arXiv:2303.18143v2, precessing dynamics | `seobnrv5_construction.md` |
| `vdM` | van de Meent, Buonanno *et al.* (2026), arXiv:2303.18026v2, 2GSF fluxes | `self_force_information_in_eob.md` |
| `LBvdM` | Leather, Buonanno & van de Meent (2025), arXiv:2505.11242v2, `SEOBNR-GSF` | `self_force_information_in_eob.md` |
| `AGNB` | Albertini, Gamba, Nagar & Bernuzzi (2024), arXiv:2310.13578v2, EMRI consistency | `self_force_information_in_eob.md` |
| `ANML` | Albertini, Nagar, Mathews & Lukes-Gerakopoulos (2024), arXiv:2406.04108v1, spinning secondary | `self_force_information_in_eob.md` |
| `NBFvdMK` | Nishimura, Buonanno, Faggioli, van de Meent & Khanna (2026), arXiv:2603.05601v1, `SEOB-TML` | `self_force_information_in_eob.md` |
| `NCG` | Nagar, Chiaramello, Gamba *et al.* (2025), arXiv:2407.04762v2, log resummations | `resummation_and_the_logarithm_trap.md` |
| `EBEFP` | Estellés, Buonanno, Enficiaud, Foo & Pompili (2026), arXiv:2506.19911v2, asymmetric modes | `equatorial_asymmetry_and_the_recoil.md` |
| `A25` | Albanesi (2025), arXiv:2411.04024v2, real modes and null memory | `equatorial_asymmetry_and_the_recoil.md` |
| `AGB` | Albanesi, Gamba, Bernuzzi *et al.* (2025), arXiv:2503.14580v1, `TEOBResumS-Dali` | `eccentric_eob_and_generic_orbits.md` |
| `FvdMB` | Faggioli, van de Meent, Buonanno *et al.* (2025), arXiv:2405.19006v2, eccentric radiation reaction | `eccentric_eob_and_generic_orbits.md` |
| `JPB` | Julié, Pompili & Buonanno (2024), arXiv:2406.13654v1, Einstein-scalar-Gauss-Bonnet | `eob_beyond_general_relativity.md` |
| `BMPP` | Buonanno *et al.* (2024), arXiv:2405.19181, `SEOBNR-PM` | `post_minkowskian_eob_waveforms.md` |

**One of the fifteen supplied papers is not used as a source here.** `SEOBNRv5PHM`
itself (Ramos-Buades *et al.*) was already the anchor of `eob_waveform_models.md`.

**arXiv:2508.20418 (`SEBOB`) has since been written up.** It was originally recorded here
as producing no derivable statement. That judgement was made without the Backwards One
Body literature it builds on; with that literature in hand, `SEBOB` is covered by
`bob_validation_and_the_superkick_disagreement.md`, and the `C^2` continuity it achieves
by construction is a concrete gain against the `C^1` matching of
`phenomenological_construction.md`.

## Derived here, not taken from the modern EOB sources

**None of the following appears in any of them.** Each is built from definitions, from
symbolic algebra, or by requiring two of a paper's own numbers to be compared:

| Result | Where |
|---|---|
| **the frozen-log Pade is rational in `log u` beyond the input order** | `check_resummation.py` |
| both resummations agree exactly at the input order, so the error is invisible there | `check_resummation.py` |
| the fix is worth `6.4` in usable volume | `check_resummation.py` |
| **the mode-symmetry relation forces the out-of-plane recoil to vanish identically** | `check_modes.py` |
| the flux is symmetric about the equator, which is the mechanism | `check_modes.py` |
| the recoil responds linearly to the asymmetry, over three decades | `check_modes.py` |
| **higher modes, not the quadrupole, set the strict-threshold performance** | `check_seobnrv5.py` |
| `5 %` to `49 %` is `1.9` in failure rate, not `9.8` | `check_seobnrv5.py` |
| a `5 %` eccentric flux error is `50` to `162` times the circular mismatch | `check_eccentric.py` |
| **the ringdown is unit gain in the remnant mass and `0.56` in the spin** | `check_beyond_gr.py` |

## A note on `NCG`'s result

`NCG` identify the frozen-logarithm problem, implement the split resummation, and
measure what it buys. **They do not exhibit the spurious powers**, which is done here on
a toy series with the same structure as the 5PN potentials. The demonstration
establishes the mechanism, not the size of the effect in `TEOBResumS`; the size is
`NCG`'s measurement. The trap is general to any Pade, Chebyshev or continued-fraction
resummation of a series containing logarithms, and is not an EOB-specific problem.

## The phenomenological waveform literature

Twenty papers, all open access, covering the `IMRPhenomX` and `IMRPhenomT` families and
their precessing, eccentric and tidal extensions. Attribution is per claim in each file's
`Source` section.

| Tag | Reference | Knowledge file |
|---|---|---|
| `PHF` | Pratten, Husa, Estellés *et al.* (2020), arXiv:2001.11412v1, `IMRPhenomXAS` | `phenomenological_construction.md` |
| `GCH` | García-Quirós, Colleoni, Husa *et al.* (2020), arXiv:2001.10914v2, `IMRPhenomXHM` | `phenomenological_construction.md`, `ringdown_mode_mixing.md` |
| `LKF` | London, Khan, Fauchon-Jones *et al.* (2018), arXiv:1708.00404, `PhenomHM` | `phenomenological_construction.md` |
| `GHMB` | García-Quirós, Husa, Mateu-Lucena & Borchers (2020), arXiv:2001.10897v1, adapted grids | `multibanding_and_the_phase_curvature.md` |
| `PGC` | Pratten, García-Quirós, Colleoni *et al.* (2021), arXiv:2004.06503v2, `IMRPhenomXPHM` | `twisting_up_and_its_limits.md` |
| `EBH` | Estellés, Ramos-Buades, Husa *et al.* (2020), arXiv:2004.08302v2, `IMRPhenomTP` | `stationary_phase_and_the_time_domain_families.md` |
| `EHC` | Estellés, Husa, Colleoni *et al.* (2020), arXiv:2012.11923v1, `IMRPhenomTHM` | `stationary_phase_and_the_time_domain_families.md`, `ringdown_mode_mixing.md` |
| `ECG` | Estellés, Colleoni, García-Quirós *et al.* (2021), arXiv:2105.05872v2, `IMRPhenomTPHM` | `stationary_phase_and_the_time_domain_families.md` |
| `HLT` | Hamilton, London, Thompson *et al.* (2021), arXiv:2107.08876v1, `PhenomPNR` | `twisting_up_and_its_limits.md` |
| `YRV` | Yu, Roulet, Venumadhav, Zackay & Zaldarriaga (2023), arXiv:2306.08774v2, `IMRPhenomXODE` | `twisting_up_and_its_limits.md` |
| `THL` | Thompson, Hamilton, London *et al.* (2023), arXiv:2312.10025v1, `PhenomXO4a` | `twisting_up_and_its_limits.md` |
| `CRG` | Colleoni, Ramis Vidal, García-Quirós *et al.* (2024), arXiv:2412.16721v1, `XPHM-SpinTaylor` | `twisting_up_and_its_limits.md` |
| `HCT` | Hamilton, Colleoni, Thompson *et al.* (2025), arXiv:2507.02604v1, `PhenomXPNR` | `twisting_up_and_its_limits.md` |
| `KCH` | Khan, Chatziioannou, Hannam & Ohme (2018), arXiv:1809.10113v1, `IMRPhenomPv3` | `twisting_up_and_its_limits.md` |
| `PRB` | Planas, Ramos-Buades, García-Quirós *et al.* (2025), arXiv:2503.13062v1, `IMRPhenomTEHM` | `eccentric_phenom_models.md` |
| `PRG` | Ramos-Buades, Henry & Haney (2026), arXiv:2601.03340v2, `IMRPhenomXE` | `eccentric_phenom_models.md` |
| `RHB` | Rosselló-Sastre, Husa & Bera (2024), arXiv:2405.17302v2, the `(2,0)` mode | `ringdown_mode_mixing.md` |
| `ADB` | Abac, Dietrich, Buonanno *et al.* (2024), arXiv:2311.07456v2, `NRTidalv3` | `tidal_phase_and_the_love_number.md` |
| `CRJ` | Colleoni, Ramis Vidal, Johnson-McDaniel *et al.* (2025), arXiv:2311.15978v2 | `tidal_phase_and_the_love_number.md`, `multibanding_and_the_phase_curvature.md` |
| `ARC` | Abac, Ramis Vidal, Colleoni *et al.* (2025), arXiv:2507.15426v1, multipolar `NRTidalv3` | `tidal_phase_and_the_love_number.md` |

## Derived here, not taken from the phenomenological sources

**None of the following appears in any of them.** Each is built from the algebra of the
rotation, from `qnm` coefficients, from an interpolation-error integral, or by running
`lalsimulation`:

| Result | Where |
|---|---|
| **the Wigner rotation is block diagonal in `ell` and unitary within each block** | `check_twisting.py` |
| a quadrupole co-precessing model cannot produce inertial `ell = 3` | `check_twisting.py` |
| **`32 %` of a co-precessing `(2,2)`'s power lands in the inertial `(2,1)`** | `check_twisting.py` |
| the rotation breaks the symmetry relation in the inertial frame but not the co-precessing one | `check_twisting.py` |
| mixing is exactly zero at zero remnant spin, and only same-`m` modes mix | `check_mixing.py` |
| **contamination equals signal in the `(3,2)` channel at `A22/A32 = 14.4`** | `check_mixing.py` |
| every measured configuration sits `1.5` to `3.4` times above that | `check_mixing.py` |
| **the adapted grid thins as `f^(11/6)`, giving a speedup of `48`** | `check_phenom.py` |
| the point count goes as `f_low^(-5/6)`, so extending downward is sub-proportional | `check_phenom.py` |
| the interpolation error is `1e-8` in mismatch and never limiting | `check_phenom.py` |
| **`eps = 0.1` at `1156 Hz` for a binary neutron star and `23 Hz` at `Mc = 60`** | `check_phenom.py` |
| C1 matching consumes `2(N-1)` coefficients | `check_phenom.py` |
| the eccentricity series buys a factor of six per order at `e = 0.4` | `check_phenom.py` |
| **`(39/2) Lambda ~ 7800` is what makes a 5PN term measurable** | `check_tidal.py` |
| `0.92` radians of accumulated tidal phase for `Lambda = 400` | `check_tidal.py` |

## Two software facts established by running, not reading

**`IMRPhenomTHM` does not provide the `(3,2)` mode.** `EHC` discuss mode mixing for it;
`SimInspiralChooseTDModes` in `lalsimulation` 6.2.0 returns `(2,2)`, `(2,1)`, `(3,3)`,
`(4,4)`, `(5,5)` and their conjugates, and no `(3,2)` **[verified]**. Given the
contamination result above that is a defensible choice, and it means the two Phenom
families differ in physics content and not only in domain.

**`lalsimulation` carries a separate multibanding routine for the mixing case**,
`SimIMRPhenomXHMMultiBandOneModeMixing` beside `SimIMRPhenomXHMMultiBandOneMode`
**[verified]**. Two spheroidal contributions means two Lorentzians, so two regions of
high phase curvature, which a single-mode adapted grid does not anticipate.

## The surrogate literature

Twenty-one papers, all open access. Attribution is per claim in each file's `Source`
section. Several are by the repository's author; they are read and cited on the same
terms as everything else here, and the derived-results table below applies to them
identically.

| Tag | Reference | Knowledge file |
|---|---|---|
| `FGH` | Field, Galley, Hesthaven, Kaye & Tiglio (2014), arXiv:1308.3565v2, the method | method files, below |
| `BFG` | Blackman, Field, Galley *et al.* (2015), arXiv:1502.07758, first NR surrogate | `surrogates_and_the_numerical_relativity_error_floor.md` |
| `BFS` | Blackman, Field, Scheel *et al.* (2017), arXiv:1701.00550v2, `NRSur4d2s` | `the_dimensionality_wall_in_surrogate_training.md` |
| `BFS` | Blackman, Field, Scheel *et al.* (2018), arXiv:1705.07089v3, `NRSur7dq2` | `the_dimensionality_wall_in_surrogate_training.md` |
| `VGS` | Varma, Gerosa, Stein, Hébert & Zhang (2019), arXiv:1809.09125v2, `surfinBH` | `remnant_surrogates.md` |
| `VFS` | Varma, Field, Scheel *et al.* (2019), arXiv:1812.07865v3, `NRHybSur3dq8` | `hybridisation_and_the_length_of_a_simulation.md` |
| `VFS` | Varma, Field, Scheel *et al.* (2019), arXiv:1905.09300v3, `NRSur7dq4` | `surrogates_and_the_numerical_relativity_error_floor.md`, `the_dimensionality_wall_in_surrogate_training.md` |
| `RFK` | Rifat, Field, Khanna & Varma (2020), arXiv:1910.10473v2, `EMRISur1dq1e4` | `perturbation_theory_calibrated_to_numerical_relativity.md` |
| `IVL` | Islam, Varma, Lodman *et al.* (2021), arXiv:2101.11798v2, `NRSur2dq1Ecc` | `eccentric_surrogates_and_the_radial_phase.md` |
| `GPF` | Gadre, Pürrer, Field, Ossokine & Varma (2024), arXiv:2203.00381v2, EOB surrogate | `surrogates_and_the_numerical_relativity_error_floor.md` |
| `IFH` | Islam, Field, Hughes *et al.* (2022), arXiv:2204.01972, `BHPTNRSur1dq1e4` | `perturbation_theory_calibrated_to_numerical_relativity.md` |
| `YMV` | Yoo, Mitman, Varma *et al.* (2023), arXiv:2306.03148v2, `NRHybSur3dq8_CCE` | `hybridisation_and_the_length_of_a_simulation.md` |
| `BGV` | Boschini, Gerosa, Varma *et al.* (2023), arXiv:2307.03435v2, EMRI remnant | `remnant_surrogates.md` |
| `RBI` | Rink, Bachhar, Islam *et al.* (2026), arXiv:2407.18319v2, `BHPTNRSur2dq1e3` | `perturbation_theory_calibrated_to_numerical_relativity.md` |
| `MZS` | Magaña Zertuche, Stein, Mitman *et al.* (2024), arXiv:2408.05300v1, `NRSur3dq8_RD` | recorded, not used |
| `TCV` | Thomas, Chatziioannou, Varma & Field (2025), arXiv:2501.16462v2, NN remnant | `the_dimensionality_wall_in_surrogate_training.md`, `remnant_surrogates.md` |
| `DMS` | Da Re, Mitman, Stein *et al.* (2025), arXiv:2503.09569v1, BMS transformation | `remnant_surrogates.md` |
| `FVB` | Field, Varma, Blackman *et al.* (2025), arXiv:2504.08839, `gwsurrogate` | software map, below |
| `NRF` | Nee, Ravichandran, Field, Islam *et al.* (2025), arXiv:2510.00106v2, `NRSurE` | `eccentric_surrogates_and_the_radial_phase.md` |
| `IRN` | Islam, Ravichandran, Nee *et al.* (2026), arXiv:2604.17868v1, eccentric higher modes | `eccentric_surrogates_and_the_radial_phase.md` |
| `RNM` | Ravichandran, Nee, Mitman *et al.* (2026), arXiv:2605.00124v2, eccentric remnant | `eccentric_surrogates_and_the_radial_phase.md` |

**Three of the twenty-one are recorded rather than written up.** `FGH` is the founding
methodology paper and its content is already covered by
`reduced_basis_and_the_greedy_algorithm.md` and
`empirical_interpolation_and_reduced_order_quadrature.md` from Tiglio & Villanueva.
`FVB` is the `gwsurrogate` software paper, and the package has a code map in
`skills/software/gwsurrogate`. `MZS`'s ringdown surrogate `NRSur3dq8_RD` is a real result that
produced no statement this repository could derive rather than restate; the ringdown
physics it models is in `skills/knowledge/04_black_holes/`.

## Derived here, not taken from the surrogate sources

**None of the following appears in any of them**, and each is computed from the sources'
own stated training-set sizes, parameter ranges and accuracies, or from a comparison
across layers:

| Result | Where |
|---|---|
| **the best surrogates straddle layer 10's simulation truncation error** | `check_surrogates.py` |
| **their quoted accuracy is below layer 07's default `match` floor by `85` times** | `check_surrogates.py` |
| `1528` simulations in seven dimensions is `2.85` points per dimension | `check_surrogates.py` |
| **matching the 3-dimensional density in seven would take `50864` simulations** | `check_surrogates.py` |
| greedy selection turns `2^7` into `2.05` along one extended dimension | `check_surrogates.py` |
| **twenty orbits reaches the `20 Hz` band only above `51 M_sun`** | `check_surrogates.py` |
| **at `2.25 M_sun`, numerical relativity supplies `0.55 %` of the orbits** | `check_surrogates.py` |
| the eccentric reparameterisation bought `50` times, with no new simulations | `check_surrogates.py` |
| the remnant gain is the gap layer 10 records between simulations and fits | `check_surrogates.py` |
| **the fitted `beta` is `m1/M`, a change of mass unit** | `check_bhpt_scaling.py` |
| at `q = 2.5` the symmetric mass ratio is `82 %` of its maximum | `check_bhpt_scaling.py` |

## On the `beta` identification

`IFH` Fig. 6 plots the fitted `beta` against a comparison curve labelled `1/(1 + 1/q)`,
so the comparison is theirs. **What is derived here is that this curve is `m1/M`, and
therefore that the dominant part of the calibration is a change of unit from the primary
mass that point-particle perturbation theory works in to the total mass that governs the
dynamics.** The sources describe the resulting agreement as "surprising" and do not
account for it. The identification is not claimed to be exact: the sources supply fitted
coefficients, and the statement here is that the curve they plot alongside is the unit
conversion.

## The Backwards One Body literature

Six papers, all open access. BOB is the fourth modelling approach in this layer and the
only one that fits no parameter to numerical relativity for the merger-ringdown.

| Tag | Reference | Knowledge file |
|---|---|---|
| `McW` | McWilliams (2019), *PRL* **122**, 191102, arXiv:1810.00040v2, the founding paper | `backwards_one_body.md` |
| `MZS` | Ma, S. *et al.* (2021), arXiv:2107.04890, superkick systems | `bob_validation_and_the_superkick_disagreement.md` |
| `BB` | Buskirk & Babiuc-Hamilton (2022), arXiv:2205.14742, BOB against IRS | `bob_validation_and_the_superkick_disagreement.md` |
| `MME` | Mahesh, McWilliams & Etienne (2025), arXiv:2508.20418v2, `SEBOB` | `bob_validation_and_the_superkick_disagreement.md` |
| `KBM` | Kankani, A. *et al.* (2025), arXiv:2510.25012, systematic validation, `gwBOB` | `bob_validation_and_the_superkick_disagreement.md` |
| `KBM` | Kankani, A. *et al.* (2026), arXiv:2603.15474, the direct wave | `the_direct_wave_and_what_bob_explains.md` |

## Derived here, not taken from the BOB sources

| Result | Where |
|---|---|
| **`psi_4 ~ sech` integrates to `Omega^4 = C + k tanh`**, which is `McW` Eq. (7) | `check_bob.py` |
| **assigning the `sech` to the news gives `Omega^2` instead** | `check_bob.py` |
| the two transport laws differ by exactly two in decay rate | `check_bob.py` |
| **`omega_I` converges to `lambda/2`, so BOB's `gamma` is the damping rate** | `check_bob.py` |
| the wrong exponent gives a `20.8 M` ringdown instead of `10.4 M` | `check_bob.py` |
| the `sech` approaches the fundamental mode at late times | `check_bob.py` |

## A disagreement recorded and not adjudicated

`MZS` (2021) conclude that BOB "in its present form" fails for the current quadrupole of
superkick binaries. `KBM` (2025) conclude the opposite and state that the earlier study
"was not actually implementing BOB as it has been defined."

**This repository has not checked either claim.** What it can contribute is where two
implementations can differ while both being called BOB: the transport exponent, worth a
factor of two in damping time **[verified]**, and which waveform quantity carries the
`sech`, which changes the frequency formula's exponent **[verified]**. Those are candidate
explanations offered by `backwards_one_body.md`, not `KBM`'s argument, which is in their
Sec. VI and should be read directly.

## Still needed

- **Per-source accuracy requirements.** `LWG` deliberately does not set them,
  stating that norms "need to be established" and that requirements must be
  assessed per science goal. Nothing in this layer should be read as a requirement.
- **The state of each modelling approach except EOB.** `LWG` Secs. 4.1 through 4.6
  review NR, PN/PM, GSF, quasi-normal modes, EOB and Phenom. EOB is now covered in
  `effective_one_body_foundations.md` and `eob_waveform_models.md`; NR, PN/PM, GSF
  and Phenom are not.
- **The EOB dynamics beyond the founding construction**: the resummed radial
  potential at high PN order, the factorized waveform and flux, and the ringdown
  attachment. Those are in the underlying model papers, not in either source here.
- ~~**Quasi-normal modes and the post-merger regime.**~~ **Written.** `LWG`
  Sec. 4.4 hands this to the QNM literature; it is now
  `skills/knowledge/04_black_holes/` (7 files), anchored on Berti, Cardoso & Starinets
  (2009).
- **Hardware accelerators**, `LWG` Sec. 5. The surrogate and reduced-order-model half
  of that entry is now covered by `reduced_basis_and_the_greedy_algorithm.md` and
  `empirical_interpolation_and_reduced_order_quadrature.md`.
- **The parametric fits inside a surrogate.** Steps 1 and 2 of surrogate construction
  carry error bounds; the regression across parameter space that supplies the
  coefficients does not, and `TV` is least prescriptive there.
- **High-dimensional surrogates.** `TV` closes on the curse of dimensionality as an
  open problem.
- **Beyond-GR and cosmic string modelling**, `LWG` Sec. 6.
- **LISA source classes and their parameter ranges**, `LWG` Sec. 2.
- **The LISA response and time-delay interferometry**, which `LWG` does not cover
  and which layer 06 will need.

- **Spinning second-order self-force fluxes.** Every self-force result in this layer is
  non-spinning, and that gap propagates into every model informed by them.
- **Merger-ringdown attachment.** `SEBOB` (arXiv:2508.20418) and `SEOB-TML`
  (arXiv:2603.05601) both replace the standard next-to-quasicircular plus ringdown
  construction, and neither the standard one nor its alternatives is written up here.
- **Numerical relativity in a beyond-GR theory.** `JPB` marginalize over merger
  morphology with nuisance parameters precisely because no simulations exist to
  calibrate against, and that is the limiting factor on every theory-specific bound.
- **The eccentric parameter space.** Eccentricity plus anomaly adds two dimensions, and
  `1395` simulations spread across black holes, neutron stars, eccentricity, precession
  and scattering is thin per corner.
- **Asymmetric modes beyond `l = m <= 4`.** `EBEFP` model the asymmetry only there, so
  it remains structurally absent elsewhere.

- **The accuracy of the co-precessing-frame approximation.** Twisting up assumes the
  co-precessing waveform resembles an aligned-spin one, and that assumption has no small
  parameter attached. None of the twenty papers quantifies it directly.
- **Demixing the `(3,2)` channel.** The contamination is quantified here; recovering a
  clean `(3,2)` frequency for spectroscopy would need the inverse transformation, which
  no source used here performs.
- **Overtone mixing.** All the coefficients here are for the fundamental.
- **Eccentricity combined with precession.** Both Phenom eccentric models are
  aligned-spin, as is the effective-one-body side.
- **The systematic-error budget of bolt-on extensions.** Tidal, eccentric and precessing
  sectors are each attached to an aligned-spin quasi-circular core, and no source
  quantifies the error of the composition rather than of the parts.

- **The hybridisation error, quantified separately.** No source separates it from the
  surrogate's interpolation error, and at low mass it is the dominant term because the
  numerical-relativity fraction is under a percent.
- **A surrogate that is both eccentric and precessing.** Nine dimensions against a
  demonstrated wall at seven.
- **Whether the radial-phase parameterisation helps the analytic families.** It bought a
  factor of fifty on the surrogate side, and the eccentric effective-one-body and
  phenomenological models hit their wall for a reason that may be partly the same.
- **A derivation of why a two-parameter rescaling suffices** to carry perturbation theory
  to `q = 2.5`. The unit change accounts for the shared parameter; the per-mode amplitude
  factors are interpreted but not derived.
- **Ringdown surrogates.** `NRSur3dq8_RD` is recorded and not written up.

- **The superkick disagreement, resolved.** Two papers contradict each other about
  whether BOB models the current quadrupole, and settling it requires running both
  implementations, which this repository has not done.
- **BOB for precessing and eccentric systems.** Every BOB paper here is quasi-circular
  and, except for the superkick slice, non-precessing.
- **How a remnant-property error propagates into a BOB waveform.** BOB takes the remnant
  mass and spin as inputs and supplies neither, so it inherits the errors of
  `skills/knowledge/04_black_holes/final_mass_and_spin.md` or `remnant_surrogates.md`, and no
  source quantifies that propagation.
- **The direct wave's contribution to ringdown-test systematics.** It is a non-modal
  component whose frequency tracks a source property, and
  `skills/knowledge/09_tests_of_general_relativity/` depends on separating source from remnant.
