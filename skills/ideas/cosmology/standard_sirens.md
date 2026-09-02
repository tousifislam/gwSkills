---
id: standard-sirens
title: The Hubble constant from sirens improves as the square root of the count, so the tension needs fifty events and the systematics of one
domain: cosmology
version: 0.1.0
status: partially-addressed
maturity: active-research
origin_type: white-paper
statement_strength: community-consensus
question: How many standard sirens are needed to adjudicate the Hubble tension, and which systematic stops the count from being the answer?
requires: [cosmological-propagation-and-standard-sirens, counterpart-searches-and-the-galaxy-count, the-distance-inclination-degeneracy-and-alert-vetting, hierarchical-population-inference, waveform-systematics-at-high-snr, sky-localization-and-the-informative-non-detection]
possible_routes: [counterpart sirens, dark sirens with galaxy catalogues, spectral sirens from the mass function, cross-correlation with large-scale structure]
software: [CHIMERA, bilby, cogwheel, gwsurrogate]
sources: [arXiv:2204.05434, arXiv:2306.13745]
checks: scripts/check_sirens.py
---

## Question

**Sirens measure distance without a ladder. How many are needed, and what stops them?**

## Why it matters

The Hubble tension is a disagreement of roughly `9 %` between early-universe and
late-universe determinations, at a significance that depends on whose systematics you
believe. **A siren measurement is independent of both**, which is why it is worth doing
even though it is currently the least precise of the three.

## The size of the gap

**The counting argument.** GW170817 gave `H_0` to about `14 %`. Statistical errors
combine as `1/sqrt(N)`, so reaching a target precision needs **[verified]**

| target | events needed |
|---|---|
| `10 %` | `2` |
| `5 %` | `8` |
| **`2 %`, enough to adjudicate a `9 %` tension** | **`49`** |
| `1 %` | `196` |

**Fifty counterpart events is the number**, and it is not obviously out of reach, which is
why the programme exists.

**And the counting argument is the easy part.** Three things break it.

**First, the distance-inclination degeneracy.**
[[the-distance-inclination-degeneracy-and-alert-vetting]] establishes that distance and
inclination are strongly correlated, and **the correlation is not reduced by loudness**,
so it does not average down in the way the `1/sqrt(N)` argument assumes unless the
inclination is independently constrained. For GW170817 it was, by the jet.

**Second, counterparts are rare and selected.**
[[counterpart-searches-and-the-galaxy-count]] establishes what a follow-up campaign costs.
**A counterpart-selected sample is not a fair sample of distance**, since brighter and
closer events are preferentially confirmed, and a distance-dependent selection is exactly
the systematic a distance measurement cannot tolerate.

**Third, a common waveform error does not average down.**
[[waveform-systematics-at-high-snr]] establishes this in general, and it applies here
with unusual force: **every event is analysed with the same waveform family, so a
systematic distance bias is common across the sample**, and combining `49` events reduces
the statistical error by `7` while leaving that bias untouched. **At `N = 49` a common
bias of `2 %` is already equal to the statistical error** **[verified]**, so the
measurement stops improving at exactly the count that makes it interesting.

**That third point is the one to carry away.** The siren programme's precision target and
its systematic floor coincide at the same number of events, which is not an accident: both
scale with the same `1/sqrt(N)` comparison, and it means **the fiftieth event is where
systematics work has to have been finished, not where it starts.**

## What is missing

1. **A distance systematic budget.** Calibration, waveform, and selection, quantified per
   event and with their correlations across events stated.
2. **Dark siren methods validated against counterpart sirens.** Dark sirens use galaxy
   catalogues instead of counterparts and are therefore not selected the same way, which
   addresses the second problem and introduces a catalogue-completeness problem.
3. **Spectral sirens.** Using features in the mass distribution as a distance ladder
   requires [[hierarchical-population-inference]] and inherits every caution in it.

## Possible routes

| Route | Systematic it avoids | Systematic it adds |
|---|---|---|
| Counterpart sirens | none | selection, inclination |
| Dark sirens | counterpart selection | catalogue incompleteness |
| Spectral sirens | counterparts entirely | mass function evolution with redshift |
| Cross-correlation with structure | counterparts | clustering bias |

**None of the four avoids the common waveform systematic**, because all four use the same
distance estimate from the same models.

## How you would know you succeeded

A siren `H_0` with a total error below `2 %` in which the systematic contribution is
stated separately and is shown to be uncorrelated across events, or correlated and bounded.

## Epistemic status

Standard sirens and the expansion rate are the LISA cosmology white paper's
[**community-consensus**], as is Cosmic Explorer's cosmology case. **The event counts,
the coincidence between the `2 %` target and the `N = 49` point at which a `2 %` common
bias equals the statistical error, and the conclusion that the systematic floor and the
precision target arrive together are derived here.** The `14 %` starting precision is the
GW170817 figure and the scaling assumes each subsequent event is comparably informative,
which favours the optimistic side.

## Sources

Auclair, P. *et al.* (2023). arXiv:2204.05434. **Open access.**

Evans, M. *et al.* (2023). arXiv:2306.13745. **Open access.**
