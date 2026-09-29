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

Primordial black holes look like astrophysical ones. What breaks the tie?

## Why it matters

Primordial black holes are a dark matter candidate and a probe of primordial
perturbations, and most claimed signatures are population statements that an
astrophysical model can also produce. The useful work is identifying signatures that are
not population statements.

## The size of the gap

Three proposed signatures, of which only one is decisive.

**Subsolar mass: decisive.** [[chandrasekhar-limit-and-degenerate-stars]] establishes the
`1.4` solar mass limit for a degenerate star, and [[tov-equation-and-maximum-masses]] the
neutron star maximum. Stellar evolution produces no black hole below about one solar
mass, by an argument independent of any population model. A confirmed subsolar compact
object is therefore either primordial or a failure of stellar physics, with no third
option and no statistics involved. It is the only clean test of the three.

**High redshift: nearly decisive.** Primordial black holes exist before the first stars.
A merger at a redshift beyond star formation, `z > 30` or so, cannot be astrophysical.
The difficulty is instrumental: the observed frequency scales as `1/(1+z)`, so a
`30 + 30` solar mass merger at `z = 30` is redshifted by a factor of `31`, moving a `100`
Hz signal to `3.2` Hz, below the ground-based band and into the decihertz gap where no
detector operates. `../fundamental_physics/ultralight_fields.md` reaches the same gap from
superradiance and `../astrophysics/multiband_binary_evolution.md` from formation channels.

**The spin distribution: not decisive.** Primordial black holes are predicted to have low
spin, as are several astrophysical channels. This is a population statement competing
with population statements.

Checked in `scripts/check_primordial.py`: `check_the_subsolar_signature_needs_no_population_model`,
`check_the_high_redshift_signature_falls_into_the_decihertz_gap`.

## The structural point

One signature is decisive, one would be but falls in the decihertz gap, and one is
statistical, and the field's effort is roughly inverted with respect to that. A single
subsolar detection ends the argument; a thousand ordinary detections with low spins do
not, because none of them excludes the astrophysical alternative. The allocation of
effort should follow from the structure of the inference, not from the size of the
samples.

Checked in `scripts/check_primordial.py`: `check_no_number_of_statistical_detections_substitutes`.

## What is missing

1. **Subsolar search sensitivity at the low-mass end.** The template bank grows steeply as
   the mass falls, because the signal lengthens, and the search is computationally rather
   than physically limited.
2. **Any detector in the decihertz band**, needed for the high-redshift signature above
   and for the superradiance and formation-channel problems cited with it.
3. **A rate prediction that is not a free function.** The primordial merger rate depends on
   the mass function and the clustering, both of which are model inputs, so
   [[merger-rate-densities]] cannot currently be used to exclude the scenario.

## How you would know you succeeded

A confirmed compact object below one solar mass, or a merger at a redshift beyond star
formation. Any other evidence shifts a posterior without excluding the astrophysical
alternative.

## Epistemic status

Primordial black holes are named by the LISA cosmology white paper
[community-identified-opportunity]. The Chandrasekhar and TOV limits are established
in `skills/knowledge/08_black_hole_astrophysics/`. Derived here, not in the source: the
classification of the three signatures by whether they are individually decisive, the
redshifting calculation placing the high-redshift signature in the decihertz gap, and the
observation that the field's effort is inverted with respect to the decisiveness of the
signatures; the last is [agent-generated-hypothesis].

## Sources

Auclair, P. *et al.* (2023). arXiv:2204.05434. Open access.
