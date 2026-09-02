# Sources for layer 08

## `COSM`

Celoria, M., Oliveri, R., Sesana, A. and Mapelli, M. (2018). "Lecture notes on
black hole binary astrophysics." arXiv:1807.11489. **Open access.** 77 pages.

Lecture notes, so pedagogical rather than a primary result. That suits this layer:
what is wanted is the reasoning that connects astrophysical environments to the
binaries the earlier layers describe, not a rate calculation.

Sections used:

| Section | Content | Knowledge file |
|---|---|---|
| 3, 4.3.4, 5, Eq. (5.1) | the two formation channels and their discriminants | `formation_channels.md` |
| 4.3, Eqs. (4.115)-(4.119) | three-body hardening, the GW crossover, the bottleneck | `dynamical_hardening_and_gw_crossover.md` |
| 5.2.2, 5.2.3, 5.4.2, Eqs. (5.20)-(5.51) | Eddington limit, radiative efficiency, growth | `massive_black_hole_growth.md` |
| 3.1, 3.2, Eqs. (3.1)-(3.7) | Roche lobes, mass transfer and its stability | `roche_lobes_and_mass_transfer.md` |
| 3.3, 3.4, 3.5, Eqs. (3.8)-(3.18) | supernova kicks, common envelope, the rate estimate | `common_envelope_and_supernova_kicks.md` |
| 5.5.1-5.5.3, Eqs. (5.70), (5.71) | dynamical friction, the last parsec problem, gas | `massive_black_hole_binaries.md` |
| 4.2.1, 4.2.6, Eqs. (4.39)-(4.84) | relaxation, equipartition, Spitzer's instability | `star_cluster_dynamics.md` |
| 4.2.3, 4.2.4, Eqs. (4.61)-(4.75) | evaporation and finite-time core collapse | `core_collapse_and_evaporation.md` |
| 4.1, Eqs. (4.6)-(4.26) | Jeans mass, metallicity and cloud fragmentation | `cluster_formation_and_fragmentation.md` |
| 5.2.1, 5.3 opening, Eqs. (5.3)-(5.13), (5.24)-(5.26) | Bondi accretion, the four nuclear length scales | `bondi_accretion_and_nuclear_length_scales.md` |
| 5.3, Eqs. (5.27)-(5.29) | the MBH mass ladder and its error budget | `massive_black_hole_mass_measurements.md` |
| 5.4.3-5.4.5, Eqs. (5.51)-(5.54) | seeding channels, the high-redshift timing problem | `seeds_and_the_high_redshift_growth_problem.md` |

## Two results that belong to other layers

This layer's most useful findings are joins, not new physics:

- **`COSM` Eq. (5.1) is `FH` Eq. (6.1).** The characteristic frequency of a black
  hole, `f_c = (1/2 pi) sqrt(GM/r_s^3)`, is algebraically identical to the maximum
  source frequency in `skills/knowledge/01_fundamentals/gw_frequency_bands.md`.
  **[verified]**
- **The radiative efficiency of a Schwarzschild accretion disk is the ISCO binding
  energy.** `epsilon = 1 - sqrt(8/9) = 0.0572` is the same number that anchors the
  extreme-mass-ratio limit of the radiated energy in
  `skills/knowledge/04_black_holes/final_mass_and_spin.md`. **[verified]** identical. Two
  unrelated processes, one piece of test-particle geometry.

And one shared formula:

- **`COSM` Eq. (4.117)'s `B` is Peters' coefficient**, `(64/5) mu M^2`, from
  `skills/knowledge/02_binary_dynamics/eccentricity_evolution.md`. **[verified]**

## A transcription discrepancy

The text extraction of `COSM` Eq. (4.74) renders the rate exponent as
`(5 - zeta)/2`, which does not integrate to the stated solution Eq. (4.75). The
exponent consistent with both the homology relation `R ~ M^(2-zeta)` and
`t_rlx ~ M^(1/2) R^(3/2)` is `(3 zeta - 5)/2`, and that one does integrate to
Eq. (4.75). **[verified]** for several values of `zeta`.

This is recorded because it is almost certainly an extraction artefact rather than
an error in the paper, and because deriving rather than copying is what surfaced
it. See `skills/knowledge/03_waveform_modelling/references/sources.md` for the same
distinction drawn about a different paper.

## Age of the source

`COSM` is from 2018. **Every merger rate, every population statement, and every
claim about the observed catalogue is superseded.** The channel physics, the
hardening argument, the crossover, the Eddington clock and the efficiency
relations are not.

### Numerical slip at `COSM` Eqs. (5.53), (5.54)

Eq. (5.54) gives `a = 0.998 -> epsilon ~ 0.42`. That is the **extremal** value
`1 - 1/sqrt(3) = 0.4226`; the correct thin-disk efficiency at `a = 0.998` is
**0.321**. The surrounding text makes the origin plain: it places "the ISCO around
a maximally rotating MBH" at `GM/c^2`, which is the `a = 1` radius, degenerate with
the horizon, not the `a = 0.998` radius of `1.237 GM/c^2`.

The slip is invited by the cube-root cusp derived in
`seeds_and_the_high_redshift_growth_problem.md`: `epsilon` varies with infinite
slope as `a -> 1`, so a 0.2 percent error in spin is a 32 percent error in
efficiency. It inflates the e-folding time from 213 to 329 Myr and understates the
e-folds available at `z = 7.54` by a third, 2.3 rather than 3.3.

**The conclusion is unaffected.** Either way a near-extremal accretor grows by a
factor of tens, not the `1e10` a Schwarzschild one manages, and the required seed
exceeds every proposed seeding channel. `scripts/check_bh_astrophysics.py` asserts
both the correct value and the identification of the printed one.

Eq. (5.53)'s `a = 0 -> epsilon ~ 0.06` and the later `a = 0.93 -> epsilon = 0.18`
are both correct to the precision quoted, 0.0572 and 0.1735.

### Prefactor at `COSM` Eq. (4.11)

The scaling form of the Jeans mass is printed with a normalization of
`3e3 M_sun` at `mu = 1`, `T = 100 K`, `n = 10 cm^-3`. Evaluating the closed form
printed immediately above it at exactly those values gives **`2.9e4 M_sun`**, and
`COSM`'s own worked example three lines later says `3e4 M_sun`. The scaling
prefactor is therefore an order of magnitude low, and the paper is internally
inconsistent about it.

This could be a lost digit in text extraction rather than an error in the paper, as
with the core-collapse exponent recorded above; we cannot distinguish the two from
the extracted text. Either way the value to use is `2.9e4 M_sun`, which
`scripts/check_cluster_dynamics.py` derives from `2K = |U|` rather than reading off
any printed constant.

## `EvdM`

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen.
https://the-center-of-gravity.com/documents/522/

**This layer takes Chapter 4's stellar structure only.** Chapters 1, 2, 3 and 6 are
used in `skills/knowledge/04_black_holes` and `skills/knowledge/06_propagation_and_cosmology`.

| Section | Content | Knowledge file |
|---|---|---|
| 4.2.1, Eqs. (4.2.1)-(4.2.10) | degenerate pressure, the Chandrasekhar scaling argument | `chandrasekhar_limit_and_degenerate_stars.md` |
| 4.1, 4.2.2, Eqs. (4.1.20), (4.2.10)-(4.2.12) | the TOV equation, neutronization, maximum masses | `tov_equation_and_maximum_masses.md` |

### Citing a document under active revision

**This source is not version-stable**: no arXiv identifier, no DOI, and its Prelude
says it is "very much under construction". The copy used is dated **3 March 2026**,
retrieved 2026-09-01, with

```
sha256 = 01e36a5dbdf70479a93f6c14ed674a2b75b9316f7a763a7eeace8ec8fa7ca5a9
```

Equation numbers will drift; `scripts/check_stellar_limits.py` derives every result
from fundamental constants and the TOV equation, so the checks survive renumbering.

### What `EvdM` quotes rather than derives

The neutron star maximum masses, `~2 M_sun` non-rotating and `~3 M_sun` rapidly
rotating, are taken from the literature, and `EvdM` is explicit that the nuclear
equation of state at those densities is unknown. **We record them as measurements,
not calculations**, and the checks assert only their ratio and their relation to the
Chandrasekhar mass.

## `MB`

Mandel, I. and Broekgaarden, F. S. (2022). "Rates of compact object coalescences."
*Living Rev. Relativ.* **25**, 1. arXiv:2107.14239. **Open access.** A compilation of
published rate estimates, maintained on Zenodo. `merger_rate_densities.md` takes its
framing, its unit conversions and one banded number, and **deliberately takes no rate
value**, because the tables are versioned data this repository would only make stale.

| Result derived here | Where |
|---|---|
| **a factor of two in chirp mass is `5.66` in accessible volume** | `check_rates.py` |
| per MWEG per Myr converts by `11.7`, and the time unit by a further `1e6` | `check_rates.py` |
| sensitivity enters a detection forecast cubed and rate linearly | `check_rates.py` |
| a banded rate removes the mass weighting a total rate carries | `check_rates.py` |

## Still needed

- **The donor's structural response to mass loss**, and with it the distinction
  between dynamical, thermal and nuclear timescale transfer.
  `roche_lobes_and_mass_transfer.md` carries the orbital response only, which is
  half the stability criterion. This is what population synthesis codes actually
  implement, and it is outside `COSM`.
- **Infant mortality**, `COSM` Sec. 4.2.2: the gas expulsion that unbinds most
  young clusters before dynamics has a chance to act.
- **The post-core-collapse phase**, `COSM` Sec. 4.2.5, and the binary-heating
  mechanism that halts the collapse. Named in
  `core_collapse_and_evaporation.md` but not developed.
- **Binary ejection from clusters.** Three-body encounters recoil the binary, and a
  binary ejected before reaching the crossover never merges.
- **The `M-sigma` relation itself.** `massive_black_hole_growth.md` gives the
  energetic argument that one should exist and
  `massive_black_hole_mass_measurements.md` uses it as a calibrator, but neither
  derives its slope. `COSM` quotes it without derivation.
- ~~**Merger rates and population synthesis.**~~ **Partly written**:
  `merger_rate_densities.md` covers why a total rate is model dependent and how the
  units convert, from `MB`. It deliberately quotes no rate value, so the 2018
  numbers elsewhere in this layer should still not be used; `MB`'s Zenodo tables
  are the source for a number.
