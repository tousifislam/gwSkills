---
id: the-2005-breakthrough
title: Two independent routes to the same merger, in the same year
layer: 10_numerical_relativity
version: 0.1.0
maturity: provisional
primary_source: arXiv:1411.3997
source_equations: []
requires:
  - the-3plus1-decomposition-and-hyperbolicity
used_by: []
checks:
  - scripts/check_numerical_relativity.py
---

## Purpose

Numerical relativity is the ground truth every waveform model in this repository is
calibrated against. **That status was earned in 2005 and not before**, and the
character of what changed is worth knowing: it tells you what the simulations are
trustworthy about, and why the pre-2005 literature reads so differently.

## What was actually hard

By 2005 the field had spent roughly three decades on the two-black-hole problem. The
obstacle was not computing power and not the physics; it was a stack of separate
problems that all had to be solved at once:

| Problem | Why it bites |
|---|---|
| **the formulation** | ADM is only weakly hyperbolic, so the initial boundary value problem is not well posed |
| **the singularities** | two curvature singularities inside the domain, which cannot be evolved |
| **the gauge** | the field equations do not determine the lapse and shift |
| **the boundary** | an artificial outer boundary that must not contaminate the interior |

`the_3plus1_decomposition_and_hyperbolicity.md` covers the first. **The others are
not consequences of it**; each needed its own answer, and a simulation fails if any
one is unsolved. **[verified]** as a conjunction: with four independent requirements,
solving three is worth nothing.

**That conjunctive structure is why progress looked so slow and then so sudden.**

## Two routes, arrived at independently

`Sperhake` records that 2005 produced **two different working methods within months of
each other**, and that they share almost nothing technically.

**Pretorius: generalized harmonic coordinates with excision.** Harmonic coordinates
make the principal part manifestly wave-like, so the system is strongly hyperbolic by
construction rather than by rearrangement. The singularities are handled by **excision**:
cutting the interior of each horizon out of the computational domain, which is
legitimate because nothing inside a horizon can influence the exterior.

**The moving-puncture method: BSSN with a particular gauge.** No excision at all. The
singularities are represented as **punctures** in the initial data and simply allowed
to move across the grid, with the gauge chosen so that the evolution never reaches
them:

- **`1 + log` slicing**, a member of the Bona-Masso family, which is
  **singularity-avoiding**: the lapse collapses toward zero near a singularity, so
  coordinate time slows there and the slices never hit it.
- **The `Gamma`-driver shift**, which moves the coordinates along with the punctures.

**[verified]** structurally: singularity avoidance is a statement about the lapse
going to zero, and a vanishing lapse means proper time stops advancing on that part of
the slice.

## Why two independent routes matters more than either

**Neither method is a refinement of the other.** Different formulation, different
singularity treatment, different gauge, different codes, different groups.

**And they agree.** That is the strongest available evidence that the results are
physics rather than artefacts of one implementation, the same argument this
repository makes for independent search pipelines in
`skills/knowledge/07_detection_and_inference/search_pipeline_architecture.md` and for
independent samplers in `posterior_sampling_and_calibration.md`, arriving here at the
level of the field's foundation.

**A single method producing mergers would have been far less convincing**, and the
field knew it.

## What it bought

The merger and ringdown, which no other technique supplies. `skills/knowledge/03_waveform_modelling/modelling_approach_domains.md`
records that post-Newtonian theory fails at merger and perturbation theory needs a
small mass ratio; **numerical relativity is what covers the gap between them**, and
before 2005 there was nothing there.

Everything downstream depends on it: the effective-one-body calibration of
`eob_waveform_models.md`, the surrogate training sets of
`reduced_basis_and_the_greedy_algorithm.md`, the remnant fits of
`final_mass_and_spin.md`, and the 441-simulation comparison of
`post_minkowskian_eob_waveforms.md`.

## Assumptions and domain of validity

1. **Vacuum binary black holes.** Matter, and the additional problems it brings, is a
   separate development.
2. **Excision requires horizon finding**, and a horizon that stays inside the excised
   region; a merger changes the topology and the excision must track it.
3. **Moving punctures rely on the gauge**, not on the formulation alone. The same BSSN
   equations with a poor gauge do not work.
4. **Singularity avoidance is not singularity resolution.** The slices avoid the
   singularity; nothing is learned about it.
5. **`Sperhake` is a focused review**, written a decade after the events, and is a
   secondary account of the history.

## Failure modes

1. **Attributing the breakthrough to computing power.** The obstacles were
   mathematical and were solved as such.
2. **Treating the two methods as variants.** They share no essential technique.
3. **Reading moving punctures as excision without cutting.** It is a different
   strategy: the gauge keeps the evolution away from the singularity rather than
   removing it from the domain.
4. **Assuming BSSN alone suffices.** BSSN plus a specific gauge is the method.
5. **Using pre-2005 numerical results as waveform ground truth.** Long stable merger
   evolutions did not exist.
6. **Expecting singularity-avoiding slicing to say anything about singularities.**
7. **Forgetting that the outer boundary is artificial.** It is a fourth problem, and
   it feeds directly into `waveform_extraction_and_the_error_budget.md`.

## Boundary of this source

`Sperhake` covers the methodology and its consequences; this file takes the framing of
the obstacles and the two methods. Not reproduced: the generalized harmonic evolution
equations, the constraint-damping terms, the explicit gauge conditions, excision
implementation, mesh refinement, or any of the physics results the breakthrough
enabled. `Centrella` covers the subsequent decade of merger simulations and is used in
`waveform_extraction_and_the_error_budget.md`.

## Source

Sperhake, U. (2015). "The numerical relativity breakthrough for binary black holes."
*Class. Quantum Grav.* **32**, 124011. arXiv:1411.3997. **Open access.**

Centrella, J., Baker, J. G., Kelly, B. J. and van Meter, J. R. (2010). "Black-hole
binaries, gravitational waves, and numerical relativity." *Rev. Mod. Phys.* **82**,
3069. arXiv:1010.5260v2. **Open access.**
