---
id: environmental-effects-in-waveforms
title: Environments enter at negative PN order, so the same cycles that measure gravity best measure gas best, and the two are degenerate
domain: waveform_modelling
version: 0.1.0
status: open
maturity: active-research
origin_type: white-paper
statement_strength: community-identified-opportunity
question: Can an environmental dephasing be separated from a modified-gravity dephasing, when both enter at negative post-Newtonian order and neither has a template?
requires: [environmental-dephasing, dynamical-friction-and-accretion, pn-order-counting, parametrized-post-einsteinian-framework, generic-emri-waveforms]
possible_routes: [environmental templates with free amplitude and exponent, joint fits over environment and theory, population-level separation, eccentricity as an independent tracer]
software: [FastEMRIWaveforms, lalsuite, bilby]
sources: [arXiv:2311.01300, arXiv:2205.01597]
checks: scripts/check_environment_degeneracy.py
---

## Question

A gas disc and a modification of gravity both add a term at negative post-Newtonian
order. What breaks the degeneracy?

## Why it matters

The astrophysical measurement and the fundamental-physics measurement are the same
measurement: whichever one you are trying to make, the other is your systematic. The LISA
fundamental physics and waveform white papers both name it.

## The size of the gap

[[environmental-dephasing]] establishes the structural result: an environmental
contribution scaling as `r^gamma` in the radiation-reaction equation enters the phase at
`-3 - gamma` post-Newtonian order. Negative order means the effect is strongest at low
frequency, early in the inspiral, where a long-lived source spends its cycles.

An EMRI accumulates `1e4` to `1e5` orbits in band. A dephasing of `1` radian against `1e5`
cycles is a fractional phase perturbation of

```
1 / (2 pi x 1e5)  =  1.6e-6
```

A binary observed for eight cycles, as GW150914 was, gives `2.0e-2`, so the EMRI is
`1.25e4` times more sensitive to a small secular perturbation. No other observation
reaches this sensitivity, and it exists only because of the cycle count.

The degeneracy is exact in the same limit. [[parametrized-post-einsteinian-framework]]
parameterises beyond-GR effects as a power of frequency added to the phase; dipole
radiation sits at `-1` PN. [[environmental-dephasing]] adds a power of frequency at
`-3 - gamma` PN. The functional forms are identical, so a single source measures the
coefficient at a given exponent and cannot say what produced it. The white paper's
observation that environmental effects might leave a recognisable imprint in the
eccentricity distribution implies that the way out is not in the phase.

Checked in `scripts/check_environment_degeneracy.py`:
`check_the_cycle_count_sets_the_sensitivity`, `check_the_emri_advantage_is_the_cycle_ratio`,
`check_environments_enter_at_negative_pn_order`,
`check_the_degeneracy_with_a_ppe_term_is_exact`.

## What is established

- [[environmental-dephasing]]: the `-3 - gamma` result and the machinery producing it.
- [[dynamical-friction-and-accretion]]: the forces, hence the values of `gamma`.
- [[pn-order-counting]]: why a power of `x` in the bracket is a PN order.
- [[parametrized-post-einsteinian-framework]]: the beyond-GR side of the degeneracy.

## What is missing

1. **Environmental terms in production waveform models.** The theory gives the exponent;
   no widely used model carries a fitted amplitude at that exponent as a free parameter, so
   the effect is either assumed absent or absorbed into other parameters.
2. **A tabulation of which `gamma` corresponds to which environment**, with the density
   normalisation attached, so a measured coefficient becomes a physical statement.
3. **A demonstrated degeneracy breaker.** Three candidates exist and none is established:
   eccentricity evolution, which responds differently to a drag than to a modified flux;
   the population, since gas discs are common around massive black holes and modified
   gravity is not selective; and multiband observation, where the same binary is seen at
   two widely separated frequencies and the exponent is measured rather than assumed.

The third candidate is the strongest and the least developed. Measuring the exponent
requires a long lever arm in frequency, which [[multiband-binary-evolution]] supplies
(`check_a_frequency_lever_arm_is_what_separates_exponents`).

## Possible routes

- **Fit amplitude and exponent together**, letting the data choose `-3 - gamma`. Expensive
  in parameters, and the complete formulation.
- **Population-level separation**, using the fact that environments correlate with host
  properties and modifications of gravity do not.
- **Eccentricity as an independent tracer**, following the white paper's own suggestion.
- **Multiband exponent measurement**, which needs two detectors and one source.

## How you would know you succeeded

An analysis that recovers an injected environmental dephasing without biasing a
simultaneous beyond-GR coefficient, and vice versa, at LISA signal-to-noise. Usually only
one direction is tested.

## Epistemic status

The white paper's position, that environmental effects are generally negligible in the
LISA window except in specific circumstances and may show up in the eccentricity
distribution, is [community-identified-opportunity], as is the fundamental physics white
paper's treatment of dark matter environments. Derived here, not in either white paper:
the `1.6e-6` sensitivity, the comparison with an eight-cycle ground-based signal, and the
factor `1.25e4`. The argument that the exponent degeneracy is broken by a frequency lever
arm rather than within one band is [agent-generated-hypothesis].

## Sources

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. Open access.
Sec. 2.1.2, Sec. 4.1.4, Sec. 4.2.5.

Arun, K. G. *et al.* (2022). *New Horizons for Fundamental Physics with LISA*.
arXiv:2205.01597. Open access.
