---
id: intermediate-mass-black-holes
title: The intermediate-mass range merges at exactly the frequencies nothing observes, and a white dwarf can only be torn apart by a hole inside it
domain: astrophysics
version: 0.1.0
status: open
maturity: established-open-problem
origin_type: white-paper
statement_strength: community-consensus
question: Where are the intermediate-mass black holes, and which observation would find them given that their mergers peak in the band between the two existing instruments?
requires: [seeds-and-the-high-redshift-growth-problem, core-collapse-and-evaporation, star-cluster-dynamics, massive-black-hole-mass-measurements, what-emits-light-and-what-does-not, innermost-circular-orbit, gw-frequency-bands, hierarchical-black-hole-growth]
possible_routes: [a decihertz observatory, white dwarf tidal disruption as an electromagnetic probe, dwarf galaxy dynamics, intermediate mass ratio inspirals into massive black holes]
software: [Rapster, fastcluster_open, cBHBd, gwGenealogy]
sources: [arXiv:1903.08144, arXiv:1902.06612]
checks: scripts/check_imbh.py
---

## Question

Black holes of `1e2` to `1e5` solar masses are predicted, barely observed, and central
to the seed problem. What would settle it?

## Why it matters

`massive_black_hole_seeds.md` derives that a light seed reaching `1e9` solar masses by
redshift seven needs a `95 %` duty cycle since the Big Bang. The seeds themselves are
intermediate-mass black holes, so the seed question is answered by finding them, and they
are the hardest black holes to detect by any means.

## The size of the gap

Their mergers land in the band no instrument covers. The gravitational-wave frequency at
the innermost stable circular orbit ([[innermost-circular-orbit]]) is
`f = c^3/(6^(3/2) pi G M)`, which is `4397` Hz for one solar mass, so

| total mass | `f_ISCO` | observed by |
|---|---|---|
| `1e2` solar masses | `44` Hz | ground-based |
| `1e3` | `4.4` Hz | nothing |
| `1e4` | `0.44` Hz | nothing |
| `1e5` | `0.044` Hz | LISA, at its edge |

The two decades in the middle of the intermediate-mass range merge at frequencies no
instrument observes. Three other routes reach the same decihertz gap:
`../fundamental_physics/ultralight_fields.md` from superradiance,
`../cosmology/primordial_black_holes.md` from redshifted high-redshift mergers, and
`dense_cluster_dynamics.md` from formation-channel eccentricity. Here the route is the
most direct, because the missing band is where the sources are.

The boson-mass coincidence follows from the same scaling.
`../fundamental_physics/ultralight_fields.md` derives that the unreached boson mass range
`1.3e-15` to `1.3e-12` eV corresponds to black holes of `1e2` to `1e5` solar masses,
because `mu ~ 1/M`, which is this mass range. One missing population blocks two unrelated
physics programmes.

Checked in `scripts/check_imbh.py`: `check_the_isco_frequency_formula`,
`check_intermediate_masses_land_in_the_unobserved_band`,
`check_the_gap_spans_two_decades_in_mass`, `check_the_boson_mass_coincidence_is_the_same_mass_range`.

## White dwarf tidal disruption

A white dwarf passing near a black hole is either torn apart outside the innermost stable
orbit, producing a flare, or swallowed whole.
`skills/knowledge/11_multimessenger/what_emits_light_and_what_does_not.md` gives the
condition, `q < (C_t/(C r_ISCO))^(3/2)` with `C` the compactness of the star. Applied to a
white dwarf rather than a neutron star:

| star | compactness `C` | `q_max` | disrupted only by |
|---|---|---|---|
| Neutron star, `1.4` solar masses, `12` km | `0.172` | `3.58` | `M < 5.0` solar masses |
| White dwarf, `0.6` solar masses, `1e4` km | `8.9e-5` | `3.07e5` | `M < 1.8e5` solar masses |
| White dwarf, `1.0` solar masses, `5500` km | `2.7e-4` | `5.8e4` | `M < 5.8e4` solar masses |

A white dwarf can be disrupted only by a black hole below about `2e5` solar masses,
because a heavier hole has an innermost stable orbit outside the tidal radius and
swallows it whole. White dwarf tidal disruption is therefore a selective probe of
intermediate-mass black holes: the event class cannot occur around a supermassive black
hole. The result is the tidal condition of
`skills/knowledge/11_multimessenger/what_emits_light_and_what_does_not.md` evaluated at a
different compactness.

Checked in `scripts/check_imbh.py`: `check_the_tidal_expression_reproduces_the_neutron_star_case`,
`check_a_white_dwarf_is_disrupted_only_by_an_intermediate_mass_hole`.

The white paper adds the observational consequence: such events give advance warning of
the electromagnetic flare by weeks or more, and the gravitational-wave signal supplies
the masses and the black hole spin, which no flare alone can.

## What is missing

1. **An instrument between `0.1` and `10` Hz.**
2. **A rate prediction that is not dominated by the occupation fraction.** How many dwarf
   galaxies host one is the uncertainty, and it is the same quantity
   `massive_black_hole_seeds.md` identifies as the cleanest seed discriminator: two open
   problems, one unmeasured number.
3. **Wandering intermediate-mass black holes.** The white paper notes they are predicted
   in massive galaxy haloes as well as in dwarf galaxies, where there is neither gas to
   accrete nor a stellar system to perturb, so they are electromagnetically invisible and
   detectable only when they merge or disrupt something.

## Possible routes

- **A decihertz observatory**, which addresses item 1 and, through it, the decihertz gap
  that recurs across `../fundamental_physics/ultralight_fields.md`,
  `../cosmology/primordial_black_holes.md` and `dense_cluster_dynamics.md`.
- **White dwarf tidal disruption**, selective by the argument above, and observable now
  with transient surveys and later with gravitational waves.
- **Dwarf galaxy dynamics**, electromagnetic, and hard for the reasons the white paper
  gives.
- **Intermediate mass ratio inspirals into massive black holes**, which are in the LISA
  band and whose modelling is the subject of
  `../waveform_modelling/intermediate_mass_ratio_gap.md`.

## How you would know you succeeded

A measured mass function of black holes between `1e2` and `1e5` solar masses, from mergers
or from disruptions, with the occupation fraction of low-mass hosts constrained rather
than assumed.

## Epistemic status

That intermediate-mass black holes are predicted, poorly observed, and that LISA will
detect their mergers is the white paper's [community-consensus], as is the case for
white dwarf disruption as an intermediate-mass probe with weeks of advance warning.
Derived here, not in the sources: the `f_ISCO` table and its coincidence with the
unobserved band, the link to three other routes to the decihertz gap, the coincidence
with the superradiance mass range, and the white dwarf disruption limit of `1.8e5` solar
masses computed from the tidal condition in
`skills/knowledge/11_multimessenger/what_emits_light_and_what_does_not.md`. The disruption
limit uses the non-spinning innermost stable orbit; prograde spin raises it, as it does
for the neutron star case that file records.

## Sources

Bellovary, J., Brooks, A., Colpi, M., Eracleous, M., Holley-Bockelmann, K. *et al.*
(2019). *Where are the Intermediate Mass Black Holes?* arXiv:1903.08144. Open access.

Eracleous, M., Gezari, S., Sesana, A., Bogdanovic, T., MacLeod, M. *et al.* (2019).
*An Arena for Multi-Messenger Astrophysics: Inspiral and Tidal Disruption of White Dwarfs
by Massive Black Holes*. arXiv:1902.06612. Open access.
