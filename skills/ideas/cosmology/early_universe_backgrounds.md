---
id: early-universe-backgrounds
title: Every cosmological background sits underneath an astrophysical one, so the problem is separation and not sensitivity
domain: cosmology
version: 0.1.0
status: open
maturity: established-open-problem
origin_type: white-paper
statement_strength: community-consensus
question: Can a primordial background be separated from the astrophysical foreground that covers it in every band, and which discriminator does the separating?
requires: [stochastic-background-detection, cmb-and-inflationary-background, hellings-downs-correlation, overlapping-lisa-sources, merger-rate-densities]
possible_routes: [spectral shape separation, anisotropy, non-Gaussianity and the popcorn statistic, subtracting resolved sources, cross-correlation between detectors]
software: [pycbc, bilby]
sources: [arXiv:2204.05434]
checks: scripts/check_backgrounds.py
---

## Question

Three bands, three cosmological backgrounds, three astrophysical foregrounds on top of
them. What tells them apart?

## Why it matters

The cosmological backgrounds are the only direct probe of the universe before
recombination other than the microwave background, and they reach energy scales the
microwave background cannot. In every band the limiting factor is a foreground rather
than an instrument, so "improving the measurement" means improving the separation.

## The size of the gap

The pairing, band by band:

| band | cosmological target | astrophysical foreground on top of it |
|---|---|---|
| Nanohertz | cosmic strings, phase transitions at the QCD scale | massive black hole binaries |
| Millihertz | electroweak phase transition, cosmic strings | unresolved galactic binaries |
| Hectohertz | inflationary, exotic | unresolved compact binary mergers |

In each row the foreground is louder than the target, and in the millihertz row it is
clearly so: `../data_analysis/overlapping_lisa_sources.md` derives that the galactic
confusion foreground extends to `1.09` mHz, and `phase_transitions.md` derives that an
electroweak transition peaks near `1.7e-4` Hz. The main cosmological target in the LISA
band sits an order of magnitude inside the foreground.

Four discriminators exist, of unequal strength:

| Discriminator | Cosmological | Astrophysical | Strength |
|---|---|---|---|
| Spectral shape | model dependent power law | model dependent power law | weak, they overlap |
| Isotropy | isotropic | the galaxy is a disc | strong |
| Gaussianity | Gaussian by construction | a sum of discrete sources, so intermittent | strong at low duty cycle |
| Correlation between detectors | present | present | none, it separates signal from noise, not signal from signal |

**Isotropy** is the strongest and the least used. A cosmological background is isotropic
to the level of primordial perturbations, roughly `1e-5`; the galactic foreground traces a
disc and is anisotropic at order unity. That is five orders of magnitude of contrast, and
measuring it needs no better instrument, only a mission long enough for the antenna
pattern to sweep the sky, which LISA's annual motion supplies.

**Non-Gaussianity** is the second. An astrophysical background made of discrete events is
not Gaussian when the events do not overlap; it becomes Gaussian only in the confusion
limit. The two discriminators are complementary: where the foreground is confused it is
Gaussian and the popcorn statistic fails, but a confused foreground is also dense, which
is where the anisotropy is largest.

Checked in `scripts/check_backgrounds.py`: `check_the_isotropy_contrast`,
`check_the_spectral_discriminator_is_the_weak_one`,
`check_the_electroweak_target_is_inside_the_foreground`,
`check_gaussianity_and_anisotropy_are_complementary`.

## What is missing

1. **An anisotropy-based separation applied to a real data set.** The formalism exists and
   the application does not.
2. **A foreground model good enough to subtract rather than merely characterise.** For the
   hectohertz band this means the merger rate to high redshift,
   [[merger-rate-densities]], which is itself uncertain by a factor of a few.
3. **A statement of what a null result excludes.** A bound on the total background is a
   bound on the sum, so it constrains a cosmological model only after the astrophysical
   part is subtracted, with its own uncertainty.

## Possible routes

- **Anisotropy**, the strongest and least developed.
- **Non-Gaussianity**, complementary to it by construction.
- **Spectral separation**, standard and weak.
- **Subtracting resolved sources**, which is the global fit again and improves the
  hectohertz case most.

## How you would know you succeeded

An upper limit or detection of a cosmological background in which the astrophysical
contribution is separated by an observable other than its assumed spectral index, with the
separation demonstrated on injected data containing both.

## Epistemic status

Stochastic backgrounds and their astrophysical contamination are the LISA cosmology white
paper's [community-consensus]. Derived here, not in the source: the band-by-band pairing
table, the placement of the electroweak target an order of magnitude inside the galactic
foreground of `../data_analysis/overlapping_lisa_sources.md`, the ranking of the four
discriminators, the five orders of magnitude of isotropy contrast, and the
complementarity between anisotropy and non-Gaussianity.

## Sources

Auclair, P. *et al.* (2023). arXiv:2204.05434. Open access.
