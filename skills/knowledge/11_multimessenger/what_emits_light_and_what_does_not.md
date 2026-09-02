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

Follow-up costs telescope time, and the first decision is whether a counterpart can
exist at all. **This file was published at version 0.1.0 with a wrong headline**, and
the correction is instructive enough to lead with. The condition for a neutron star to
be torn apart outside the black hole's innermost stable circular orbit depends on a
coefficient in the tidal radius that **enters to the three-halves power**, and version
0.1.0 set that coefficient to one and asserted the resulting error was worth "tens of
percent". It is worth a factor of `3.77`, and it reversed the conclusion.

## The condition

Emission requires disruption **outside** the innermost stable circular orbit. Inside it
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

**`C_t` enters to the three-halves power.** The fluid Roche value is `C_t = 2.42`, and
`2.42^(3/2) = 3.765`, so the naive `C_t = 1` understates `q_max` by `3.77`
**[verified]**. That is the whole content of the correction below.

## The corrected result

For a `1.4 M_sun` neutron star of radius `12 km`, `C = 0.172`, with the fluid Roche
coefficient and the Kerr prograde innermost stable orbit **[verified]**:

| `chi_BH` | `r_ISCO` | `q_max` |
|---|---|---|
| `0.0` | `6.00` | **`3.58`** |
| `0.5` | `4.23` | `6.05` |
| `0.7` | `3.39` | `8.42` |
| `0.9` | `2.32` | `14.89` |
| `0.99` | `1.45` | `30.0` |

**A non-spinning black hole can disrupt a neutron star, up to `q ~ 3.6`.** Version 0.1.0
of this file said it never could, at any mass ratio, and that was an artefact of
`C_t = 1`.

## Checked against the review that caught it

`KST` Eq. (14) gives the **mass-shedding** condition from an independent semi-analytic
treatment:

```
M_BH  <~  C_M(chi) M_sun  ( M_NS / 1.4 M_sun )^(-1/2)  ( R_NS / 10 km )^(3/2)
```

with `C_M(0) ~ 4.6`, `C_M(0.5) ~ 7.8`, `C_M(0.9) ~ 19`, `C_M(1) ~ 68`. At `12 km`
**[verified]**:

| `chi` | `KST` mass-shedding `q_max` | this file's disruption `q_max` |
|---|---|---|
| `0.0` | `4.32` | `3.58` |
| `0.5` | `7.32` | `6.05` |
| `0.9` | `17.8` | `14.9` |

**The two track each other and the ordering is right.** `KST` stress repeatedly that
"mass shedding is merely a necessary condition for tidal disruption", so the disruption
threshold must sit **below** the mass-shedding line, and it does, by `15` to `20 %` at
every spin **[verified]**. Version 0.1.0's numbers sat a factor of `4` below instead,
which is not a necessary-versus-sufficient gap but an error.

`KST` also state the qualitative result directly: prograde spin "is required for tidal
disruption by massive black holes with `M_BH >~ 5 M_sun` or `Q >~ 4`". **That is the
corrected `q_max(0) = 3.6`, not the old `0.95`.**

## What survives the correction, and what does not

| Claim | Status |
|---|---|
| a non-spinning black hole never disrupts, at any `q` | **withdrawn, it was wrong** |
| most neutron-star black-hole mergers are dark | **stands** |
| the threshold is a probe of the neutron-star radius | **stands**, with different numbers |
| black-hole spin extends the reach substantially | **stands** |

**The observed events are still predicted dark, but for a weaker reason.** GW200105 at
`q ~ 6` and GW200115 at `q ~ 4.7` both exceed `q_max(0) = 3.58`, so a non-spinning
primary gives nothing. But they now sit close enough that **modest spin would have been
enough**: `chi > 0.49` for GW200105 and `chi > 0.29` for GW200115 **[verified]**. Under
version 0.1.0's numbers they were far outside any plausible reach; they are not.

## It remains a nuclear-physics measurement

`q_max` scales as `R_NS^(3/2)` **[verified]**, so at `chi = 0` **[verified]**:

| `R_NS` | `C` | `q_max(0)` | `q_max(0.9)` |
|---|---|---|---|
| `11.0 km` | `0.188` | `3.14` | `13.1` |
| `12.0 km` | `0.172` | `3.58` | `14.9` |
| `13.5 km` | `0.153` | `4.27` | `17.8` |

`(13.5/11)^(3/2) = 1.360` reproduces the ratio exactly **[verified]**. The threshold no
longer straddles `q = 1` as version 0.1.0 claimed, but it does straddle the observed
population's mass ratios, which is the measurement that matters:
**whether a given event produces light depends on the radius at the tens-of-percent
level**, and `skills/knowledge/08_black_hole_astrophysics/tov_equation_and_maximum_masses.md`
bounds that radius.

## The zoo, and what each class buys

| Source | Prompt gamma rays | Kilonova | Afterglow |
|---|---|---|---|
| binary neutron star | if on axis | **yes, isotropic** | yes |
| neutron star, black hole | only if disrupted | only if disrupted | only if disrupted |
| binary black hole | no | no | no |

**Two asymmetries decide follow-up strategy.** The kilonova is quasi-isotropic and the
gamma-ray burst beamed, so most mergers are viewed off axis and **the kilonova is the
counterpart to plan for**, which is `NA` lesson (i). And the kilonova is faint, so it is
findable only nearby, which is the constraint quantified in
`counterpart_searches_and_the_galaxy_count.md`.

GRB 170817A makes the beaming concrete. Viewed `20` to `30 deg` off axis at `40 Mpc`, it
would have been undetectable at the typical short-burst redshift `z ~ 0.5`; the ratio of
squared distances to `2.9 Gpc` is `5.3e3` **[verified]**, so its isotropic-equivalent
output was thousands of times below an ordinary short burst.

## Inputs and output

Input: component masses, the black-hole spin component aligned with the orbit, and a
neutron-star radius. Output: whether ejecta exist. **The relevant spin is the aligned
component**, since it sets the innermost stable orbit; a misaligned spin of equal
magnitude does not help.

## Assumptions and domain of validity

`C_t = 2.42` is the fluid Roche value for an incompressible body. Real neutron stars are
compressible and relativistic, and numerical-relativity-calibrated fitting formulae
differ from this estimate; `KST` Sec. 3 is where those live and this file does not
reproduce them. **The lesson of the correction is that this coefficient must be carried,
not that `2.42` is exact.** `r_ISCO` is the test-mass Kerr value, right at large `q` and
degrading as `q` approaches one. `KST` Eq. (14) is a mass-shedding condition from an
incompressible-star analysis, so the agreement above is between two approximations, not
a validation of either against simulations.

## Conventions

`q = M_BH / M_NS >= 1`. `chi` is the dimensionless aligned black-hole spin, prograde
positive. `C_t` is the tidal-radius coefficient, `C` the neutron-star compactness. `KST`
denotes Kyutoku, Shibata & Taniguchi; `NA` Nicholl & Andreoni; `Corsi` the Frontiers
review.

## Failure modes

1. **Setting the tidal-radius coefficient to one.** It enters to the three-halves
   power: a factor of `3.77` in `q_max`, and it reversed this file's conclusion at
   version 0.1.0.
2. **Quoting `q_max` without the assumed neutron-star radius.** It scales as `R^(3/2)`.
3. **Confusing mass shedding with tidal disruption.** `KST` are emphatic that the first
   is necessary and not sufficient; the disruption threshold sits `15` to `20 %` below.
4. **Following up a neutron-star black-hole candidate without the mass ratio and spin.**
   At `q > 4` a non-spinning primary gives nothing, and at `q > 15` even `chi = 0.9`
   gives nothing.
5. **Reading `HasNS` as `HasCounterpart`.** Different questions; `NA` lesson (v) says the
   second is the one that matters.
6. **Using the total spin instead of the aligned component.**
7. **Expecting a gamma-ray burst.** Most systems are off axis; the kilonova is the
   isotropic channel.
8. **Concluding a dark neutron-star black-hole merger means no neutron star.** It may
   mean the star was swallowed whole, which is the expected outcome above `q_max`.

## Boundary of this source

`KST` is a `90000`-word review of black-hole-neutron-star coalescence, and this file uses
its Eq. (14) and its qualitative disruption statement only. **Its numerical-relativity
fitting formulae for the remnant disk mass and the ejecta mass, which are what an actual
counterpart brightness prediction needs, are not used here.** `Corsi` and `NA` review the
counterpart phenomenology and state which classes are expected to be bright; neither
writes down the disruption condition. Ejecta masses, kilonova radiative transfer,
r-process yields and jet structure are all outside this file.

## Source

Kyutoku, K., Shibata, M. and Taniguchi, K. (2021). "Coalescence of black hole-neutron
star binaries." *Living Rev. Relativ.* **24**, 5. arXiv:2110.06218. Eq. (14), Secs. 2.3,
3. **Open access.**

Corsi, A. *et al.* (2024). *Front. Astron. Space Sci.* **11**, 1386748. Secs. 2.1, 2.4.
Nicholl, M. and Andreoni, I. (2024). arXiv:2410.18274v1. Sec. 3, conclusions (i), (v).
**Both open access.** The Kerr innermost stable orbit is the standard Bardeen, Press &
Teukolsky result. See `references/sources.md`.
