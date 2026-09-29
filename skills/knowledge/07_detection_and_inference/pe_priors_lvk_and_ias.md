---
id: pe-priors-lvk-and-ias
title: LVK and IAS priors differ in spin and distance, and the spin difference moves chi_eff by a factor of four
layer: 07_detection_and_inference
version: 0.1.0
maturity: provisional
primary_source: arXiv:2508.18081; arXiv:2201.02252; arXiv:2207.03508
source_equations: ["B2", "B3"]
requires:
  - bayesian-parameter-estimation-and-the-fisher-matrix
  - posterior-sampling-and-calibration
  - hierarchical-population-inference
used_by: []
checks:
  - scripts/check_priors.py
---

## Purpose

The LIGO-Virgo-KAGRA (LVK) and Institute for Advanced Study (IAS) catalogue priors differ in
spin and distance: at `chi_eff = 0` the isotropic LVK spin prior has four times the density of
the flat IAS one, so "chi_eff is consistent with zero" or "the binary precesses" may reflect the
prior rather than the data (`skills/pitfalls/parameter_estimation/prior_dominated_posterior.md`).

## The two standard priors, side by side

| parameter | LVK catalogue analyses | IAS catalogue analyses |
|---|---|---|
| masses | uniform in detector-frame component masses, bounds per event in detector-frame total mass, chirp mass and mass ratio | uniform in detector-frame component masses |
| spin magnitudes | uniform, to `0.99` or the model limit | set through `chi_eff` |
| spin directions | isotropic | aligned part: flat in `chi_eff`; in-plane: uniform in the disk `s_x^2 + s_y^2 < 1 - s_z^2` |
| orientation, sky | isotropic | isotropic |
| distance | uniform in comoving volume and comoving (source-frame) time | uniform in comoving volume-time (O3a catalogue); cogwheel's default `IASPrior` is uniform in luminosity volume |
| cosmology | sampled in a reference cosmology, reweighted to `H0 = 67.9`, `Omega_m = 0.3065` | Planck15 |

**Sources.** LVK: GWTC-4.0 methods, `GWTC4` Sec. 5.5, with run settings in Secs. 5.9.1 and 5.9.2, which state the choice for all O4a
candidates and summarises GWTC-2.1 and GWTC-3 for earlier runs; GWTC-3 for the NSBH default
`q in [0.05, 1]`, extended where a candidate needs it (GW191219_163120). IAS: the O3a
catalogue, `IAS` Table I and Secs. I and V, "uniform in detector-frame constituent masses,
effective spin, and comoving volume-time", with the flat effective-spin prior introduced by
Zackay et al. 2019 (arXiv:1902.10331) and compared with the isotropic one in Olsen et al.
2021 (arXiv:2106.13821, Sec. II).

IAS chooses to be uniform in the best-measured combination, `chi_eff`,
rather than to encode the dynamical-formation expectation of isotropic spins, `IAS` Secs. I and V.
Both catalogues publish, or reweight to, the other prior for comparison.

## What the code does by default

**bilby** (`bilby/gw/prior_files/precessing_spins_bbh.prior`, commit `ae1fdf0`):

```
mass_ratio          UniformInComponentsMassRatio  [0.125, 1]
chirp_mass          UniformInComponentsChirpMass  [25, 100]
mass_1, mass_2      Constraint                    [5, 100]
luminosity_distance UniformSourceFrame            [100, 5000] Mpc
a_1, a_2            Uniform                       [0, 0.99]
tilt_1, tilt_2      Sine
phi_12, phi_jl      Uniform, periodic             [0, 2 pi]
theta_jn Sine, dec Cosine, ra Uniform [0, 2 pi], psi Uniform [0, pi], phase Uniform [0, 2 pi]
```

- **Mass classes.** `UniformInComponentsChirpMass` is `p(M_c) ∝ M_c` and
  `UniformInComponentsMassRatio` is `p(q) ∝ (1+q)^(2/5) q^(-6/5)`; together they make the prior
  uniform in component masses.
- **Distance.** `UniformSourceFrame` is `p(z) ∝ (dV_c/dz)/(1+z)`, uniform in comoving volume and
  source-frame time, with default cosmology `Planck15`.
- **Aligned spins.** The aligned-spin file replaces the four spin angles with
  `AlignedSpin(a_prior=Uniform(0, 0.99))`, the projection of the isotropic prior, whose density
  is `-ln|chi| / (2 a_max)`.

**bilby_pipe** (`bilby_pipe/data_files`, commit `be6c770`) ships duration-named prior files
built to match the IMRPhenomPv2 reduced-order-quadrature bases:

| file | chirp mass | `a_max` | distance (Mpc) |
|---|---|---|---|
| `4s.prior` | `[12.30, 45]` | 0.88 | `[10, 1e4]` |
| `8s.prior` | `[7.93, 14.76]` | 0.8 | `[10, 5e3]` |
| `16s.prior` | `[5.14, 9.52]` | 0.8 | `[10, 4e3]` |
| `32s.prior` | `[3.35, 6.17]` | 0.8 | `[10, 3e3]` |
| `64s.prior` | `[2.18, 4.02]` | 0.8 | `[5, 2e3]` |
| `128s.prior` | `[1.42, 2.60]` | 0.8 | `[1, 5e2]` |
| `high_mass.prior` | `[25, 175]` | 0.99 | `[100, 7e3]` |

These files use plain `Uniform` in chirp mass and mass ratio, not the
`UniformInComponents*` classes, so they are not uniform in component masses. The
templates beside them (`precessing_spin.prior.template`) use the component-uniform classes.
Which one an analysis used is recorded only in its ini.

**cogwheel** (`cogwheel/gw_prior/combined.py`, commit `fdede2f`) names the lineages:

| class | spins | distance |
|---|---|---|
| `IASPrior` | flat `chi_eff`, in-plane uniform in the disk | uniform luminosity volume and detector-frame time |
| `IASPriorComovingVT` | same | uniform comoving volume-time |
| `LVCPrior` | isotropic, uniform magnitudes | uniform luminosity volume |
| `LVCPriorComovingVT` | same | uniform comoving volume-time |
| `IntrinsicVolumetricSpinPrior` | uniform in the ball, `p(s_z) = (3/4)(1 - s_z^2)` | none (intrinsic only) |

- **Masses.** `UniformDetectorFrameMassesPrior` samples `mchirp` and `ln q` and is uniform in
  detector-frame component masses.
- **Flat `chi_eff`.** `UniformEffectiveSpinPrior` samples `chi_eff` on `(-1, 1)` and a cumulative
  `cumchidiff` that makes the aligned difference uniform over its allowed range, `Roulet`
  Eqs. (B2), (B3).
- **Naming trap.** cogwheel's `LVCPrior` differs from LVK's catalogue prior in distance: it is
  uniform in luminosity volume, while LVK catalogues are uniform in comoving volume and time.

## What the choices imply

The isotropic prior concentrates `chi_eff` near zero. At `q = 1` with `a_max = 0.99`,
by sampling:

| | isotropic (LVK) | flat (IAS) |
|---|---|---|
| `P(|chi_eff| < 0.1)` | 0.355 | 0.100 |
| density at `chi_eff = 0` | 2.0 | 0.5 |
| `P(|chi_eff| > 0.5)` | 0.035 | 0.500 |

The concentration is almost independent of mass ratio: `0.354` within `0.1` at `q = 0.5`.
Under the isotropic prior, "chi_eff consistent with zero" carries a factor of about four
more prior weight at zero than under the flat prior, and a large `|chi_eff|` has to
overcome a prior suppression of fourteen. Callister 2021 (arXiv:2104.09508, Sec. IV) gives
the analytic forms of these priors.

Neither prior is flat in `chi_p`. Prior medians at `q = 1`:

- **Isotropic:** `0.544`, with `P(chi_p < 0.1) = 0.024`; at `q = 0.5` the median is `0.381`.
- **IAS flat `chi_eff` with in-plane disk:** `0.617`, with `P(chi_p < 0.1) = 0.012`.

Either prior produces a `chi_p` posterior peaking near `0.5` when the data carry no precession
information; GWTC-3 notes that its `chi_p` posteriors peak at a
moderate value set by the prior. Precession needs a prior-to-posterior comparison, a Bayes
factor or a precession signal-to-noise ratio, not a `chi_p` median.

Uniform component masses favour unequal masses in `q`. At fixed chirp mass,
over `q in [0.125, 1]`:

- **Equal-mass end:** `P(q > 0.8) = 0.100`, against `0.229` for a prior uniform in `q`.
- **Unequal end:** `P(q < 0.25) = 0.357`, against `0.143`.
- **Density ratio:** `p(0.125)/p(1) = 9.6`.

A sampled mass-ratio histogram reproduces the formula to 5 percent. A posterior leaning
toward small `q` on a weak signal can be this prior.

The two distance priors diverge with redshift. Density of LVK's source-frame prior over
a prior uniform in `d_L^2`, equal at low redshift, for flat ΛCDM with Planck15
parameters:

| `d_L` | `z` | ratio |
|---|---|---|
| 1 Gpc | 0.198 | 0.413 |
| 3 Gpc | 0.511 | 0.138 |
| 5 Gpc | 0.779 | 0.064 |

GWTC-2.1 and GWTC-3 sampled with the Euclidean prior and reweighted afterwards
(`GWTC4` Sec. 5.9.2), so their posterior samples went through this factor. Distant,
high-mass events move most.

Checked in `scripts/check_priors.py`: `check_isotropic_prior_piles_chi_eff_near_zero`,
`check_isotropic_prior_suppresses_large_chi_eff`, `check_chi_eff_concentration_is_nearly_independent_of_q`,
`check_both_priors_put_chi_p_away_from_zero`, `check_uniform_component_masses_favour_unequal_q`,
`check_mass_ratio_density_by_sampling_component_masses`, `check_source_frame_distance_prior_falls_below_euclidean`.

## Inputs and output

Input: a catalogue or pipeline name, or a prior file. Output: the prior actually applied to
each parameter, and whether a quoted constraint on `chi_eff`, `chi_p`, `q` or distance
exceeds what that prior alone produces.

## Assumptions and domain of validity

1. **Code defaults are recorded at the commits named;** analyses override them, and the ini
   or config of an analysis is the authority for that analysis.
2. **Catalogue statements describe the standard analyses;** individual event papers often
   change priors (spin-magnitude limits for neutron stars, mass-ratio bounds, eccentric or
   tidal parameters).
3. **The `chi_eff` and `chi_p` numbers use `a_max = 0.99` and `q = 1` or `0.5`;** the check
   holds the exact values.
4. **The distance comparison neglects radiation** in the cosmology.

## Conventions

- **`q`:** `m_2/m_1 <= 1` throughout this file, as in bilby and cogwheel; pyseobnr uses
  `m_1/m_2 >= 1`.
- **`chi_eff`:** `(chi_1z + q chi_2z)/(1 + q)`.
- **`chi_p`:** `max(chi_1perp, (4q+3)/(4+3q) q chi_2perp)`.
- **Detector-frame masses** are `(1+z)` times source-frame masses; every prior here is set on
  detector-frame masses.

## Failure modes

1. **Comparing an LVK and an IAS posterior without reweighting.** The spin priors differ by a
   factor of four at `chi_eff = 0`, so posterior differences can be entirely prior.
2. **Reading "consistent with zero" as evidence for small spins** under the isotropic prior,
   which puts a third of its mass within `0.1` of zero at any mass ratio.
3. **Reading a `chi_p` median as precession.** Both priors put the median above `0.5` at
   equal mass.
4. **Assuming bilby_pipe's duration prior files are uniform in component masses.** They are
   uniform in chirp mass and mass ratio.
5. **Assuming cogwheel's `LVCPrior` reproduces LVK distances.** It is uniform in luminosity
   volume.
6. **Using per-event posteriors in a population analysis without dividing out the sampling
   prior**, which `skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md`
   covers; the prior to divide out is the one in this table, not a generic one.
7. **Quoting a distance or redshift posterior without its distance prior.** At `5` Gpc the two
   standard choices differ by a factor of sixteen in density.

## Boundary of this source

- **No bias on real events.** The catalogue papers state the priors; they do not quantify
  event by event how much each prior moves the result. `IAS` and Olsen et al. reweight
  selected events; `GWTC4` does not compare prior choices.
- **Not covered here.** Calibration priors (`GWTC4` Sec. 5.9.3 records that an incorrect
  calibration prior was used for LHO and LLO in earlier catalogues), eccentricity priors
  (`skills/knowledge/07_detection_and_inference/eccentric_pe_priors_and_anomalies.md`), and
  tidal priors.

## Source

- **`GWTC4`:** Abac, A. G. *et al.* (LIGO Scientific, Virgo and KAGRA Collaborations) (2025).
  "GWTC-4.0: Methods for Identifying and Characterizing Gravitational-wave Transients." *ApJL*
  **1004**, L21. arXiv:2508.18081.
- **`IAS`:** Olsen, S. *et al.* (2022). "New binary black hole mergers in the LIGO-Virgo O3a
  data." *Phys. Rev. D* **106** (2022). arXiv:2201.02252.
- **`Roulet`:** Roulet, J. *et al.* (2022). arXiv:2207.03508.
- **Code:** bilby `ae1fdf0`, bilby_pipe `be6c770`, cogwheel `fdede2f`.

All open access. See `references/sources.md`.
