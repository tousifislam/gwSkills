---
id: matter-and-the-astrophysical-reach
title: Adding matter changes the numerical method, not just the physics
layer: 10_numerical_relativity
version: 0.1.0
maturity: provisional
primary_source: arXiv:1405.4840
source_equations: []
requires:
  - the-3plus1-decomposition-and-hyperbolicity
  - the-2005-breakthrough
used_by: []
checks:
  - scripts/check_initial_data.py
---

## Purpose

The rest of this layer is vacuum binary black holes. **Most of what numerical
relativity uniquely provides is not.** Binary neutron stars, black hole-neutron star
systems and collapse are where simulation is the only tool, because there is no
perturbative expansion to fall back on and no analytic solution to match.

This file records what changes when matter is added, and the change is not only
physical.

## Smooth solutions permit different numerics

`LP` makes a point that is easy to miss and governs everything downstream.

**Vacuum Einstein evolution is linearly degenerate**: it does not develop shocks from
smooth initial data. So solutions stay smooth away from singularities, and **high-order
finite differencing or spectral methods** are appropriate, accuracy limited by
resolution, converging at the scheme's order.

**Hydrodynamics is not.** Fluid equations form shocks from smooth data, so those
methods fail, and one must use **finite-volume, high-resolution shock-capturing**
schemes instead.

**[verified]** as the structural consequence: a shock-capturing scheme is at best
first-order accurate at a discontinuity whatever its formal order, so **adding matter
reduces the achievable convergence order** in the region that matters. That is a
numerical statement with a physical cause.

**So a binary-neutron-star waveform cannot be made as accurate as a
binary-black-hole one by throwing resolution at it.** The methods are different because
the equations are.

## Constraints are damped, not enforced

`LP` records the practical strategy: the Einstein constraints are a nonlinear coupled
elliptic set and are **difficult to enforce directly during evolution**. Instead, the
equations of motion are modified by adding multiples of the constraints , 
**constraint damping**, so that violations decay rather than grow.

**The modified system is identical to the original wherever the constraints hold**,
and differs only off the constraint surface. **[verified]** as the defining property:
adding `lambda * C` to an evolution equation changes nothing when `C = 0`.

`LP` notes this can be shown rigorously only for perturbations off flat spacetime, and
is otherwise verified experimentally. **The same trick extends to matter**: the
no-monopole constraint of magnetohydrodynamics is controlled the same way.

## What matter buys

`LP` Sec. 5 lays out the progression, and it is a lesson in how the field advances:

1. **Early binary-neutron-star work used an ideal fluid with a polytropic equation of
   state**, deliberately simple, aimed at the qualitative dynamics of the emission.
2. **That gave a robust qualitative understanding**, which was the foundation for
   adding realism.
3. **Then realistic equations of state, magnetic fields and plasmas, and simplistic
   neutrino and radiation transport.**

**The simple treatment was not a placeholder to be embarrassed about; it was the step
that made the next one possible.**

Black hole-neutron star mergers and gravitational collapse to a neutron star or black
hole are the other two non-vacuum problems, each with its own literature.

## Why this is where simulation is irreplaceable

For vacuum binaries there are alternatives, post-Newtonian, post-Minkowskian,
effective-one-body, perturbation theory, and
`skills/knowledge/03_waveform_modelling/modelling_approach_domains.md` maps where each
applies. **With matter there is no such map.** The equation of state is unknown, the
dynamics is non-perturbative, and shocks, magnetic fields and neutrinos all couple.

**That connects directly to a gap this repository has elsewhere**:
`skills/knowledge/08_black_hole_astrophysics/tov_equation_and_maximum_masses.md` records that
the maximum neutron star mass is **a measurement, not a calculation**, because the
nuclear equation of state is unknown. Simulation is how a candidate equation of state
is turned into a waveform prediction that a measurement can test.

## Assumptions and domain of validity

1. **`LP` is a 2014 review.** Neutron-star simulation has advanced considerably,
   particularly in neutrino transport and magnetohydrodynamics.
2. **"Simplistic treatments" of neutrino and radiation physics** is `LP`'s own
   characterization of the state of the art at the time, and it is the leading
   modelling uncertainty.
3. **Shock capturing lowers the achievable order** near discontinuities; smooth
   regions still converge at the scheme's order.
4. **Constraint damping is proven only near flat space** and validated experimentally
   elsewhere.
5. **Everything in `the_3plus1_decomposition_and_hyperbolicity.md` still applies.**
   Matter adds equations; it does not remove the gauge or hyperbolicity problems.

## Failure modes

1. **Expecting a binary-neutron-star waveform to reach binary-black-hole accuracy by
   refining.** The numerical method is limited by shocks, not resolution.
2. **Quoting a convergence order for a matter simulation without saying where.** It
   differs between smooth regions and shocks.
3. **Assuming constraints are enforced.** They are damped, and violations are
   monitored rather than eliminated.
4. **Treating a polytropic equation of state as a physical claim.** It is a
   deliberately simple choice for studying qualitative dynamics.
5. **Reading neutrino transport in older simulations as complete physics.**
6. **Applying vacuum error budgets to matter simulations.** The
   `waveform_extraction_and_the_error_budget.md` accounting still holds, but the
   truncation term behaves differently.
7. **Assuming an equation of state can be inferred without simulation.** The map from
   microphysics to waveform runs through it.

## Boundary of this source

`LP` is a broad review of what numerical relativity enables. This file takes Sec. 2's
account of the numerical methods and Sec. 5's framing of non-vacuum binaries. Not
used: the binary-black-hole results of Sec. 4, the gravitational-collapse material of
Sec. 6, the further frontiers of Sec. 7, the priors on binary parameters, or any
quantitative result. Magnetohydrodynamic and neutrino formalisms are named and not
developed.

## Source

Lehner, L. and Pretorius, F. (2014). "Numerical Relativity and Astrophysics."
*Ann. Rev. Astron. Astrophys.* **52**, 661. arXiv:1405.4840. **Open access.**
Secs. 2, 5.
