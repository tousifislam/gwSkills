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
