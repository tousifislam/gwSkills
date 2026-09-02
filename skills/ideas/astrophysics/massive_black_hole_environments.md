---
id: massive-black-hole-environments
title: The final parsec is an astrophysics problem whose failure mode is a waveform systematic
domain: astrophysics
version: 0.1.0
status: open
maturity: established-open-problem
origin_type: white-paper
statement_strength: community-consensus
question: How does a massive black hole pair reach the separation where gravitational radiation takes over, and does the mechanism leave a measurable trace in the waveform?
requires: [massive-black-hole-binaries, dynamical-friction-and-accretion, environmental-dephasing, bondi-accretion-and-nuclear-length-scales, massive-black-hole-growth, environmental-effects-in-waveforms, hellings-downs-correlation]
possible_routes: [eccentricity as a tracer of the hardening mechanism, environmental dephasing measurement, the pulsar timing background spectrum shape, electromagnetic counterparts of massive black hole mergers]
software: [Rapster, cBHBd]
sources: [arXiv:2203.06016]
checks: scripts/check_environments_mbh.py
---

## Question

**Something removes the angular momentum between a parsec and gravitational-radiation
decay. What, and does it leave a signature?**

## Why it matters

**Two fields need the answer and they are not talking about the same measurement.**
Astrophysics needs it because the merger rate depends on it entirely. Waveform modelling
needs it because whatever hardens the binary is still present when it radiates, and
[[environmental-dephasing]] establishes that a residual environment enters the phase at
large negative post-Newtonian order.

## The size of the gap

**The final parsec.** Dynamical friction ([[dynamical-friction-and-accretion]]) is
efficient at large separations and stalls when the pair has ejected the stars able to
interact with it. Gravitational radiation is efficient at small separations. **Between
them is a range where neither works well**, and closing it requires a mechanism: a
non-spherical potential that refills the loss cone, a gas disc, or a third black hole.

**The observational consequence is a spectrum, not a rate.** Each mechanism leaves a
different imprint on the low-frequency end of the pulsar timing background, because a
population hardened by stars or by gas does not have the pure `f^(-2/3)` characteristic
strain of a population driven by gravitational radiation alone. **The shape of the
spectrum at the low-frequency end is the measurement**, and [[hellings-downs-correlation]]
is what establishes that the signal is gravitational in the first place.

**And the residual environment is a waveform systematic.** This is the connection this
file exists to make. If gas hardened the binary, gas is present during the LISA-band
inspiral. [[environmental-effects-in-waveforms]] establishes that such a term is
**exactly degenerate with a modified-gravity dipole** at the corresponding
post-Newtonian order. **So the astrophysical uncertainty about the final parsec propagates
directly into the fundamental-physics error budget**, and the two communities currently
carry it as an uncertainty in different quantities without reconciling them.

## What is missing

1. **A prediction of the residual gas density at LISA-band separations**, given each
   hardening mechanism. Without it the degeneracy above cannot be bounded, only noted.
2. **The delay-time distribution**, which multiplies every predicted rate and is the same
   missing quantity as in [[massive-black-hole-seeds]] and [[dense-cluster-dynamics]].
   **Three independent open problems in this directory are blocked on one unmeasured
   distribution.**
3. **Eccentricity at the point where gravitational radiation takes over.** Stellar
   hardening and gas hardening leave different eccentricities, and the white paper notes
   that environmental effects may show up in the eccentricity distribution rather than in
   the phase. **That is the discriminator, and it needs an eccentric waveform model**,
   which is [[eccentric-precessing-binaries]].

## Possible routes

| Route | What it measures |
|---|---|
| Pulsar timing spectrum shape at low frequency | The hardening mechanism, population averaged |
| Eccentricity distribution of LISA sources | The mechanism, per source |
| Environmental dephasing in the LISA band | The residual gas, directly |
| Electromagnetic counterparts | The gas, independently of the waveform |

**The fourth row is unique to this source class.** A massive black hole merger in a gas
disc may produce a counterpart, which is the only entry in this repository's
multimessenger layer that does not require a neutron star, and it would break the
degeneracy of item 1 without any waveform improvement at all.

## How you would know you succeeded

A measured eccentricity distribution of massive black hole binaries entering the LISA
band, consistent with an independently determined delay-time distribution, and a bound on
the residual gas density that is tight enough to make the beyond-GR constraint of
[[modified-gravity-waveforms]] meaningful.

## Epistemic status

The final parsec problem, environmental influence and the delay-time uncertainty are the
LISA astrophysics white paper's [**community-consensus**], and the statement that
environments may leave an imprint in the eccentricity distribution is the waveform white
paper's. **The propagation of the astrophysical uncertainty into the fundamental-physics
error budget through the negative-PN degeneracy, and the observation that three problems
in this directory are blocked on the same delay-time distribution, are derived here.**

## Sources

Amaro-Seoane, P. *et al.* (2023). arXiv:2203.06016. **Open access.**

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. **Open access.**
Sec. 2.1.2.
