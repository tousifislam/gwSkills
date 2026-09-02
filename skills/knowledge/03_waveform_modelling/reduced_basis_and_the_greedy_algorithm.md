---
id: reduced-basis-and-the-greedy-algorithm
title: Smooth parameter dependence buys exponential compression
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: arXiv:2101.11608
source_equations: ["60"]
requires: []
used_by:
  - empirical-interpolation-and-reduced-order-quadrature
  - hp-greedy-and-local-reduced-bases
  - surrogates-for-exotic-compact-objects
checks:
  - scripts/check_reduced_order.py
---

## Purpose

`references/sources.md` records **waveform acceleration** - surrogates and reduced
order models - as still needed. This file supplies the foundation the rest rests on:
**why a family of waveforms spanning a continuous parameter space can be represented
by a handful of basis elements**, and what property of the family makes that possible.

Without this, a surrogate looks like curve fitting that happens to work. It is not.

## The question, made precise

Given a family `F = { h_lambda : lambda in Phi }`, how well can `n` basis elements do?
The **Kolmogorov `n`-width** `d_n` is the answer: the error of the best possible
`n`-dimensional linear subspace, minimized over all such subspaces.

**`d_n` is an upper bound on what any method can achieve**, and it is **not
computable** in practice. Its value is as a target.

## Its decay is set by smoothness in parameter, not in time

`TV` gives the two regimes:

| Regularity in `lambda` | `d_n` |
|---|---|
| first `r-1` derivatives of bounded variation | `~ n^(-r)`, a power law |
| smooth (`C^infinity`) in `lambda` | `~ exp(-a n^b)`, spectral |

**And gravitational waveforms are in the second class.** They depend smoothly on
masses and spins even though the waveforms themselves are oscillatory: **the
regularity that matters is in the parameters, not in time.** `TV` notes that
**super-exponential convergence, `b > 1`, has been observed** in the gravitational-wave
context.

**[verified]**: at `n = 20` a power law with `r = 4` sits at `6e-6` while `exp(-n)`
sits at `2e-9`, a factor of `3000`, and the gap widens without limit thereafter.
**That difference is why a surrogate needs tens of basis elements rather than
thousands.**

**But the advantage is asymptotic, and there is a crossover.** **[verified]**: at very
small `n` the power law is briefly the *smaller* of the two. **A basis of two or three
elements therefore says nothing about which decay class a family is in**, and
diagnosing spectral convergence needs enough elements to be past the crossover.

`TV` is candid that there is **no rigorous proof** of spectral decay for general
parametrized systems, only a compelling argument from spectral theory plus the
observation that it happens. **This is an empirical foundation, and the review says so.**

## The greedy algorithm

The `n`-width is not computable, so one approximates it. `TV` Algorithm 1, given a
training set `T = {lambda_i}` and its waveforms `K = {h_lambda_i}`, all normalized:

1. Seed with an arbitrary `Lambda_1`.
2. Project every training waveform onto the current basis.
3. **Pick the training point with the largest projection error.** Add its waveform.
4. Repeat until the largest error falls below a tolerance.

**The output is not just a basis.** It is also a set of **greedy parameter points**
`{Lambda_1, ..., Lambda_n}` selected from the training set - the parameter values that
were hardest to represent. Those points carry information about where the family is
most structured.

**The basis elements are actual waveforms**, at the greedy points. In practice one
orthonormalizes them for conditioning, but the span is a span of physical solutions.

## It works, and the convergence is the evidence

**[verified]** by implementing the algorithm on a parametrized family and measuring
the greedy error as elements are added:

| basis size | greedy error |
|---|---|
| 1 | `1.0` |
| 5 | `5.2e-1` |
| 8 | `3.3e-3` |
| 11 | `2.0e-6` |
| 12 | `1.5e-7` |

**A log-linear fit gives a slope of `-2.2` per basis element** **[verified]**:
exponential, not power-law. **Twelve elements reach `1e-7` on a family drawn from a
continuum.**

**Compare with random sampling**, for which `TV` notes convergence is only sublinear.
**The greedy choice is what converts smoothness into compression**; a random basis of
the same size does not come close.

## Representation is not prediction

`TV` divides the subject in three, and the division matters:

| | |
|---|---|
| **representation** | compress data you already have: PCA, POD, reduced basis |
| **prediction** | build a model that evaluates at **new** parameters: surrogates |
| **data analysis** | accelerate the likelihood: reduced order quadratures |

**A reduced basis is representation only.** Projecting a *known* waveform onto it
requires the waveform. Predicting an *unknown* one requires interpolating the
projection coefficients across parameter space, which is
`empirical_interpolation_and_reduced_order_quadrature.md`. **Confusing the two is the
central conceptual error in this subject.**

## Assumptions and domain of validity

1. **A compact parameter region.** The training set must cover it; the greedy
   algorithm cannot select what it was never shown.
2. **Smooth parameter dependence.** Spectral decay is an expectation supported by
   practice, not a theorem.
3. **Normalized waveforms.** `TV` normalizes throughout, so amplitude information is
   recovered separately.
4. **A linear subspace.** The `n`-width is defined over linear approximations; a
   nonlinear manifold method is outside the framework.
5. **Training-set resolution bounds everything.** The greedy error is measured on the
   training set, and says nothing about parameters between training points without a
   separate validation.
6. **The curse of dimensionality is unresolved.** `TV` closes on it: these methods
   are demonstrated in low parameter dimension, and high-dimensional surrogates are an
   open problem.

## Failure modes

1. **Reading a small greedy error as accuracy at new parameters.** It is a
   training-set quantity; validate out of sample.
2. **Expecting compression without parameter smoothness.** A family that is rough in
   `lambda` has power-law `d_n` and no useful compression.
3. **Treating a reduced basis as a predictive model.** It represents; it does not
   predict.
4. **Using a random or uniform basis of the same size.** Convergence is sublinear,
   not exponential.
5. **Assuming the `n`-width is achievable.** It is a bound and is not computable; the
   greedy result is near-optimal, not optimal.
6. **Extending a basis outside its training region.** Nothing is guaranteed there.
7. **Citing spectral convergence as proven.** For general parametrized systems it is
   not.

## Boundary of this source

`TV` is a 93-page review; this file takes Secs. 7 and 8. Principal component analysis
and proper orthogonal decomposition (Secs. 4, 5), spectral expansions (Sec. 6), the
convergence proofs and greedy-versus-`n`-width comparison bounds, and the specific
surrogate models catalogued in Sec. 12 are not used here. Conditioning, scalability
and parallelization are discussed in the review and not reproduced.

## Source

Tiglio, M. and Villanueva, A. (2021). "Reduced Order and Surrogate Models for
Gravitational Waves." *Living Reviews in Relativity* **25**, 2. arXiv:2101.11608v1.
**Open access.** Secs. 7, 8, Eq. (60), Algorithm 1.
