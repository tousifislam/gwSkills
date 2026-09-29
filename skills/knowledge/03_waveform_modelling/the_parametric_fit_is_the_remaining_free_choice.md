---
id: the-parametric-fit-is-the-remaining-free-choice
title: The greedy and the EIM come with bounds, the regression across parameters does not
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: arXiv:2110.08901
secondary_sources: ["arXiv:1911.00644", "arXiv:2009.06151"]
source_equations: []
requires:
  - empirical-interpolation-and-reduced-order-quadrature
  - waveform-accuracy-requirements
  - surrogates-and-the-numerical-relativity-error-floor
used_by:
  - surrogates-for-exotic-compact-objects
  - kilonova-surrogates-and-the-ejecta-tension
checks:
  - scripts/check_parametric_fit.py
---

## Purpose

`empirical_interpolation_and_reduced_order_quadrature.md` assembles a surrogate in four
steps and ends by noting that **step 3, the fit across parameter space, is the
uncontrolled one**. Steps 1 and 2 are near-optimal with error bounds. The fits are
ordinary regression and nothing above bounds their error. **This file is what is known
about step 3.**

## The shape of the problem

Each EIM coefficient is a **separate scalar function of the parameters**. A basis of
dimension `n` therefore poses `n` independent regressions from a `d`-dimensional
parameter space to the reals, each trained on the same handful of points.

**[verified]** consequences of that counting, both of which cut across other files:

- **Basis dimension is fit burden.** The `4x` reduction that
  `hp_greedy_and_local_reduced_bases.md` reports is `4x` fewer regressions as well as a
  `4x` faster quadrature. But a decomposed model fits **per leaf**, so a depth-1 tree
  with local dimension `150` against a global `200` is `300` fits, more in total.
- **Scarcity is what makes the recommended method affordable.** Gaussian process
  regression costs `O(m^3)` in training points and is normally ruled out on large data
  sets. Surrogate training sets are at most a few thousand, because **each point is a
  supercomputer simulation**. `1528^3` is under `4e9` operations, while a million-point
  data set would be `(1e6/1528)^3 = 2.8e8` times worse. **The dimensionality wall and the feasibility of
  Gaussian process regression are the same fact seen from two sides.**

## Where you fit decides whether the error is amplified

**This is the choice that is usually left implicit, and it is the one that matters
most.** The waveform is `h = B c`. There are two things one could regress.

**Fit the orthonormal coefficients `c`.** The reconstruction `B c` is an isometry, so a
coefficient error of size `e` reaches the waveform as an error of size `e`.
**[verified]**, gain exactly `1`.

**Fit the values at the EIM nodes `h[P]`.** The coefficients come back through
`B[P]^(-1)`, so the error is amplified by up to

```
1 / sigma_min( B[P] )
```

**[verified]** on the same experiment used in
`empirical_interpolation_and_reduced_order_quadrature.md`, and the bound is close to
attained rather than pessimistic:

| `n` | `1/sigma_min` at EIM nodes | worst seen | after conditioning-optimal swaps |
|---|---|---|---|
| 10 | `10.3` | `9.0` | `5.0` |
| 12 | `10.1` | `8.7` | `4.6` |
| 14 | `5.8` | `5.3` | `4.4` |
| 16 | `7.7` | `6.4` | `4.1` |

**A random perturbation reaches `88%` of the bound**, so this is a real amplification and
not a worst case that never occurs.

**This is what makes the v0.2.0 correction in
`empirical_interpolation_and_reduced_order_quadrature.md` practical rather than a
numerical-analysis footnote.** `arXiv:2009.06151` shows the EIM does not optimize the
conditioning of `B[P]`. If the fit is performed at the nodes, that unoptimized
conditioning multiplies the fit error by a factor of order ten, and better nodes recover
a factor of two of it.

## What automated model selection found

`B21` ran **automated machine learning over roughly a hundred regression models**,
rather than hand-tuning one, on the waveforms from two **spinless** black holes in
quasi-circular orbit. The finding is a negative one worth having:

> "approaches such as Gaussian process regression with radial bases as kernels do
> provide a sufficiently accurate solution"

**No exotic model was needed.** The paper reports surrogates essentially
indistinguishable from the numerical relativity simulations themselves. The
contribution is the *search*, which establishes that the ordinary choice was not
leaving accuracy on the table for this case.

## What symbolic regression found, and what it costs

`TV21b` combines **symbolic regression by genetic programming** with the reduced basis
and EIM, producing **closed-form expressions a few lines long** with no underlying
physical approximation, for two initially spinless black holes, `25` to `31` cycles
before merger. The reported **minimum overlap against the ground truth is `99%`**.

**That number needs placing, and the paper's own justification is checkable.** `TV21b`
argues `1%` is below what matters because experimental and numerical errors otherwise
dominate. Against the criterion in `waveform_accuracy_requirements.md`,
`1 - M <~ 1 / SNR^2`, a mismatch of `1e-2` inverts to

```
SNR_max  =  1 / sqrt(1e-2)  =  10
```

**[verified]**, together with the comparisons:

| against | requirement | `1e-2` is |
|---|---|---|
| typical SOBHB, `SNR 20` | `2.5e-3` | **`4x` too large** |
| loud source, `SNR 100` | `1.0e-4` | **`100x` too large** |
| LISA MBHB population | `1.0e-7` | `1e5x` too large |
| **NR truncation floor** | `1.0e-4` | **`100x` above it** |

**The last row is the one that bears on the paper's justification.** The floor recorded
in `surrogates_and_the_numerical_relativity_error_floor.md` is `1e-4`, so on that number
numerical error does **not** dominate a `1e-2` mismatch, it is a hundred times smaller.

**State this as a tension, not a refutation.** Overlap conventions differ: an overlap
computed on a flat noise curve, unmaximized, or over a restricted band is not the same
quantity as the PSD-weighted match these requirements are written in, and `TV21b`
presents the result explicitly as a proof of concept. **What is safe to carry forward is
the inversion**: `99%` is an `SNR 10` waveform under the criterion this repository uses,
and any use above that SNR needs the convention reconciled first.

## Assumptions and domain of validity

1. **Both papers study spinless, quasi-circular, non-precessing binaries**, a
   one-dimensional parameter space. The regression problem in seven dimensions is not
   addressed by either.
2. **`B21`'s recommendation is for the case analysed.** AutoML establishes that nothing
   in its library beat Gaussian process regression there, not that nothing could.
3. **The `O(m^3)` argument is for exact Gaussian process regression.** Sparse and
   approximate variants change the scaling and are not needed at these sizes.
4. **The amplification table is measured on the toy family** of
   `check_eim_node_optimality.py`. The mechanism, `1/sigma_min`, is exact; the specific
   factors are not universal.
5. **`TV21b`'s `99%` is a minimum over its parameter range**, not a typical value.
6. **Nothing here bounds the fit error.** It says where the error goes once made, what
   an ordinary model achieves, and what the achieved numbers are worth. **Step 3 remains
   the uncontrolled step.**

## Failure modes

1. **Fitting at the EIM nodes and quoting the fit residual as the waveform error.** It
   is amplified by up to `1/sigma_min`, an order of magnitude here.
2. **Assuming the two fit targets are equivalent.** One is an isometry, the other is
   not.
3. **Reading `99%` overlap as adequate.** It is adequate to `SNR 10`.
4. **Carrying a one-dimensional regression result into seven dimensions.**
5. **Reading `B21` as endorsing AutoML over understanding.** Its result is that the
   ordinary model sufficed, which is an argument for checking, not for automating.
6. **Assuming a closed-form expression is more trustworthy because it is short.**
   `TV21b`'s expressions are free-form fits to a surrogate, and inherit every error in
   the model they were fitted to.
7. **Comparing overlaps across papers without checking the convention.** The tension in
   the section above turns entirely on this.
8. **Treating the fits as the cheap step.** They are `n` regressions, and the count
   rises with tree depth in a decomposed model.

## Boundary of this source

This file takes the AutoML result and its recommendation from `B21`, and the symbolic
regression result and its accuracy claim from `TV21b`. Not used: the specific model
rankings in `B21`, the genetic programming implementation details and the explicit
expressions of `TV21b`, and both papers' timing comparisons.

## Source

`B21`: Barsotti, D., Cerino, F., Tiglio, M. and Villanueva, A. (2022). "Gravitational
wave surrogates through automated machine learning." *Classical and Quantum Gravity*
**39**, 085011. arXiv:2110.08901v1. **Open access preprint.**

`TV21b`: Tiglio, M. and Villanueva, A. (2021). "On ab initio-based, free and closed-form
expressions for gravitational waves." *Nature Scientific Reports* **11**, 5054.
arXiv:1911.00644v3. **Open access**, both the journal and the preprint.

The conditioning result is `arXiv:2009.06151`, carried in
`empirical_interpolation_and_reduced_order_quadrature.md`. Accuracy criteria are from
`waveform_accuracy_requirements.md`, sourced there to arXiv:2311.01300.

Software: `skills/software/gwsurrogate/` performs the parametric fits for the models it
builds. **No symbolic regression package is mapped under `skills/software/`**, so the
`TV21b` route has no code map in this repository.
