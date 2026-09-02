# rompy: module guide

**Provenance.** Read at Bitbucket commit `4aebe1f`, 2018-06-18, on 2026-09-02. RomPy is a
flat set of modules, not a namespaced package. **If the code in front of you disagrees
with this map, the code wins**, and note that the PyPI package `forked-rompy` is a
separate tree.

## The three modules that are layer 03

| Module | Lines | Holds |
|---|---|---|
| `greedy.py` | `707` | Iterated modified Gram-Schmidt, the reduced basis, cross-validation |
| `eim.py` | `242` | The empirical interpolation method |
| `integrals.py` | `437` | Quadrature rules and the integration used for inner products |

### `greedy.py`

| Object | Role |
|---|---|
| `_IteratedModifiedGramSchmidt` | The orthogonalisation, reapplied until orthogonality holds |
| `GramSchmidt` | Public wrapper on the above |
| `ReducedBasis` | The greedy of layer 03: repeatedly add the worst-represented member |
| `CrossValidation`, `_Kfold` | K-fold validation of a basis against held-out training data |

**`CrossValidation` is worth more attention than its size suggests.** The greedy's own
error is measured on the training set, and
`skills/knowledge/03_waveform_modelling/hp_greedy_and_local_reduced_bases.md` derives that
the training residual stops estimating the true error once the basis dimension approaches
the number of training points. K-fold is the check that catches it.

### `eim.py`

| Object | Role |
|---|---|
| `EmpiricalInterpolant` | Selects the `n` empirical interpolation nodes for `n` basis elements |
| `_solve_triangular` | The triangular solve the nested EIM construction allows |

**The triangular structure is why the EIM is cheap and also why it is greedy.** Each node
is chosen given all previous ones and never revisited. That is exactly the property
arXiv:2009.06151 shows is not optimal, and that
[`../EigROQ/SKILL.md`](../EigROQ/SKILL.md) revisits with a local walk.

### `integrals.py`

`QuadratureRules` and `Integration` build the discrete inner product. Every norm, every
greedy error and every projection in the package flows through these, so **the quadrature
rule is an input to the basis, not a post-processing choice.**

## The fitting and surrogate layer

| Module | Lines | Holds |
|---|---|---|
| `fits.py` | `877` | Polynomial, Chebyshev, Fourier and general curve fitting |
| `univar.py` | `170` | `UnivariateFits`, one parameter |
| `multivar.py` | `101` | `MultivariateFits`, several parameters |
| `surrogate.py` | `523` | `Surrogate`, assembling basis, nodes and fits |

**`fits.py` is the largest module in the package, and it implements the one step with no
error bound.** See
`skills/knowledge/03_waveform_modelling/the_parametric_fit_is_the_remaining_free_choice.md`.
Note `multivar.py` is the smallest of the three: **the multivariate case is the least
developed part of the package**, which matches the review's own closing remark that these
methods are demonstrated in low parameter dimension.

## Support

| Module | Holds |
|---|---|
| `training.py` | `TrainingTools`, `Uniform`, `Random`, `NonUniform` training-set construction |
| `data.py` | `Data`, the container `Surrogate` extends |
| `derivatives.py` | Finite-difference derivatives, `D`, `logD`, `_FD_weights` |
| `lib.py` | Interval rescaling, partitions, allocation, plotting helpers |
| `notebooks/` | The usable documentation |
| `tests/` | `romSpline_test.py`, `EmpiricalInterpolant_test.py` |

**`training.py` deserves a look before `surrogate.py`.** The choice between `Uniform`,
`Random` and `NonUniform` training sets is the choice
`skills/knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md`
is about, and at under three points per dimension it is not a detail.

## Reading order

1. `greedy.py`, `ReducedBasis` and `_IteratedModifiedGramSchmidt`
2. `eim.py`, `EmpiricalInterpolant`
3. `integrals.py`, to see what the inner product actually is
4. `surrogate.py`, to see the four steps assembled
5. `fits.py` last, and with the least trust
