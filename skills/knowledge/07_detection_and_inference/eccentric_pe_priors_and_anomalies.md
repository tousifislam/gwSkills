---
id: eccentric-pe-priors-and-anomalies
title: An eccentricity Bayes factor is set as much by the prior's lower edge as by the data
layer: 07_detection_and_inference
version: 0.1.0
maturity: provisional
primary_source: arXiv:2504.15833; arXiv:2404.14286; arXiv:2206.14695; arXiv:2309.15528
source_equations: ["2.4", "2.5", "2.6", "2.7"]
requires:
  - pe-priors-lvk-and-ias
  - eccentricity-evolution
  - quasi-keplerian-eccentricities
  - eccentric-eob-and-generic-orbits
  - eccentric-phenom-models
used_by: []
checks:
  - scripts/check_eccentric_priors.py
---

## Purpose

An eccentric analysis adds two parameters to the quasi-circular set: an eccentricity and an
angle that says where on the orbit the binary is at the reference point. Each has a prior,
a reference frequency and a convention that differ between waveform families and papers.
For an eccentric signal and a log-uniform prior, the eccentricity Bayes factor scales as
`1/ln(e_max/e_min)`, so the prior's lower edge moves it by a factor `0.66` between `1e-4` and `1e-6`.

## The two added parameters

**Eccentricity**, always at a reference frequency, and in one of several definitions:

- **Model's internal eccentricity.** SEOBNRv4EHM and SEOBNRv5EHM use a Keplerian
  (relativistic) parametrisation. TEOBResumS uses its own initial-data eccentricity.
  IMRPhenomTEHM offers post-Newtonian or effective-one-body gauges (`Planas` Sec. II A).
- **Waveform eccentricity `e_GW`.** It is built from the (2,2) frequency at pericentres and
  apocentres, `Planas` Eqs. (2.4) to (2.6) and `Gupte` Eqs. (3.3) to (3.5), and implemented in
  `gw_eccentricity`. Only this one can be compared between models.
  `Gupte` Sec. III quotes it at a dimensionless reference frequency `M_det f_ref` with
  `f_ref = 10 Hz`, so the quoted value does not depend on redshift.
- **Model definitions disagree.** For the same empirical eccentricity, TEOBResumS needs a value
  20 to 50 percent smaller than SEOBNRE (Knee et al. 2022, arXiv:2207.14346, abstract).

**The orbital angle** comes in four versions:

| angle | models | convention |
|---|---|---|
| relativistic anomaly `zeta` | SEOBNRv4EHM, SEOBNRv5EHM | radial phase in the Keplerian parametrisation; pyseobnr default `0`, periastron |
| mean anomaly `l` | IMRPhenomTEHM; `e_GW` companion `l_GW`, `Planas` Eq. (2.7) | fraction of the radial period since the last periastron |
| true-anomaly `anomaly` | TEOBResumS-Dalí | C default `Pi`, apastron; the starting frequency can be periastron, average, apastron or orbit-averaged (`ecc_freq`, default orbit-averaged) |
| argument of periapsis `omega` | SEOBNRE, TEOBResumS studies | orientation of the ellipse; resolvable only for loud events (Clarke et al. 2022) |

## Code conventions that change the answer

**pyseobnr 0.3.6, SEOBNRv5EHM:**

- **Reference frequency.** `f_ref` must equal `f22_start`; anything else raises
  `ValueError`. The eccentricity and anomaly are therefore defined at the waveform's
  starting frequency, so changing the start changes the meaning of the parameter.
- **Initial frequency.** `EccIC = 1` by default, so the starting frequency is the
  orbit-averaged orbital frequency (`EccIC = 0` is instantaneous).
- **Range.** `eccentricity` is accepted in `[0, 1)`, and `rel_anomaly` defaults to periastron.

**TEOBResumS** (`C/src/TEOBResumSPars.c`, commit `758342d`):

- **Defaults.** The C defaults are `anomaly = Pi` and `ecc_freq` orbit-averaged, but the
  shipped Python example sets `ecc_freq = 2`, apastron.
- **Initial conditions.** The initial-data scheme `ecc_ics` defaults to one "with anomaly".

## What the analyses used

| analysis | model | eccentricity prior | angle prior | reference |
|---|---|---|---|---|
| Romero-Shaw et al. 2022, GWTC-3, arXiv:2206.14695 | SEOBNRE by reweighting | log-uniform `1e-4 <= e10 <= 0.2` | not sampled | 10 Hz |
| Knee et al. 2022, arXiv:2207.14346 | TEOBResumS | log-uniform `1e-4 <= e10 <= 0.3` | not sampled | 10 Hz |
| Ramos-Buades et al. 2023, arXiv:2309.15528 | SEOBNRv4EHM | uniform `e0 in [0, 0.3]`, `[0, 0.5]` where it rails | uniform `zeta0 in [0, 2 pi]` | starting frequency, 10 or 20 Hz |
| Gupte et al. 2025, arXiv:2404.14286 | SEOBNRv4EHM with DINGO | uniform `e10 in [0, 0.5]`; log-uniform `[1e-4, 0.5]` for comparison | uniform `zeta10 in [0, 2 pi]` | 10 Hz, reported as `e_GW` at `M_det f_ref` |
| Planas et al. 2025, arXiv:2504.15833 | IMRPhenomTEHM | uniform `e10 in [0, 0.5]` and log-uniform `[1e-4, 0.5]`, both | uniform `l10 in [0, 2 pi]` | 10 Hz, reported as `e_GW` |

**Quasi-circular parameters in these analyses:**

- **Masses.** Uniform in component masses throughout.
- **Spins.**
  - Romero-Shaw 2022: aligned, capped at the SEOBNRE limit `±0.6`.
  - Gupte: isotropic, `|chi| < 0.9`.
  - Ramos-Buades and Planas: aligned projections of isotropic spins.
- **Distance.** Planas and Ramos-Buades use `∝ d_L^2`; Romero-Shaw 2022 uses uniform in the
  source frame.

The upper bound is a model limit. Romero-Shaw's `0.2` and Gupte's `0.5`
are where the waveform models stop being trusted, and posteriors rail against them for
GW190521 and GW200208_22 (`Gupte` Sec. IV; Planas extends one bound to `0.65`).

The two priors are chosen for stated reasons:

- **Log-uniform** expresses ignorance of the order of magnitude and matches the expectation
  that most binaries are nearly circular (`Planas` Sec. II D).
- **Uniform** avoids choosing a lower bound, which "can strongly affect Bayes factors"
  (`Gupte` Sec. IV A). It also allows later importance sampling to other priors, which a
  light-tailed log-uniform prior does not, and puts astrophysical expectations into the prior
  odds rather than the prior.

## What the choices do

Most of a log-uniform prior sits below `e10 = 0.05`, where current detectors do not
resolve eccentricity:

| prior | mass below 0.05 |
|---|---|
| uniform `[0, 0.5]` | 0.100 |
| log-uniform `[1e-4, 0.5]` | 0.730 |
| log-uniform `[1e-6, 0.5]` | 0.825 |

The Bayes factor for eccentricity therefore depends on the prior and its lower edge.
By direct integration with two model likelihoods:

| signal | uniform `[0, 0.5]` | log-uniform, `e_min = 1e-4` | log-uniform, `e_min = 1e-6` |
|---|---|---|---|
| eccentric, likelihood peaked at `e10 = 0.2` | 150 | 45.8 | 30.1 |
| circular, likelihood flat below `0.02` | 0.090 | 0.713 | 0.813 |

- **Eccentric signal.** The log-uniform Bayes factor scales exactly as
  `1/ln(e_max/e_min)`: moving `e_min` from `1e-4` to `1e-6` costs a factor `0.66` with the
  data unchanged.
- **Circular signal.** The uniform prior can disfavour eccentricity by a factor of eleven. The
  log-uniform prior cannot go much below one, because most of its mass predicts the same
  waveform as circular, so a log-uniform analysis cannot rule eccentricity out.
- **Real events.** `Planas` reports this pattern: GW200208_22 has
  `log10 B > 1` only with the uniform prior.

Checked in `scripts/check_eccentric_priors.py`: `check_log_uniform_prior_puts_most_mass_where_e_is_unmeasurable`, `check_bayes_factor_for_an_eccentric_signal_depends_on_the_lower_bound`, `check_log_uniform_prior_cannot_disfavour_eccentricity`.

Uniform in mean anomaly is not uniform in true anomaly. A binary spends longer near
apocentre, so a prior uniform in `l` puts more weight there when expressed in true anomaly,
by `((1+e)/(1-e))^2`, analytically and by solving Kepler's equation:

| `e` | apocentre over pericentre density | prior mass in the half orbit around pericentre |
|---|---|---|
| 0.1 | 1.494 | 0.436 |
| 0.2 | 2.250 | 0.374 |
| 0.4 | 5.444 | 0.252 |

A uniform-`zeta` analysis and a uniform-`l` analysis therefore use different priors on the
same physical configuration. The relativistic anomaly of the SEOBNR models is a radial phase,
not a time; Planas' IMRPhenomTEHM mean anomaly is a time. The difference is small at
`e ~ 0.1` and a factor of five in density at `e = 0.4`.

Checked in `scripts/check_eccentric_priors.py`: `check_uniform_mean_anomaly_is_not_uniform_true_anomaly`, `check_half_orbit_around_pericentre_gets_less_than_half_the_prior`.

A quoted eccentricity is meaningless without its frequency. At leading order
`e ∝ f^(-19/18)`, so `e20/e10 = 0.481`. Against the full Peters (1964)
evolution:

| `e10` | 0.01 | 0.1 | 0.2 | 0.3 | 0.5 |
|---|---|---|---|---|---|
| `e20/e10` | 0.4812 | 0.4879 | 0.5084 | 0.5433 | 0.6546 |

The leading-order rule is 1.4 percent off at `e10 = 0.1` and 36 percent off at `0.5`.
An `e10 = 0.1` and an `e20 = 0.05` are the same binary.

Checked in `scripts/check_eccentric_priors.py`: `check_eccentricity_at_20_hz_is_about_half_that_at_10_hz`.

The argument of periapsis is not usually sampled, and mostly need not be. Clarke et al.
2022 (arXiv:2206.14006, Sec. 4) find the marginal log-likelihood varies by about `3.3` over
the orbit at `SNR ≈ 17` and about `20` at `SNR ≈ 30`, so fixing it is safe for current
candidates and not for loud ones.

## Inputs and output

Input: an eccentric posterior or Bayes factor and the analysis settings. Output: whether the
quoted eccentricity can be compared with another analysis (same definition, same reference
frequency, same anomaly convention) and how much of the Bayes factor is the prior.

## Assumptions and domain of validity

1. **The Bayes-factor numbers use two illustrative likelihoods;** real likelihoods are not
   Gaussian in `e`, and the check fixes the shapes used.
2. **The anomaly comparison is Newtonian (Kepler's equation);** relativistic
   parametrisations differ at post-Newtonian order but not in the direction of the effect.
3. **The reference-frequency conversion uses Peters' leading-order radiation reaction**
   and ignores spin and post-Newtonian corrections.
4. **Code conventions are at the versions named.**

## Conventions

- **`e10`, `e20`:** eccentricity at 10 and 20 Hz of the (2,2) mode.
- **`e0`, `zeta0`:** values at the waveform's starting frequency.
- **`e_GW`, `l_GW`:** the waveform-defined eccentricity and mean anomaly of `gw_eccentricity`.
- **Bayes factors** are eccentric over quasi-circular.

## Failure modes

1. **Comparing eccentricities from different models without converting to `e_GW`.** TEOBResumS and SEOBNRE differ by 20 to 50 percent for the same waveform.
2. **Comparing eccentricities at different reference frequencies.** `e20` is about half of `e10`.
3. **Quoting a log-uniform Bayes factor without its lower bound.** It moves by `0.66` between `1e-4` and `1e-6`.
4. **Reading a log-uniform Bayes factor near one as evidence against eccentricity.** The prior cannot produce much less.
5. **Treating a railing posterior as a measurement.** The upper bound is a model limit.
6. **Assuming uniform-`zeta` and uniform-`l` priors agree.** They differ by a factor of two in density at `e = 0.2`.
7. **Setting `f_ref` different from `f22_start` for SEOBNRv5EHM.** pyseobnr raises `ValueError`; with a model that accepts it, check which frequency the eccentricity is defined at.
8. **Taking TEOBResumS defaults from the example script.** The example sets apastron; the C default is orbit-averaged.

## Boundary of this source

- **Eccentric and precessing together.** None of the tabulated analyses models both
  (`Gupte` Sec. III notes SEOBNRv4EHM does not), so eccentricity and spin precession can
  mimic each other in these results; distinguishing them is in Romero-Shaw 2022 and
  `Gupte` Sec. IV, not here.
- **Not addressed here.** Astrophysical priors on the eccentric fraction, which `Gupte` and
  Romero-Shaw 2022 put into prior odds or population fractions. The `e_GW` definition itself
  is `skills/software/gw_eccentricity/SKILL.md`.

## Source

- **`Planas`:** Planas, M. de Ll. *et al.* (2025). "Eccentric or circular? A reanalysis of
  binary black hole gravitational wave events for orbital eccentricity signatures." *Phys. Rev.
  D* **112**. arXiv:2504.15833.
- **`Gupte`:** Gupte, N. *et al.* (2025). "Evidence for eccentricity in the population of
  binary black holes observed by LIGO-Virgo-KAGRA." *Phys. Rev. D* **112**. arXiv:2404.14286.
- **Romero-Shaw, I. M. *et al.*** (2022). *ApJ* **940**. arXiv:2206.14695.
- **Ramos-Buades, A. *et al.*** (2023). *Phys. Rev. D* **108**. arXiv:2309.15528.
- **Knee, A. M. *et al.*** (2022). *ApJ* **936**. arXiv:2207.14346.
- **Clarke, T. A. *et al.*** (2022). *MNRAS* **517**. arXiv:2206.14006.
- **Code:** pyseobnr 0.3.6; TEOBResumS `758342d`.

All open access. See `references/sources.md`.
