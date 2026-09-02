---
id: intermediate-mass-ratio-gap
title: At mass ratio one hundred, numerical relativity costs thirteen hundred times equal mass and self-force is still seven times short
domain: waveform_modelling
version: 0.1.0
status: open
maturity: established-open-problem
origin_type: white-paper
statement_strength: community-identified-opportunity
question: Which method covers mass ratio ten to a thousand, when numerical relativity becomes prohibitive from below and the self-force expansion loses accuracy from above?
requires: [perturbation-theory-calibrated-to-numerical-relativity, second-order-self-force-waveforms, modelling-approach-domains, hybridisation-and-the-length-of-a-simulation, waveform-accuracy-requirements]
possible_routes: [black hole perturbation theory calibrated to numerical relativity, second-order self-force pushed upward, effective one body across the whole range, targeted simulations at large mass ratio]
software: [BHPTNRSurrogate, BHPTNR_Remnant, gwsurrogate, bhptoolkit, pyseobnr]
sources: [arXiv:2311.01300]
checks: scripts/check_mass_ratio_gap.py
---

## Question

**Where exactly do the two methods that bracket the intermediate mass ratio regime stop
working, and do their domains overlap?**

## Why it matters

Intermediate mass ratio inspirals are the direct evidence for intermediate-mass black
holes, and the mass ratio range `10` to `1000` is where the two best-controlled methods in
the field both degrade. **If the domains do not overlap there is no method at all**, which
is a different situation from the usual one of choosing between imperfect options.

## The size of the gap

**From below, numerical relativity.** Two effects compound. The number of orbits to merger
from a fixed starting frequency scales as `1/eta`, and the grid spacing near the smaller
black hole must scale with its mass, so the time step falls as `1/(1+q)`. Together the
cost of an explicit evolution scales as

```
cost  ~  (1+q)^3 / q
```

**[verified]** as stated, and with the caveat below. Relative to equal mass:

| `q` | relative cost |
|---|---|
| `4` | `3.9` |
| `10` | `16.6` |
| **`100`** | **`1288`** |
| `1000` | `1.25e5` |

**Going from `q = 10` to `q = 100` costs `77` times** **[verified]**. That is why the
catalogues stop where they do, and it is a scaling argument rather than a funding problem.

**From above, the self-force expansion.** [[second-order-self-force-waveforms]] establishes
that post-adiabatic order omits a term of `O(eps)` radians. Set that against the accuracy
requirement of `1.4e-3` rad at `rho = 1000` from [[waveform-accuracy-requirements]]:

| `q` | `eps` | omitted at post-adiabatic order | required | short by |
|---|---|---|---|---|
| `1e5` | `1e-5` | `1e-5` rad | `1.4e-3` rad | **passes, with `141` to spare** |
| `1000` | `1e-3` | `1e-3` rad | `1.4e-3` rad | passes, barely |
| **`100`** | `1e-2` | `1e-2` rad | `1.4e-3` rad | **fails by `7.1`** |
| `10` | `1e-1` | `1e-1` rad | `1.4e-3` rad | fails by `71` |

**[verified]**. **So at `q = 100` numerical relativity costs `1288` times equal mass and
the post-adiabatic expansion is `7.1` times short of the requirement. Neither method
reaches it.** The domains do not overlap at LISA's accuracy target; they overlap only at
looser ones.

**And the boundary moves with the detector, not with the physics.** The mass ratio at
which the post-adiabatic remainder equals the requirement is `1/dphi_required`, so it is
`q ~ 707` for LISA and **`q ~ 18` for a ground-based detector** **[verified]**. **The wall
moves by `40`, which is exactly the ratio of the two signal-to-noise ratios.** At the
ground-based requirement the self-force expansion reaches down to `q ~ 18`, numerical
relativity reaches up past it at a few tens of times the cost of equal mass, and the gap
closes entirely. **The intermediate mass ratio gap is opened by the accuracy demand,
not by the mass ratio**, which is the same conclusion [[lisa-waveform-accuracy-gap]] reaches
about the comparable-mass case.

## What is established

- [[perturbation-theory-calibrated-to-numerical-relativity]]: the existing bridge, and
  [[the-dimensionality-wall-in-surrogate-training]] records that its one-dimensional
  surrogate reaches `q <= 10000` precisely because one dimension is cheap to sample.
- [[modelling-approach-domains]]: which method is believed to hold where.
- [[hybridisation-and-the-length-of-a-simulation]]: why a simulation covers so little of
  the band at low total mass, which compounds the cost argument above.

## What is missing

1. **Generic spins anywhere in the range.** The perturbative bridge that reaches
   `q = 10000` is non-spinning. Adding two spin vectors adds six dimensions to a method
   whose reach comes from having one.
2. **A controlled error estimate in the gap.** Not a comparison against another
   approximation. At `q = 100` there is no second solution of the same problem to compare
   against, which is the deeper form of the problem: **the region has no ground truth.**
3. **Simulations at `q >= 100` in enough number to calibrate against.** A handful exist.
   The scaling above says why there is not a catalogue.

## Possible routes

| Route | What it must overcome |
|---|---|
| Perturbation theory calibrated to NR | Needs NR at large `q` to calibrate against, which is the thing that is expensive |
| Push 2SF upward | The `O(eps)` remainder is `1e-2` rad at `q = 100`; third order would fix it and is a much larger programme |
| EOB across the whole range | Already spans it by construction; the question is whether it is accurate there, and there is nothing to check it against |
| **Targeted simulations at large `q`** | Expensive, and the only route that creates ground truth rather than consuming it |

**The fourth row is the bottleneck for the other three.** Two of them need calibration data
and the third needs validation data, and both are the same missing thing.

## How you would know you succeeded

A waveform at `q = 100` with generic spins whose error is **demonstrated**, not assumed, to
be below `1e-2` rad, by comparison with something that is not another member of the same
approximation family.

## Epistemic status

That the intermediate mass ratio regime is an open problem, and that extending self-force
methods to it presents theoretical and computational obstacles, are the white paper's
[**community-identified-opportunity**]. **The `(1+q)^3/q` cost scaling, the `1288` and
`77`, the comparison of the post-adiabatic remainder against the accuracy requirement, the
`7.1`, and the conclusion that the gap is opened by the accuracy demand rather than by the
mass ratio are all derived here.** The cost scaling assumes explicit time stepping with
adaptive mesh refinement whose level count grows only logarithmically with `q`; a scheme
with different refinement behaviour would change the exponent, so treat `1288` as the shape
of the problem rather than a benchmark.

## Sources

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. **Open access.**
Sec. 2.3, Sec. 4.1.5, Sec. 4.3.5.
