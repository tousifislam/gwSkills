---
id: primordial-black-holes
title: One subsolar detection settles it, and no accumulation of ordinary detections ever will
domain: cosmology
version: 0.1.0
status: open
maturity: active-research
origin_type: white-paper
statement_strength: community-identified-opportunity
question: Which observation would establish a primordial origin for a black hole, given that mass and spin arguments are statistical and the population overlaps entirely with the astrophysical one?
requires: [chandrasekhar-limit-and-degenerate-stars, tov-equation-and-maximum-masses, merger-rate-densities, formation-channels, hierarchical-population-inference, seeds-and-the-high-redshift-growth-problem]
possible_routes: [subsolar mass searches, high redshift mergers before star formation, the spin distribution, the mass function in the pair-instability gap]
software: [pycbc, bilby, cBHBd]
sources: [arXiv:2204.05434]
checks: scripts/check_primordial.py
---

## Question

**Primordial black holes look like astrophysical ones. What breaks the tie?**

## Why it matters

Primordial black holes are a dark matter candidate and a probe of primordial
perturbations, and **most claimed signatures are population statements that an
astrophysical model can also produce.** Identifying the signatures that are not
population statements is the useful work.

## The size of the gap

**Three proposed signatures, and only one of them is decisive.**

**Subsolar mass. Decisive.** [[chandrasekhar-limit-and-degenerate-stars]] establishes the
`1.4` solar mass limit for a degenerate star, and [[tov-equation-and-maximum-masses]] the
neutron star maximum. **Stellar evolution produces no black hole below about one solar
mass, by an argument that does not depend on any population model.** A confirmed subsolar
compact object is therefore either primordial or a failure of stellar physics, and **there
is no third option and no amount of statistics involved.** This is the only clean test in
the file.

**High redshift. Nearly decisive.** Primordial black holes exist before the first stars.
A merger at a redshift beyond star formation, `z > 30` or so, cannot be astrophysical.
**The difficulty is entirely instrumental**: the observed frequency scales as `1/(1+z)`,
so a `30 + 30` solar mass merger at `z = 30` is redshifted by a factor of `31`
**[verified]**, moving a `100` Hz signal to `3.2` Hz, below the ground-based band and into
the gap where no detector operates. **The signature that would be decisive falls exactly in
the decihertz gap**, which is the same conclusion `../fundamental_physics/ultralight_fields.md`
reaches from superradiance and `../astrophysics/multiband_binary_evolution.md` from
formation channels.

**The spin distribution. Not decisive.** Primordial black holes are predicted to have low
spin. So do several astrophysical channels. **This is a population statement and it
competes with population statements.**

## The structural point

**One signature is decisive, one would be but falls in the decihertz gap, and one is
statistical, and the field's effort is roughly inverted with respect to that.** A single subsolar detection ends
the argument; a thousand ordinary detections with low spins do not, because the
astrophysical alternative is not excluded by any of them. **The correct allocation follows
from the structure of the inference and not from the size of the samples.**

## What is missing

1. **Subsolar search sensitivity at the low-mass end.** The template bank grows steeply as
   the mass falls, because the signal lengthens, and the search is computationally rather
   than physically limited.
2. **Any detector in the decihertz band**, which is item two above and recurs in three
   independent directories of this repository.
3. **A rate prediction that is not a free function.** The primordial merger rate depends on
   the mass function and the clustering, both of which are model inputs, so
   [[merger-rate-densities]] cannot currently be used to exclude the scenario.

## How you would know you succeeded

A confirmed compact object below one solar mass, or a merger at a redshift beyond star
formation. Anything else shifts a posterior and settles nothing.

## Epistemic status

Primordial black holes are named by the LISA cosmology white paper
[**community-identified-opportunity**]. The Chandrasekhar and TOV limits are established
in `skills/knowledge/08_black_hole_astrophysics/`. **The classification of the three
signatures by whether they are individually decisive, the redshifting calculation placing
the high-redshift signature in the decihertz gap, and the observation that the field's
effort is inverted with respect to the decisiveness of the signatures are derived here**;
the last is [**agent-generated-hypothesis**].

## Sources

Auclair, P. *et al.* (2023). arXiv:2204.05434. **Open access.**
