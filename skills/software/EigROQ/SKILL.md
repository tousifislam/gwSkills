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

`EigROQ` builds **reduced-order quadratures** for gravitational-wave likelihood
evaluation. It accompanies Morras, Nuno Siles and Garcia-Bellido, *Phys. Rev. D* **108**,
123025, arXiv:2307.16610.

**This map exists mostly for one function.** `create_EIM_walk_Frob` is, as far as this
repository has found, **the deployed answer to a gap the knowledge tree derives
independently.**
`skills/knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md`
records at v0.2.0 that the EIM optimizes invertibility rather than conditioning, and
measures a `2.4x` to `3.9x` conditioning gap that a local node swap recovers.
**`create_EIM_walk_Frob` starts at the standard EIM nodes and walks them to minimize
`||A^(-1)||_F`.** That objective is `sum_i sigma_i^(-2)`, a smooth surrogate for the
amplification `1/sigma_min`, bracketing it between `1` and `sqrt(n)`. The remedy is in
production, not merely proposed.

## Links

| | |
|---|---|
| Repository | https://github.com/gmorras/EigROQ |
| PyPI | not on PyPI |
| Documentation | none; the README is two lines and `Use_EigROQ.py` is the manual |

## Read this before relying on it

**There is no licence file.** The repository carries no `LICENSE`, so **the default is that
no permission is granted to reuse the code**. Cite the paper, read the algorithms, and ask
the authors before vendoring any of it.

**There is no packaging.** Two files, `EigROQ.py` and `Use_EigROQ.py`, imported by sitting
next to them. There are no tests and no version.

**It is pinned to LAL.** `import lal, lalsimulation` at the top, and the default
approximant is `lalsimulation.IMRPhenomPv2`. See
[`../lalsuite/SKILL.md`](../lalsuite/SKILL.md).

**Last touched 2023-07-26**, five days before the paper appeared. Treat it as the
artefact of that paper.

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

**You must build two bases, not one.** `basis_type='linear'` and `basis_type='quadratic'`
are separate runs. The linear basis serves the `(d|h)` term of the likelihood and the
quadratic serves `(h|h)`. **Building only the linear one gives a quadrature that is wrong
in a way that does not announce itself**, because the `(h|h)` term is smooth and the result
looks plausible.

**The eigendecomposition is the point of the name.** `M_AB` forms the matrix of inner
products over the training set and `sorted_eig_M_AB` diagonalises it, so the basis comes
from the dominant eigenvectors rather than from a pure greedy sweep. `EIG_ROB` then adds
training points where the tolerance is not met. **This is a different route to the same
object** as [`../rompy/SKILL.md`](../rompy/SKILL.md)'s `ReducedBasis`.

**Three EIM constructions are offered, and they are not equivalent.**

| Function | Chooses nodes by |
|---|---|
| `create_EIM_orto` | the standard greedy: largest residual norm, one node per basis element |
| `create_EIM_walk_Frob` | local walk minimizing `||A^(-1)||_F` |
| `create_EIM_walk_train` | local walk minimizing the EIM error over the training set |

**`create_EIM_orto` is the textbook EIM and carries the conditioning gap.** The two walks
are the improvement. The walk is `O(n^2)` per step because it updates `A^(-1)` by a rank-one
formula rather than reinverting, which is why it is affordable at production basis sizes.
See `skills/pitfalls/surrogate_modeling/eim_nodes_are_not_optimal_nodes.md`.

**The walk is local and moves nodes by `+/-1` in index.** It explores contiguous
neighbours only, so it finds a local optimum reachable by sliding nodes along the frequency
grid, not a global one. **Do not read the output as optimal nodes**; read it as better
nodes.

**`max_weight` guards the training walk.** `create_EIM_walk_train` weights training
elements and `max_weight=1e4` caps how far one badly-represented waveform can drag the node
choice. A single pathological training point can otherwise dominate.

**Tolerances tighten across iterations, `ROB_tol0=1e-2` to `ROB_tolf=1e-6`.** The run is
staged: a cheap coarse basis first, then refinement. Reading `ROB_tol0` as the accuracy of
the result is a misreading.

**`TestROQ` defaults to `Ntests=1e7`.** The validation is far more expensive than it
looks, and it is the only thing standing between a basis and a wrong likelihood.
`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md` records why a default
`match` call is not a validation.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `EigROQ.py` is the whole library and
`Use_EigROQ.py` is the driver.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `84758b3`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`Use_EigROQ.py` first, because it is the only documentation, then `EigROQ` at line 789 for
the driver, then `create_EIM_walk_Frob`.

A good probe: build a small basis, take the nodes from `create_EIM_orto` and from
`create_EIM_walk_Frob`, and **compare `numpy.linalg.cond` of `basis[:, emp_nodes]` for the
two**. The knowledge tree predicts the walk wins by a factor of a few. If it does not, the
basis is probably too small for the walk to have room to move.
