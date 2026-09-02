---
id: what-emits-light-and-what-does-not
title: A non-spinning black hole cannot disrupt a neutron star, so most neutron-star black-hole mergers are dark
layer: 11_multimessenger
version: 0.1.0
maturity: provisional
primary_source: Corsi et al. (2024), Front. Astron. Space Sci. 11, 1386748; Nicholl & Andreoni (2024), arXiv:2410.18274
source_equations: []
requires:
  - tov-equation-and-maximum-masses
used_by:
  - counterpart-searches-and-the-galaxy-count
checks:
  - scripts/check_followup.py
---

## Purpose

Follow-up costs telescope time, and the first decision is whether a counterpart can
exist at all. `NA` state the conclusion as lesson (v): "most NSBH sources will likely be
EM-faint." **That is a statement with a sharp derivation behind it, and the derivation
turns out to be a probe of the neutron-star equation of state.** This file gives it, and
sets out what each source class can and cannot produce.

## The condition

A neutron-star black-hole merger produces light only if the neutron star is torn apart
**outside** the black hole's innermost stable circular orbit. Inside it, the star is
swallowed whole and there is no ejecta, no disk, and no emission. Tidal disruption
occurs near

```
r_tidal  ~  R_NS ( M_BH / M_NS )^(1/3)
```

and in units of `G M_BH / c^2` this is

```
r_tidal / (G M_BH / c^2)  =  (1 / C)  q^(-2/3)
```

where `C = G M_NS / (R_NS c^2)` is the neutron-star compactness and `q = M_BH / M_NS`.
Disruption requires this to exceed `r_ISCO(chi)`, giving

```
q  <  ( 1 / ( C  r_ISCO(chi) ) )^(3/2)
```

## The result

For a `1.4 Msun` neutron star of radius `12 km`, `C = 0.172`, with the Kerr prograde
innermost stable orbit **[verified]**:

| `chi_BH` | `r_ISCO` | maximum `q` for disruption |
|---|---|---|
| **`0.0`** | `6.00` | **`0.95`** |
| `0.5` | `4.23` | `1.61` |
| `0.7` | `3.39` | `2.24` |
| `0.9` | `2.32` | `3.96` |
| `0.99` | `1.45` | `7.97` |

**A non-spinning black hole gives `q_max = 0.95`, which is less than one.** Since the
black hole is by definition the heavier object, **a non-spinning black hole never
disrupts a neutron star**, at any mass ratio. Emission from a neutron-star black-hole
merger requires black-hole spin, and even at `chi = 0.9` it requires `q < 4`, so a
black hole heavier than about `5.5 Msun` produces nothing.

The two confident neutron-star black-hole detections, GW200105 and GW200115, had mass
ratios near `6` and `5`. **Both were predicted dark and both were dark.**

## Why this is a nuclear-physics measurement

The condition depends on the compactness, which depends on the radius, which is the
quantity the equation of state controls **[verified]**:

| `R_NS` | `C` | `q_max` at `chi = 0` | `q_max` at `chi = 0.9` |
|---|---|---|---|
| `11.0 km` | `0.188` | `0.84` | `3.47` |
| `12.0 km` | `0.172` | `0.95` | `3.96` |
| `13.5 km` | `0.153` | `1.14` | `4.72` |

**At `13.5 km` a non-spinning black hole can just disrupt; at `12 km` it cannot.** The
threshold sits inside the range of radii the equation of state permits, which
`knowledge/08_black_hole_astrophysics/tov_equation_and_maximum_masses.md` bounds. So the
*fraction of neutron-star black-hole mergers that produce counterparts* is a measurement
of the neutron-star radius, and a population of dark ones is data, not a null result.

## The zoo, and what each class buys

| Source | Prompt gamma rays | Kilonova | Afterglow | Notes |
|---|---|---|---|---|
| binary neutron star | if on axis | **yes, isotropic** | yes | the GW170817 case |
| neutron star, black hole | only if disrupted | only if disrupted | only if disrupted | see above |
| binary black hole | no | no | no | barring exotic environments |

**Two asymmetries decide follow-up strategy.** The kilonova is quasi-isotropic and the
gamma-ray burst is beamed, so `NA` lesson (i) follows: most mergers are viewed off axis
and **the kilonova, not the burst, is the counterpart to plan for**. And the kilonova is
faint, so it is only findable nearby, which is the constraint quantified in
`counterpart_searches_and_the_galaxy_count.md`.

GRB 170817A makes the beaming concrete. Viewed `20` to `30 deg` off axis at `40 Mpc`,
its flux was so low that **it would have been undetectable at the typical short
gamma-ray burst redshift `z ~ 0.5`**. Taking `2.9 Gpc` for that redshift, the ratio of
squared distances is `5.3e3` **[verified]**, so its isotropic-equivalent output was
thousands of times below an ordinary short burst. The event was detectable in gamma rays
only because it was `70` times closer than the population it belongs to.

## Inputs and output

Input: component masses, the black-hole spin component aligned with the orbit, and a
neutron-star radius or equation of state. Output: whether ejecta exist, and roughly how
much. **The relevant spin is the aligned component**, because it is what sets the
innermost stable orbit; an equally large misaligned spin does not help.

## Assumptions and domain of validity

`r_tidal` is the Newtonian order-of-magnitude estimate with the coefficient set to one;
fitting formulae calibrated on numerical-relativity simulations shift `q_max` by tens of
percent and do not change the sign of the `chi = 0` conclusion. `r_ISCO` is the test-mass
Kerr value, which is the right limit at large `q` and degrades as `q` approaches one,
exactly where the condition is marginal. **The result is therefore a sharp statement in
the regime where mergers are actually observed, `q > 3`, and a rough one at `q ~ 1`.**
The tabulated radii assume a `1.4 Msun` neutron star.

## Conventions

`q = M_BH / M_NS >= 1`. `chi` is the dimensionless aligned spin of the black hole,
prograde positive. `C` is compactness in geometric units. `NA` denotes Nicholl &
Andreoni, `Corsi` the Frontiers review.

## Failure modes

1. **Following up a neutron-star black-hole candidate without checking the mass ratio
   and spin.** At `q > 4` there is nothing to find unless the black hole is spinning
   near extremal.
2. **Reading `HasNS` as `HasCounterpart`.** They are different questions, and `NA`
   lesson (v) says the second is the one that matters. `HasRemnant` is closer but is
   computed from the same low-latency data with its own assumptions.
3. **Using the total spin instead of the aligned component.** A misaligned spin does not
   shrink the innermost stable orbit in the way that matters here.
4. **Expecting a gamma-ray burst.** Most systems are viewed off axis; the kilonova is the
   isotropic channel. Planning a search around the burst is planning for the rare case.
5. **Concluding a dark neutron-star black-hole merger means no neutron star.** It may
   mean the neutron star was swallowed whole, which is the expected outcome.
6. **Treating a non-detection of a kilonova as an equation-of-state constraint without
   the search depth.** The constraint requires knowing the search would have found it;
   see `counterpart_searches_and_the_galaxy_count.md` failure mode 3.
7. **Assuming a binary black hole cannot produce light.** It cannot in vacuum. In a gas
   disk it might, and `knowledge/05_environmental_effects/environmental_dephasing.md`
   is where the environmental case lives. The candidate association with GW190521 was
   never confirmed, and the localization was hundreds of square degrees.

## Boundary of this source

`Corsi` and `NA` review the counterpart phenomenology and state which classes are
expected to be bright. **Neither writes down the disruption condition, neither notes
that a non-spinning black hole fails it at every mass ratio, and neither connects the
threshold to the neutron-star radius.** Those are derived here from the Kerr innermost
stable orbit and the tidal radius. The reviews do not cover ejecta masses, kilonova
radiative transfer, r-process yields, or the jet structure that the GW170817 afterglow
constrained, all of which are their own literatures.

## Source

Corsi, A. *et al.* (2024). "Multi-messenger astrophysics of black holes and neutron
stars as probed by ground-based gravitational wave detectors: from present to future."
*Front. Astron. Space Sci.* **11**, 1386748. Secs. 2.1, 2.2, 2.4. **Open access.**

Nicholl, M. and Andreoni, I. (2024). arXiv:2410.18274v1. Sec. 3, conclusions (i), (v).
**Open access.** The Kerr innermost stable orbit is the standard Bardeen, Press &
Teukolsky result. See `references/sources.md`.
