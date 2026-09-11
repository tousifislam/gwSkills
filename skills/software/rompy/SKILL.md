---
name: rompy
description: >
  Chad Galley's reduced-order modelling toolkit: greedy reduced bases, iterated modified
  Gram-Schmidt, the empirical interpolation method, and reduced-order quadrature rules, for
  arbitrary parametrized problems. Load this to see the algorithms of layer 03 as running
  code rather than as equations. It is the reference implementation behind the surrogate
  literature, and it is unmaintained since 2018, so read it to learn the method, not to
  build a model today.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling]
package: rompy
mapped_against: "rompy at commit 4aebe1f, 2018-06-18, read 2026-09-02"
repository: https://bitbucket.org/chadgalley/rompy
repository_access: public
pypi: https://pypi.org/project/forked-rompy/
documentation: none
related: [gwsurrogate, BHPTNRSurrogate, EigROQ, JenpyROQ, bilby, gwtools]
knowledge:
  - knowledge/03_waveform_modelling/reduced_basis_and_the_greedy_algorithm.md
  - knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md
  - knowledge/03_waveform_modelling/the_parametric_fit_is_the_remaining_free_choice.md
---

# rompy

**RomPy is the reduced-order modelling toolkit the gravitational-wave surrogate literature
was built on.** Its own README names the paper it implements: Field, Galley, Hesthaven,
Kaye and Tiglio, *Phys. Rev. X* **4**, 031006 (arXiv:1308.3565).

**This is the single most useful map in this tree for reading layer 03 as code.**
`skills/knowledge/03_waveform_modelling/reduced_basis_and_the_greedy_algorithm.md` and
`skills/knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md`
derive the greedy algorithm, the empirical interpolation method and reduced-order
quadrature from definitions. **`greedy.py`, `eim.py` and `integrals.py` are those three
things, in about as few lines as they can be written.**

## Links

| | |
|---|---|
| Repository | https://bitbucket.org/chadgalley/rompy |
| PyPI | https://pypi.org/project/forked-rompy/ |
| Documentation | none, beyond the README and the notebooks in `notebooks/` |

## Two traps before you install anything

**`pip install rompy` gets you an ocean wave modelling library.** The name on PyPI belongs
to an unrelated project (`rom-py/rompy`, "Core rompy library for ocean wave modeling").
**The package you want is `forked-rompy`**, Sebastian Khan's Python 3 port.

**The fork's own stated homepage is dead.** `forked-rompy` names
`https://github.com/Cyberface/rompy` as its source, and that URL returns 404. The
Bitbucket repository above is live and is the source of truth. `forked-rompy` was last
released in **June 2020**; the Bitbucket original was last touched in **June 2018**.

**Treat this package as a reference text, not as a dependency.** For building a surrogate
today, [`../gwsurrogate/SKILL.md`](../gwsurrogate/SKILL.md) is maintained and
[`../BHPTNRSurrogate/SKILL.md`](../BHPTNRSurrogate/SKILL.md) is in active use.

## Entry point

```python
import greedy, eim, integrals
```

The package is a flat set of modules rather than a namespaced package, which is part of
why it is best read rather than imported.

## Conventions and traps

**`greedy.py` is the algorithm layer 03 calls Algorithm 1.** It returns the selected
*parameter points*, not only a basis, and that is the property the knowledge file insists
on: the greedy output is a set of training members, so the basis elements are physical
waveforms.

**Orthogonalisation is iterated modified Gram-Schmidt, and the choice matters.** Classical
Gram-Schmidt loses orthogonality catastrophically in floating point for the nearly
degenerate vectors a converging greedy produces. The package reorthogonalises. **If you
reimplement the greedy yourself and skip this, the basis will silently stop being
orthonormal**, and every downstream error estimate is then wrong.

**`eim.py` is the empirical interpolation method, and it optimizes invertibility.**
`skills/knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md`
carries the v0.2.0 correction from arXiv:2009.06151: the EIM makes the Vandermonde-type
matrix **as invertible as possible**, which is not the same as well conditioned, and a
local node swap improves the conditioning by `2.4x` to `3.9x`. **RomPy does the standard
thing**, so the nodes it returns carry that gap. See
`skills/pitfalls/surrogate_modeling/eim_nodes_are_not_optimal_nodes.md`, and
[`../EigROQ/SKILL.md`](../EigROQ/SKILL.md) for a code that closes it.

**`integrals.py` holds the quadrature rules that make reduced-order quadrature possible.**
The ROQ speedup is `L / n`, an operation count, and nothing more.

**`surrogate.py` and `fits.py` are the uncontrolled step.** Steps 1 and 2 of a surrogate
carry error bounds; the parametric fit does not. See
`skills/knowledge/03_waveform_modelling/the_parametric_fit_is_the_remaining_free_choice.md`,
which records where fit error goes: **fitting the orthonormal coefficients is an isometry,
fitting the values at the EIM nodes is amplified by `1/sigma_min`**, about a factor of ten
in the cases measured there.

**`univar.py` and `multivar.py` split by parameter dimension.** The multivariate path is
where the dimensionality wall bites; see
`skills/knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md`.

**Python 2 idioms survive in the Bitbucket original.** Use `forked-rompy` if you intend to
run it under Python 3, and expect to fix things regardless.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
Bitbucket commit `4aebe1f`, and the PyPI fork is a different tree. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `greedy.py` first, then `eim.py`, then
`integrals.py`, in that order, because that is the order the method is built in.

A good probe: run the greedy on a one-parameter family with known smoothness and **plot
the greedy error against basis size on a log-linear axis**. It should be a straight line.
If it is a straight line on log-log instead, the family is not analytically smooth in the
parameter and the exponential convergence layer 03 promises does not apply to it.
