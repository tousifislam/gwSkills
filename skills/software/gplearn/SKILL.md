---
name: gplearn
description: >
  Genetic-programming symbolic regression in pure Python with a scikit-learn API. Load this
  before running SymbolicRegressor on waveform or fit data, before transcribing a gplearn
  program into a formula, or before comparing it with PySR. Covers the protected division,
  logarithm, square root and inverse that make a printed program differ from the formula it
  appears to be, the parsimony penalty that is absolute in target units and can collapse a
  fit to a constant, the constant range that forces large coefficients into division tricks,
  the default metric, and the missing exponential.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [machine_learning, waveform_modelling]
package: gplearn
mapped_against: "gplearn 0.4.3 with scikit-learn 1.9, installed package state of 2026-09-14"
repository: https://github.com/trevorstephens/gplearn
repository_access: public
pypi: https://pypi.org/project/gplearn/
documentation: https://gplearn.readthedocs.io/en/stable/
related: [pysr, gwAgent, gwBenchmarks]
knowledge:
  - knowledge/03_waveform_modelling/the_parametric_fit_is_the_remaining_free_choice.md
---

# gplearn

Trevor Stephens' gplearn evolves programs, trees of functions over input columns and random
constants, by tournament selection with crossover, subtree, hoist and point mutation. It is
pure Python on numpy and joblib, with scikit-learn estimators: `SymbolicRegressor`,
`SymbolicTransformer` for feature construction, and `SymbolicClassifier`.

**It is the simpler of the two symbolic-regression maps here.** Compared with
[`pysr`](../pysr/SKILL.md) it has no Julia dependency and installs anywhere, returns one
program rather than a Pareto front, and has no numerical optimisation of constants.

## Links

| | |
|---|---|
| Repository | https://github.com/trevorstephens/gplearn |
| PyPI | https://pypi.org/project/gplearn/ |
| Documentation | https://gplearn.readthedocs.io/en/stable/ |

Install with `pip install gplearn`. Version `0.4.3` requires Python `>= 3.11` and
scikit-learn `>= 1.8`.

## Entry point

```python
from gplearn.genetic import SymbolicRegressor

est = SymbolicRegressor(
    population_size=2000,
    generations=20,
    function_set=("add", "sub", "mul", "div"),
    metric="mse",
    parsimony_coefficient=0.001,
    feature_names=["q", "t"],
    random_state=0,
)
est.fit(X, y)

print(est)              # the program as a LISP-like string, e.g. sub(add(q, 0.489), mul(q, q))
est.predict(X)
est._program.length_    # node count
est._program.depth_
```

## Conventions and traps

**`div`, `log`, `sqrt` and `inv` are protected versions, not the functions their names
suggest.** From `functions.py`, verified by call:

| printed | computes |
|---|---|
| `div(a, b)` | `a / b` where `abs(b) > 0.001`, otherwise **`1`** |
| `log(a)` | `log(abs(a))` where `abs(a) > 0.001`, otherwise **`0`** |
| `sqrt(a)` | `sqrt(abs(a))` |
| `inv(a)` | `1 / a` where `abs(a) > 0.001`, otherwise **`0`** |

A program transcribed literally into sympy or Mathematica is therefore a different function
wherever an argument is negative or near zero. Before quoting a program as a closed form,
either check that no argument crosses those regions on the data, or evaluate the
transcription against `est.predict` on the full input range.

**The parsimony penalty is absolute, in the units of the metric.** Fitness is the raw metric
plus `parsimony_coefficient` times program length. For a target of order `1e-3` the default
`0.001` outweighs any achievable error reduction: a verified fit collapsed to the program
`sub(X0, X0)`, identically zero, with relative RMS error `1.13`. `parsimony_coefficient="auto"`
did not rescue it; the program bloated to hundreds of nodes with the same error. **Scale the
target to order unity before fitting**, and undo the scale in the final expression.

**Constants come only from `const_range`, default `(-1, 1)`, and are never optimised.**
They are drawn at initialisation and changed only by point mutation. A coefficient outside
the range has to be built from operations: fitting `y = 30 x0` returned
`sub(sub(add(X0, add(X0, mul(-0.708, X0))), div(X0, -0.036)), div(X0, -0.775))`, fifteen nodes
that are numerically fine and physically unreadable. Widen `const_range`, rescale inputs
and target, or refit the constants of the final program with `scipy.optimize`.

**The default metric is mean absolute error**, not mean squared error, for
`SymbolicRegressor`. `SymbolicTransformer` defaults to `pearson`, a correlation that ignores
scale and offset. State the metric with any reported fitness.

**There is no exponential or power in the built-in set.** The available names are `add`,
`sub`, `mul`, `div`, `sqrt`, `log`, `abs`, `neg`, `inv`, `max`, `min`, `sin`, `cos`, `tan`;
the default set is only `add`, `sub`, `mul`, `div`. Damped or chirping behaviour needs a
custom function through `gplearn.functions.make_function`, which rejects any function that
is not finite at zero and at `-1` in every argument, so an unguarded `exp` of a product can
be refused and a protected version has to be written.

**The mutation probabilities must sum to at most one.** `p_crossover`,
`p_subtree_mutation`, `p_hoist_mutation` and `p_point_mutation` above one raise
`ValueError`; the remainder is reproduction.

**`stopping_criteria=0.0` by default**, so every generation runs. Set it in metric units to
stop early.

**There is no sympy export.** The program is a string (`str(est)`) or a graphviz tree
(`est._program.export_graphviz()`); `_program` is a private attribute. Converting to sympy is
a hand transcription, which is where the protected functions above bite.

**`feature_names` changes only the printed names.** With `feature_names=["q", "t"]` a program
prints `q` and `t` in place of `X0` and `X1`; `predict` still takes columns in the training
order.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `genetic.py` holds the three estimators and
the evolution loop, `_program.py` the program tree with mutation, execution and fitness,
`functions.py` the function set and `make_function`, `fitness.py` the metrics and
`make_fitness`.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
`gplearn 0.4.3`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): check
`gplearn.__version__`, read `functions.py` for the exact protection thresholds, and
`inspect.signature(SymbolicRegressor.__init__)` for the defaults. A good probe of the
protection rule is `gplearn.functions._protected_division(np.array([1.0]), np.array([0.0]))`,
which returns `1.0` in this version.
