---
id: what-emits-light-and-what-does-not
title: The tidal radius coefficient enters to the three-halves power, and setting it to one moves the threshold by four
layer: 11_multimessenger
version: 0.2.0
maturity: provisional
primary_source: Kyutoku, Shibata & Taniguchi (2021), arXiv:2110.06218; Corsi et al. (2024), Front. Astron. Space Sci. 11, 1386748
source_equations: ["14"]
requires:
  - tov-equation-and-maximum-masses
used_by:
  - counterpart-searches-and-the-galaxy-count
checks:
  - scripts/check_followup.py
---

## Purpose

A neutron star-black hole merger emits light only if the star is disrupted outside the
innermost stable circular orbit, which requires `q < q_max = ( C_t / ( C r_ISCO(chi) ) )^(3/2)`.
With the fluid Roche coefficient `C_t = 2.42`, a non-spinning black hole disrupts a
`1.4 M_sun`, `12 km` neutron star up to `q ~ 3.6`; setting `C_t = 1` understates
`q_max` by a factor of `3.77`.

## The condition

Emission requires disruption outside the innermost stable circular orbit. Inside it
the star is swallowed whole and there is no ejecta, no disk, no light. The tidal radius
is

```
r_tidal  =  C_t  R_NS ( M_BH / M_NS )^(1/3)
```

and in units of `G M_BH / c^2`,

```
r_tidal / (G M_BH / c^2)  =  ( C_t / C )  q^(-2/3)
```

with `C = G M_NS / (R_NS c^2)` the neutron-star compactness and `q = M_BH / M_NS`.
Requiring this to exceed `r_ISCO(chi)` gives

```
q  <  q_max  =  ( C_t / ( C  r_ISCO(chi) ) )^(3/2)
```

`C_t` enters to the three-halves power. The fluid Roche value is `C_t = 2.42`, and
`2.42^(3/2) = 3.765`, so the naive `C_t = 1` understates `q_max` by `3.77`.

Checked in `scripts/check_followup.py`: `check_the_tidal_coefficient_enters_as_the_three_halves_power`.

## Disruption threshold versus spin

For a `1.4 M_sun` neutron star of radius `12 km`, `C = 0.172`, with the fluid Roche
coefficient and the Kerr prograde innermost stable orbit:

| `chi_BH` | `r_ISCO` | `q_max` |
|---|---|---|
| `0.0` | `6.00` | `3.58` |
| `0.5` | `4.23` | `6.05` |
| `0.7` | `3.39` | `8.42` |
| `0.9` | `2.32` | `14.89` |
| `0.99` | `1.45` | `30.0` |

A non-spinning black hole can disrupt a neutron star, up to `q ~ 3.6`.

Checked in `scripts/check_followup.py`: `check_the_kerr_isco_is_reproduced`, `check_a_non_spinning_black_hole_disrupts_up_to_about_four`.

## Comparison with the `KST` mass-shedding condition

`KST` Eq. (14) gives the mass-shedding condition from an independent semi-analytic
treatment:

```
M_BH  <~  C_M(chi) M_sun  ( M_NS / 1.4 M_sun )^(-1/2)  ( R_NS / 10 km )^(3/2)
```

with `C_M(0) ~ 4.6`, `C_M(0.5) ~ 7.8`, `C_M(0.9) ~ 19`, `C_M(1) ~ 68`. At `12 km`:

| `chi` | `KST` mass-shedding `q_max` | this file's disruption `q_max` |
|---|---|---|
| `0.0` | `4.32` | `3.58` |
| `0.5` | `7.32` | `6.05` |
| `0.9` | `17.8` | `14.9` |

The two track each other with the right ordering. `KST` stress that
"mass shedding is merely a necessary condition for tidal disruption", so the disruption
threshold must sit below the mass-shedding line, and it does, by `15` to `20 %` at every spin. The
`C_t = 1` numbers sat a factor of `4` below instead, which is an error rather than a
necessary-versus-sufficient gap.

`KST` also state the qualitative result: prograde spin "is required for tidal
disruption by massive black holes with `M_BH >~ 5 M_sun` or `Q >~ 4`", consistent with
`q_max(0) = 3.6` and not with `0.95`.

Checked in `scripts/check_followup.py`: `check_against_the_independent_mass_shedding_condition`.

## Consequences for the observed events

| Claim | Status |
|---|---|
| a non-spinning black hole never disrupts, at any `q` | withdrawn, it was wrong |
| most neutron-star black-hole mergers are dark | stands |
| the threshold is a probe of the neutron-star radius | stands, with different numbers |
| black-hole spin extends the reach substantially | stands |

The observed events are still predicted dark, but only just. GW200105 at `q ~ 6` and
GW200115 at `q ~ 4.7` both exceed `q_max(0) = 3.58`, so a non-spinning primary gives
nothing, but modest spin would have been enough: `chi > 0.49` for GW200105 and
`chi > 0.29` for GW200115.

Checked in `scripts/check_followup.py`: `check_the_observed_nsbh_events_are_dark_but_only_just`.

## Dependence on the neutron-star radius

`q_max` scales as `R_NS^(3/2)`, so at `chi = 0`:

| `R_NS` | `C` | `q_max(0)` | `q_max(0.9)` |
|---|---|---|---|
| `11.0 km` | `0.188` | `3.14` | `13.1` |
| `12.0 km` | `0.172` | `3.58` | `14.9` |
| `13.5 km` | `0.153` | `4.27` | `17.8` |

`(13.5/11)^(3/2) = 1.360` reproduces the ratio. The threshold does not straddle `q = 1`
but does straddle the observed population's mass ratios: whether a given event produces
light depends on the radius at the tens-of-percent level, and
`skills/knowledge/08_black_hole_astrophysics/tov_equation_and_maximum_masses.md`
bounds that radius.

Checked in `scripts/check_followup.py`: `check_the_threshold_measures_the_neutron_star_radius`.

## Counterparts by source class

| Source | Prompt gamma rays | Kilonova | Afterglow |
|---|---|---|---|
| binary neutron star | if on axis | yes, isotropic | yes |
| neutron star, black hole | only if disrupted | only if disrupted | only if disrupted |
| binary black hole | no | no | no |

Two asymmetries decide follow-up strategy. The kilonova is quasi-isotropic and the
gamma-ray burst beamed, so most mergers are viewed off axis and the kilonova is the
counterpart to plan for, `NA` lesson (i). The kilonova is faint, so it is findable only
nearby, the constraint quantified in `counterpart_searches_and_the_galaxy_count.md`.

GRB 170817A illustrates the beaming. Viewed `20` to `30 deg` off axis at `40 Mpc`, it
would have been undetectable at the typical short-burst redshift `z ~ 0.5`; the ratio of
squared distances to `2.9 Gpc` is `5.3e3`, so its isotropic-equivalent output was
thousands of times below an ordinary short burst.

Checked in `scripts/check_followup.py`: `check_grb_170817a_was_thousands_of_times_underluminous`.

## Inputs and output

Input: component masses, the black-hole spin component aligned with the orbit, and a
neutron-star radius. Output: whether ejecta exist. The relevant spin is the aligned
component, since it sets the innermost stable orbit; a misaligned spin of equal
magnitude does not help.

## Assumptions and domain of validity

`C_t = 2.42` is the fluid Roche value for an incompressible body. Real neutron stars are
compressible and relativistic, and numerical-relativity-calibrated fitting formulae
differ from this estimate; they are in `KST` Sec. 3 and are not reproduced here. The
coefficient must be carried explicitly; `2.42` is not exact. `r_ISCO` is the test-mass Kerr value, right at large `q` and
degrading as `q` approaches one. `KST` Eq. (14) is a mass-shedding condition from an
incompressible-star analysis, so the agreement above is between two approximations, not
a validation of either against simulations.

## Conventions

`q = M_BH / M_NS >= 1`. `chi` is the dimensionless aligned black-hole spin, prograde
positive. `C_t` is the tidal-radius coefficient, `C` the neutron-star compactness. `KST`
denotes Kyutoku, Shibata & Taniguchi; `NA` Nicholl & Andreoni; `Corsi` the Frontiers
review.

## Failure modes

1. **Setting the tidal-radius coefficient to one.** It enters to the three-halves power, a factor of `3.77` in `q_max`, enough to reverse the `chi = 0` conclusion.
2. **Quoting `q_max` without the assumed neutron-star radius.** It scales as `R^(3/2)`.
3. **Confusing mass shedding with tidal disruption.** `KST` state the first is necessary and not sufficient; the disruption threshold sits `15` to `20 %` below.
4. **Following up a neutron-star black-hole candidate without the mass ratio and spin.** At `q > 4` a non-spinning primary gives nothing, and at `q > 15` even `chi = 0.9` gives nothing.
5. **Reading `HasNS` as `HasCounterpart`.** Different questions; `NA` lesson (v) says the second is the one that matters.
6. **Using the total spin instead of the aligned component.** Only the aligned component moves `r_ISCO`.
7. **Expecting a gamma-ray burst.** Most systems are off axis; the kilonova is the isotropic channel.
8. **Concluding a dark neutron-star black-hole merger means no neutron star.** The star may have been swallowed whole, the expected outcome above `q_max`.

## Boundary of this source

`KST` is a `90000`-word review of black-hole-neutron-star coalescence, and this file uses
its Eq. (14) and its qualitative disruption statement only. Its numerical-relativity
fitting formulae for the remnant disk mass and the ejecta mass, which a counterpart
brightness prediction needs, are not used. `Corsi` and `NA` review the
counterpart phenomenology and state which classes are expected to be bright; neither
writes down the disruption condition. Ejecta masses, kilonova radiative transfer,
r-process yields and jet structure are all outside this file.

## Source

Kyutoku, K., Shibata, M. and Taniguchi, K. (2021). "Coalescence of black hole-neutron
star binaries." *Living Rev. Relativ.* **24**, 5. arXiv:2110.06218. Eq. (14), Secs. 2.3,
3. Open access.

Corsi, A. *et al.* (2024). *Front. Astron. Space Sci.* **11**, 1386748. Secs. 2.1, 2.4.
Nicholl, M. and Andreoni, I. (2024). arXiv:2410.18274v1. Sec. 3, conclusions (i), (v).
Both open access. The Kerr innermost stable orbit is the standard Bardeen, Press &
Teukolsky result. See `references/sources.md`.

v0.2.0: `C_t = 2.42` replaces `C_t = 1`. Version 0.1.0 had `q_max(0) = 0.95`, concluded a
non-spinning black hole never disrupts a neutron star at any mass ratio, and asserted the
coefficient error was worth "tens of percent"; it is worth `3.77` and reverses the
conclusion. Under v0.1.0 GW200105 and GW200115 were far outside any plausible reach, and
the threshold was claimed to straddle `q = 1` (caught by `KST`).
