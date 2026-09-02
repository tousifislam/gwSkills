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
`knowledge/07_detection_and_inference/mismatch_in_practice.md`, the time-grid floor. Neither source states the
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

**Two of the fifteen supplied papers are not used as sources.** `SEOBNRv5PHM` itself
(Ramos-Buades *et al.*) was already the anchor of `eob_waveform_models.md`, and
arXiv:2508.20418 (`SEBOB`, Mahesh, McWilliams & Etienne) reports accuracies comparable
to `SEOBNRv5HM` by a different merger-ringdown construction; it is a real result but
produced no statement this repository could derive rather than restate, and is recorded
here rather than written up.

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
  `knowledge/04_black_holes/` (7 files), anchored on Berti, Cardoso & Starinets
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
