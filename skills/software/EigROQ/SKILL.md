---
name: EigROQ
description: >
  Morras, Nuno Siles and Garcia-Bellido's reduced-order quadrature construction: an
  eigendecomposition route to the reduced basis, and a local walk that improves the EIM
  nodes by minimizing the Frobenius norm of the inverse. Load this when building an ROQ, or
  when you need the deployed answer to the EIM conditioning gap that arXiv:2009.06151
  identifies. Two files, no packaging, no licence.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [parameter_estimation, waveform_modelling]
package: EigROQ
mapped_against: "EigROQ at commit 84758b3, 2023-07-26, read 2026-09-02"
repository: https://github.com/gmorras/EigROQ
repository_access: public
pypi: none
documentation: none
related: [JenpyROQ, rompy, gwsurrogate, bilby, lalsuite, pycbc]
knowledge:
  - knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md
  - knowledge/03_waveform_modelling/reduced_basis_and_the_greedy_algorithm.md
  - knowledge/07_detection_and_inference/mismatch_in_practice.md
---

# EigROQ

`EigROQ` builds reduced-order quadratures for gravitational-wave likelihood
evaluation. It accompanies Morras, Nuno Siles and Garcia-Bellido, *Phys. Rev. D* **108**,
123025, arXiv:2307.16610.

The key function is `create_EIM_walk_Frob`, the only deployed implementation found of a
remedy derived independently in
`skills/knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md`.
That file records at v0.2.0 that the EIM optimizes invertibility rather than conditioning,
and measures a `2.4x` to `3.9x` conditioning gap that a local node swap recovers.
`create_EIM_walk_Frob` starts at the standard EIM nodes and walks them to minimize
`||A^(-1)||_F`. That objective is `sum_i sigma_i^(-2)`, a smooth surrogate for the
amplification `1/sigma_min`, bracketing it between `1` and `sqrt(n)`.

## Links

| | |
|---|---|
| Repository | https://github.com/gmorras/EigROQ |
| PyPI | not on PyPI |
| Documentation | none; the README is two lines and `Use_EigROQ.py` is the manual |

## Licence, packaging and dependencies

**No licence file.** The repository carries no `LICENSE`, so by default no permission is
granted to reuse the code. Cite the paper, read the algorithms, and ask the authors before
vendoring any of it.

**No packaging.** Two files, `EigROQ.py` and `Use_EigROQ.py`, imported by sitting
next to them. There are no tests and no version.

**Pinned to LAL.** `import lal, lalsimulation` at the top, and the default
approximant is `lalsimulation.IMRPhenomPv2`. See
[`../lalsuite/SKILL.md`](../lalsuite/SKILL.md).

**Last touched 2023-07-26**, five days before the paper appeared; it is the artefact of
that paper.

## Entry point

```python
import EigROQ

EigROQ.EigROQ(mc_low=..., mc_high=..., q_low=..., q_high=...,
              basis_type='linear',      # then again with 'quadratic'
              seglen=..., f_min=20, f_max=1024,
              approximant=lalsimulation.IMRPhenomPv2,
              ROB_tol0=1e-2, ROB_tolf=1e-6, EIM_tol=1e-4)
EigROQ.ROQparams(...)     # write the parameter file
EigROQ.TestROQ(...)       # validate against Ntests random points
```

`Use_EigROQ.py` runs exactly this sequence and is the intended template.

## Conventions and traps

**Two bases.** `basis_type='linear'` and `basis_type='quadratic'` are separate runs. The
linear basis serves the `(d|h)` term of the likelihood and the quadratic serves `(h|h)`.
Building only the linear one gives a wrong quadrature with no warning, because the `(h|h)`
term is smooth and the result looks plausible.

**Eigendecomposition.** `M_AB` forms the matrix of inner
products over the training set and `sorted_eig_M_AB` diagonalises it, so the basis comes
from the dominant eigenvectors rather than from a pure greedy sweep. `EIG_ROB` then adds
training points where the tolerance is not met. This is a different route to the same
object as [`../rompy/SKILL.md`](../rompy/SKILL.md)'s `ReducedBasis`.

**Three non-equivalent EIM constructions.**

| Function | Chooses nodes by |
|---|---|
| `create_EIM_orto` | the standard greedy: largest residual norm, one node per basis element |
| `create_EIM_walk_Frob` | local walk minimizing `||A^(-1)||_F` |
| `create_EIM_walk_train` | local walk minimizing the EIM error over the training set |

`create_EIM_orto` is the textbook EIM and carries the conditioning gap; the two walks
reduce it. The walk is `O(n^2)` per step because it updates `A^(-1)` by a rank-one formula
rather than reinverting, which makes it affordable at production basis sizes.
See `skills/pitfalls/surrogate_modeling/eim_nodes_are_not_optimal_nodes.md`.

**The walk is local and moves nodes by `+/-1` in index.** It explores contiguous
neighbours only, so it finds a local optimum reachable by sliding nodes along the frequency
grid, not a global one. The output nodes are better, not optimal.

**`max_weight` guards the training walk.** `create_EIM_walk_train` weights training
elements and `max_weight=1e4` caps how far one badly-represented waveform can drag the node
choice. A single pathological training point can otherwise dominate.

**Tolerances tighten across iterations, `ROB_tol0=1e-2` to `ROB_tolf=1e-6`.** The run is
staged: a cheap coarse basis first, then refinement. `ROB_tol0` is not the accuracy of the
result.

**`TestROQ` defaults to `Ntests=1e7`.** The validation is expensive, and it is the only
check between a basis and a wrong likelihood.
`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md` records why a default
`match` call is not a validation.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). In brief: `EigROQ.py` is the whole library and
`Use_EigROQ.py` is the driver.

## Falling back to exploration

Mapped against commit `84758b3`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`Use_EigROQ.py` first, because it is the only documentation, then `EigROQ` at line 789 for
the driver, then `create_EIM_walk_Frob`.

Probe: build a small basis, take the nodes from `create_EIM_orto` and from
`create_EIM_walk_Frob`, and compare `numpy.linalg.cond` of `basis[:, emp_nodes]` for the
two. The walk should win by a factor of a few, per the knowledge file above. If it does
not, the basis is probably too small for the walk to have room to move.
