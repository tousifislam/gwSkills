---
id: r-process-heating-and-the-kilonova-luminosity
title: The peak luminosity goes as the ejecta mass to the 0.35 power, so reading a mass off a brightness cubes the error
layer: 11_multimessenger
version: 0.1.0
maturity: provisional
primary_source: Metzger (2020), Living Rev. Relativ. 23, 1, arXiv:1910.01617
source_equations: ["21", "22", "23", "24", "25"]
requires:
  - kilonova-timescales-and-the-opacity-split
  - merger-rate-densities
used_by: []
checks:
  - scripts/check_rprocess.py
---

## Purpose

[[kilonova-timescales-and-the-opacity-split]] supplies the peak *time* and leaves the
*luminosity* open. Arnett's law with the r-process heating rate `edot_r ~ t^-1.3` gives
`L_peak ~ M^0.35 v^0.65 kappa^-0.65`, so an inferred ejecta mass carries `M ~ L^2.86`:
a factor of two in brightness is a factor of seven in mass.

## The heating rate

`Metzger` Eq. (22), fitting to network calculations for neutron-rich ejecta:

```
edot_r  =  4e18  eps_th  [ 0.5 - arctan((t - t_0)/sigma) / pi ]^1.3   erg s^-1 g^-1
```

with `t_0 = 1.3 s` and `sigma = 0.11 s`. The bracket is constant for the first second,
while neutrons are being consumed, and then falls as a power law as the nuclei decay back
to stability.

The late-time form is the asymptotic limit of this fit. Expanding
`arctan(x) = pi/2 - 1/x + O(x^-3)` gives bracket `-> sigma/(pi t)`, so

```
edot_r  ->  4e18 eps_th ( sigma / pi t )^1.3   =   1.96e10 eps_th ( t / 1 day )^-1.3
```

against `Metzger` Eq. (23)'s stated `2e10`. The asymptotic form tracks the full
expression to four significant figures from half a day onwards, so the two equations are
one equation and the `2e10` is a rounding of a derived number.

The `-1.3` exponent is the signature of an ensemble: a superposition of very many
beta-decay chains with a broad distribution of lifetimes, rather than one nuclide's
half-life. `Metzger` notes that at higher electron fraction, `0.2 <~ Y_e <~ 0.4`, the
curve develops "wiggles" because a few discrete nuclei dominate instead of a statistical
ensemble.

Checked in `scripts/check_rprocess.py`: `check_the_late_time_law_is_the_asymptotic_limit`, `check_the_heating_is_constant_before_the_r_process_ends`.

## The exponents in the luminosity are derived, not fitted

Arnett's law gives `L_peak ~ M edot_r(t_peak)`, and
[[kilonova-timescales-and-the-opacity-split]] gives
`t_peak ~ M^(1/2) v^(-1/2) kappa^(1/2)`. Composing them:

| | `t_peak` exponent | `x (-1.3)` | `L_peak` exponent |
|---|---|---|---|
| `M` | `+0.5` | `-0.65` | `1 - 0.65 = ` `+0.35` |
| `v` | `-0.5` | `+0.65` | `+0.65` |
| `kappa` | `+0.5` | `-0.65` | `-0.65` |

All three reproduce `Metzger` Eq. (24). The normalization follows too:
`1.14e41 erg/s` at `M = 1e-2 Msun`, `v = 0.1c`, `kappa = 1`, `eps_th = 0.5`, against the
quoted `1e41`. Over the plausible ranges the model spans `5.6e39` to `8.2e41 erg/s`,
against `Metzger`'s quoted `1e39` to `1e42`.

Checked in `scripts/check_rprocess.py`: `check_the_luminosity_exponents_are_composed_not_fitted`, `check_the_normalisation_and_the_range`.

## Inverting luminosity to mass

`L_peak ~ M^0.35`. Inverting, `M ~ L^(1/0.35) = L^2.86`, so:

| error in `L_peak` | implied error in `M` |
|---|---|
| `1.5` | `3.2` |
| `2` | `7.2` |
| `3` | `23` |

A factor of two in an observed peak luminosity is a factor of seven in the inferred
ejecta mass, which is why ejecta masses are quoted with such wide bars.

The weak dependence has a cause. More ejecta means more radioactive material, which is
linear, but also a later peak, by which time the heating has faded as `t^-1.3` on a
`t ~ M^(1/2)` delay. The two effects nearly cancel: `1 - 0.65`. The same cancellation
makes the luminosity insensitive to a quantity that varies by two orders of magnitude
between models.

Checked in `scripts/check_rprocess.py`: `check_reading_a_mass_off_a_luminosity_cubes_the_error`.

## Thermalization, and the second decline

`eps_th` is the fraction of decay energy that reaches the thermal plasma. Neutrinos escape
entirely; gamma rays are trapped early and leak later; beta electrons, alpha particles and
fission fragments share energy through Coulomb collisions and ionization. `Metzger` adopts
the Barnes et al. fit, `Eq. (25)`, which falls from about `0.5` at one day to about `0.1`
at one week.

The light curve therefore declines for two reasons at once:

```
t^-1.3 from 1 day to 1 week          factor of 12.6
eps_th from 0.5 to 0.1               factor of  5
combined                             factor of  63
```

A kilonova fades by nearly two orders of magnitude in its first week, which quantifies
the observing constraint in [[counterpart-searches-and-the-galaxy-count]]: the search has
days, not weeks, and the depth required grows fast.

`Metzger` also records that the thermalization efficiency alone carries "a factor of
`2` to `6`" of uncertainty depending on time, because the actinide yield near mass number
`230` varies with the nuclear mass model. Through `M ~ L^2.86`, a factor of `3` in
`eps_th` is a factor of `23` in an inferred ejecta mass, so the nuclear physics is not a
subdominant systematic.

Checked in `scripts/check_rprocess.py`: `check_the_light_curve_falls_by_sixty_in_a_week`.

## Where the brightness comes out

Converting:

| | `L_peak` | `M_bol` | `t_peak` |
|---|---|---|---|
| blue, `kappa = 0.5` | `2.8e41 erg/s` | `-14.9` | `0.77 d` |
| red, `kappa = 30` | `2.0e40` | `-12.0` | `5.95 d` |
| `M = 0.05`, `v = 0.1c`, `kappa = 3` | `9.8e40` | `-13.8` | `5.95 d` |

`counterpart_searches_and_the_galaxy_count.md` records the observed AT2017gfo peak as
`M_i = -15.7`. The blue estimate here is `-14.9`, within `0.8` magnitudes, a factor of
`2` in luminosity, which given `M ~ L^2.86` is well inside the modelling spread of a
one-zone model.

Checked in `scripts/check_rprocess.py`: `check_the_brightness_lands_where_at2017gfo_did`.

## The r-process budget

`Metzger` states that GW170817's inferred ejecta, `>~ 0.02 Msun` at a mean velocity near
`0.1c`, exceeds the dynamical ejecta predicted by essentially all merger simulations and
is slower than the dynamical minimum of `0.15c`
([[kilonova-timescales-and-the-opacity-split]] Table 2). Both point to the accretion
torus outflow, and general-relativistic magnetohydrodynamic simulations unbind about
`40 %` of a torus up to `0.2 Msun`, giving up to `0.08 Msun`, which covers it.

The disk outflow is also one of only two components that survive in a neutron-star
black-hole merger ([[what-emits-light-and-what-does-not]]), and it is the dominant one.

Combining a yield with the merger rate, using the conversion in
[[merger-rate-densities]]:

| rate | yield | production | against `1e-6 Msun/yr/galaxy` |
|---|---|---|---|
| `300 Gpc^-3 yr^-1` | `0.01 Msun` | `2.6e-7` | `0.26x` |
| `300` | `0.05` | `1.3e-6` | `1.3x` |
| `1000` | `0.05` | `4.3e-6` | `4.3x` |

Mergers can account for the Galactic r-process, with closure to a factor of a few either
way. This is sufficient to make mergers the leading candidate and too loose to exclude
other sites, which is why `Corsi` Sec. 2.1 makes a larger counterparted sample the
leading science case.

Checked in `scripts/check_rprocess.py`: `check_gw170817_needed_the_disk_outflow`, `check_the_r_process_budget_closes_to_a_factor_of_a_few`.

## Inputs and output

Input: an ejecta mass, velocity, opacity and thermalization efficiency. Output: a peak
time and luminosity. The output is bolometric, and turning it into a magnitude in a
filter requires a temperature and a spectrum, which a grey one-zone model does not supply.

## Assumptions and domain of validity

The `t^-1.3` fit is for `Y_e <~ 0.2`; above that the heating rate develops structure,
though `Metzger` notes it stays "constant to within a factor of a few" when averaged over
a realistic `Y_e` distribution on the timescales that matter. Arnett's law needs `Qdot`
falling less steeply than `t^-2`, which `t^-1.3` satisfies. The Galactic r-process mass of
`~1e4 Msun` over `~1e10 yr` is a round figure, not from `Metzger`, and the budget closure
inherits its uncertainty along with the rate's order of magnitude.

## Conventions

`edot_r` is a specific heating rate per gram, `Qdot = M edot_r` the total.
`eps_th` is the thermalization efficiency, `Y_e` the electron fraction. `M_bol` uses
`M_bol,sun = 4.74`. `Metzger` denotes the review.

## Failure modes

1. **Inferring an ejecta mass from a peak luminosity without cubing the error.** `M ~ L^2.86`: a factor of two in brightness is seven in mass.
2. **Treating `eps_th` as a constant.** It falls by five between one day and one week and carries a factor of `2` to `6` of its own uncertainty.
3. **Quoting a kilonova luminosity without the epoch.** It falls by `63` over the first week from the two declines combined.
4. **Using the `t^-1.3` law at high electron fraction.** It is fitted for `Y_e <~ 0.2` and develops structure above it.
5. **Reading Eqs. (22) and (23) as independent fits.** The second is the asymptotic limit of the first, and the `2e10` is a rounding of `1.96e10`.
6. **Comparing a bolometric model luminosity to a filter magnitude.** They differ by a bolometric correction the model does not compute.
7. **Treating the r-process budget as closed.** It closes to a factor of a few, which establishes sufficiency and excludes nothing.
8. **Assuming dynamical ejecta explains an observed kilonova.** For GW170817 it failed on both mass and velocity, and the disk outflow is the natural source.

## Boundary of this source

`Metzger` Sec. 4 covers several heating sources beyond radioactivity: free-neutron decay,
fall-back accretion, and a central magnetar engine, each giving a distinct light curve.
Only r-process heating is used here. Not used: the nuclear-physics inputs behind the
heating rate, the wavelength-dependent opacities that turn a bolometric luminosity into
colours, the full radiative transfer, and the detailed AT2017gfo modelling in Sec. 5. The
ejecta `Y_e` distribution, which decides the lanthanide fraction and therefore `kappa`, is
set by neutrino transport in the merger, as in
`skills/knowledge/10_numerical_relativity/matter_and_the_astrophysical_reach.md`.

## Source

Metzger, B. D. (2020). "Kilonovae." *Living Rev. Relativ.* **23**, 1. arXiv:1910.01617.
Secs. 4, 4.1, 5, Eqs. (21) to (25). Open access. The merger-rate conversion is
`skills/knowledge/08_black_hole_astrophysics/merger_rate_densities.md`.
See `references/sources.md`.
