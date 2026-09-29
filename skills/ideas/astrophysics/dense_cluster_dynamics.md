---
id: dense-cluster-dynamics
title: Dynamical formation is identified by eccentricity and spin, and both are erased before the signal arrives
domain: astrophysics
version: 0.1.0
status: open
maturity: active-research
origin_type: white-paper
statement_strength: community-identified-opportunity
question: Which observable survives from the dynamical assembly of a binary to the frequency band where it is detected?
requires: [dynamical-hardening-and-gw-crossover, star-cluster-dynamics, eccentricity-evolution, formation-channels, hierarchical-black-hole-growth, merger-rate-densities, hierarchical-population-inference]
possible_routes: [millihertz eccentricity, spin misalignment distributions, the mass function above the pair-instability gap, cluster-resolved rates from host association]
software: [Rapster, fastcluster_open, cBHBd, precession]
sources: [arXiv:2203.06016]
checks: scripts/check_cluster_signatures.py
---

## Question

Dynamical and isolated formation produce different binaries. Do they produce different
signals?

## Why it matters

The formation-channel question is the main astrophysical use of the observed population,
and it is asked of quantities that the inspiral erases. Which signatures survive, and in
which band, decides whether a channel is measured or argued.

## The size of the gap

Three proposed discriminators, and what happens to each:

| Signature | Dynamical prediction | What erases it |
|---|---|---|
| Eccentricity | non-zero at formation | [[eccentricity-evolution]]: circularises as the binary hardens |
| Spin misalignment | isotropic | nothing, but it is weakly measured |
| Mass above the gap | present, via repeated merger | [[hierarchical-black-hole-growth]]: requires retention |

**Eccentricity** is the cleanest discriminator and the first to decay. Integrating Peters'
circularisation from `e = 0.9` at `1` mHz:

| band | frequency | eccentricity |
|---|---|---|
| LISA | `10` mHz | `0.60` |
| between | `1` Hz | `0.010` |
| ground-based | `10` Hz | `8.8e-4` |

The eccentricity is `0.60` where there is no detector and `9e-4` where there is one, a
suppression of `675` between the two bands. At small eccentricity the decay is
`e ~ f^(-19/18)`, slightly faster than inverse frequency, and a smaller formation
eccentricity makes it worse: `e = 0.1` at `1` mHz leaves `6e-6`. The conclusion therefore
does not assume an extreme formation eccentricity. [[dynamical-hardening-and-gw-crossover]]
places the handover from three-body hardening to gravitational-radiation decay far below
the ground-based band. The signature exists in the millihertz band and is measured in the
hundred-hertz band, which is the strongest astrophysical argument for
[[multiband-binary-evolution]].

Spin misalignment survives but is weak. Isotropic spins are the dynamical prediction
and aligned spins the isolated one, and the discriminating power comes from the effective
inspiral spin, a single number combining both spins and both tilts.
[[hierarchical-population-inference]] is the framework, and the caution of
[[waveform-systematics-at-high-snr]] applies: a common waveform error across the
population does not average down, and the spin distribution is inferred from the
population average that a common error biases.

Mass above the gap survives and is contingent. [[hierarchical-black-hole-growth]]
establishes that retention rules out globular clusters on kinematic grounds, so a gap-mass
detection is evidence for a dense environment, not for dynamics generically.

Checked in `scripts/check_cluster_signatures.py`: `check_eccentricity_at_the_two_bands`,
`check_the_asymptotic_scaling`, `check_a_smaller_initial_eccentricity_is_worse`.

## What is missing

1. **Eccentricity measurement in the millihertz band**, where the eccentricity exists.
2. **A population-level spin analysis with waveform systematics included.** None exists.
3. **A rate prediction that separates the cluster model from the delay time.**
   [[merger-rate-densities]] gives the framework; the same degeneracy as
   [[massive-black-hole-seeds]] applies, where the predicted rate is the product of a
   formation model and a delay distribution.

## Possible routes

- **Millihertz eccentricity**, which is [[multiband-binary-evolution]].
- **Spin misalignment distributions**, available now and systematics-limited.
- **The mass function above the gap**, contingent on retention.
- **Host association**, which would resolve the environment directly and requires a
  counterpart that these sources do not produce.

## How you would know you succeeded

A branching fraction between dynamical and isolated formation, with the waveform
systematic included in the error budget, and a stated dependence on the delay-time
distribution rather than an assumed one.

## Epistemic status

Dense cluster dynamics and formation channels are named by the LISA astrophysics white
paper [community-identified-opportunity]. Derived here, not in the source: the eccentricity
table, the `f^(-19/18)` small-eccentricity scaling, the organisation by which signatures
survive to which band, the identification of eccentricity as both the cleanest and the
most perishable discriminator, and the observation that the spin discriminator is inferred
from the population average that a common waveform error biases.

## Sources

Amaro-Seoane, P. *et al.* (2023). arXiv:2203.06016. Open access.
