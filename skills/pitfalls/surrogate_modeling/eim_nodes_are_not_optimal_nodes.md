---
id: eim-nodes-are-not-optimal-nodes
title: The EIM makes the system invertible, which is not the same as making it well conditioned
domain: surrogate_modeling
version: 0.1.0
severity: medium
tempting_inference: The EIM chooses the interpolation nodes greedily to control the error, therefore the resulting system is as well conditioned as the nodes allow.
requires: [empirical-interpolation-and-reduced-order-quadrature, the-parametric-fit-is-the-remaining-free-choice]
software: [gwsurrogate, BHPTNRSurrogate]
sources: [arXiv:2009.06151, derived]
checks: scripts/check_surrogate_pitfalls.py
---

## Tempting inference

```
premise      the EIM selects nodes greedily, by the same largest-error logic as the basis
premise      greedy selection with an error bound gives near-optimal results for the basis
conclusion   therefore the EIM nodes are near-optimal for the interpolant too
                       ^ near-optimal for WHICH quantity? the greedy optimizes a third one
```

## Why it is wrong

**The EIM's greedy step and the basis greedy step optimize different things.** Tiglio and
Villanueva proved what the node step actually does: it chooses each node

> "so as to make the related Vandermonde-type matrix as invertible as possible; **not
> necessarily optimizing its conditioning or accuracy of the interpolant as is sometimes
> thought**."

**Invertibility is not conditioning.** A matrix can be comfortably invertible and still
badly conditioned, and it is the conditioning, not the invertibility, that governs how
error in the inputs reaches the output. The greedy earns a bound on the quantity it
maximizes and inherits no bound on the other two.

There is a second, quieter step in the inference: **"optimal" is ambiguous.** There are
at least three candidate objectives here, invertibility, the Lebesgue constant, and the
condition number, and they do not select the same nodes.

## The demonstration

Build a greedy basis on a two-parameter family, select the EIM nodes, then run a **local
search that swaps one node at a time, starting at the EIM nodes**. If the EIM were even a
local optimum of a quantity, no single swap could improve it. **Every size tried is
improved, in both quantities:**

| `n` | EIM `Lambda_n` | after swaps | gain | EIM `cond` | after swaps | gain |
|---|---|---|---|---|---|---|
| 10 | `6.29` | `2.23` | **`2.8x`** | `5.48` | `1.42` | **`3.9x`** |
| 12 | `6.18` | `2.35` | **`2.6x`** | `6.79` | `1.89` | **`3.6x`** |
| 14 | `4.35` | `2.47` | **`1.8x`** | `4.35` | `1.82` | **`2.4x`** |
| 16 | `4.94` | `2.50` | **`2.0x`** | `6.45` | `2.14` | **`3.0x`** |

Measured where the greedy basis has converged, so this is amplification and not basis
error. **[verified]** also that the node set minimizing `Lambda_n` differs from the one
minimizing the condition number at nearly every size, which is the ambiguity made
concrete.

**Why it costs something.** The conditioning is not decorative if the parametric fit is
performed **at the nodes**, which is the natural implementation. Fit error then reaches
the waveform through `B[P]^(-1)`, amplified by `1/sigma_min`:

| `n` | amplification at EIM nodes | worst actually seen | after better nodes |
|---|---|---|---|
| 10 | `10.3` | `9.0` | `5.0` |
| 12 | `10.1` | `8.7` | `4.6` |
| 16 | `7.7` | `6.4` | `4.1` |

A random perturbation reaches `88%` of the bound, so **a factor of about ten sits between
the fit residual and the waveform error, and roughly half of it is recoverable by moving
the nodes.**

**The scale of the mistake is a factor of a few, not an order of catastrophe.** Existing
surrogates are converged well past their claimed accuracy and absorb it. This is a pitfall
about what may be assumed, not a defect in deployed models.

## Symptoms

- A quoted fit residual that is smaller than the model's measured waveform error by a
  factor of order ten, with no explanation of the gap.
- `cond(B[P])` never computed, because the system inverted without complaint.
- The word "optimal" used of the EIM nodes with no objective named.
- Accuracy that degrades faster than the basis error as the basis is enlarged, since
  `Lambda_n` and the conditioning both drift with `n`.
- Sensitivity of the model to the working precision, which is the classic signature of
  conditioning rather than of approximation error.

## Correct practice

- **Compute `cond(B[P])` and report it.** It is one call on a matrix already in hand.
- **Say which quantity you mean by optimal.** Invertibility, Lebesgue constant, and
  conditioning are three different targets.
- **Prefer fitting the orthonormal coefficients over fitting the node values** where the
  construction allows it. The reconstruction is then an isometry and the amplification is
  exactly `1`. See [[the-parametric-fit-is-the-remaining-free-choice]].
- If fitting at the nodes, **carry `1/sigma_min` explicitly into the error budget** rather
  than quoting the fit residual.
- Use the nested EIM variants of arXiv:2009.06151, which optimize conditioning and the
  Lebesgue constant respectively, when the factor matters. **Or take the deployed
  route**: [`../../software/EigROQ/SKILL.md`](../../software/EigROQ/SKILL.md) maps a code
  whose `create_EIM_walk_Frob` starts at the EIM nodes and walks them to minimize
  `||A^(-1)||_F`, at `O(n^2)` per step. The remedy is already in production use.

## Related

The interpolation machinery and the v0.2.0 correction are in
[[empirical-interpolation-and-reduced-order-quadrature]]. Where the fit error enters is
[[the-parametric-fit-is-the-remaining-free-choice]]. The companion trap of trusting a
summary statistic is [[mean-error-hides-worst-case]].

## Sources

Tiglio, M. and Villanueva, A. (2021). "On the stability and accuracy of the Empirical
Interpolation Method and Gravitational Wave Surrogates." *Classical and Quantum Gravity*
**38**, 145014. arXiv:2009.06151v2. **Open access preprint.**

Numbers reproduced by `skills/knowledge/03_waveform_modelling/scripts/check_eim_node_optimality.py`
and by `scripts/check_surrogate_pitfalls.py`.
