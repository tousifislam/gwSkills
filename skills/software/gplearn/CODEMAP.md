# gplearn: Code Map

> **Provenance.** Mapped against gplearn 0.4.3 with scikit-learn 1.9, installed package
> state of 2026-09-14. Every path below is relative to the installed package root. No path
> here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
gplearn/
├── __init__.py      # version string; exports the genetic, functions and fitness modules
├── genetic.py       # BaseSymbolic, SymbolicRegressor, SymbolicClassifier, SymbolicTransformer
├── _program.py      # _Program: build, mutate, execute, fitness, export_graphviz
├── functions.py     # _Function, make_function, protected functions, _function_map
├── fitness.py       # _Fitness, make_fitness, metrics, _fitness_map
├── utils.py         # check_random_state, _partition_estimators for joblib
└── tests/           # the package's own tests
```

About 2600 lines in total; `genetic.py` is 1530 of them.

## Module guide

### `genetic.py`: the estimators
`BaseSymbolic.fit(X, y, sample_weight=None)` validates arguments, builds the cumulative
method probabilities (and raises if `p_crossover + p_subtree_mutation + p_hoist_mutation +
p_point_mutation > 1`), then runs generations through `_parallel_evolve`, which does
tournament selection and applies crossover or a mutation to each winner. Inputs are
validated with scikit-learn's `validate_data`, which is why `0.4.3` needs scikit-learn
`>= 1.8`.

| class | default metric | output |
|---|---|---|
| `SymbolicRegressor` | `mean absolute error` | `_program`, `predict` |
| `SymbolicTransformer` | `pearson` | `hall_of_fame` best `n_components` programs, `transform` |
| `SymbolicClassifier` | `log loss` | `_program` through a sigmoid, `predict_proba` |

Shared defaults: `population_size=1000`, `generations=20`, `tournament_size=20`,
`const_range=(-1.0, 1.0)`, `init_depth=(2, 6)`, `init_method="half and half"`,
`function_set=("add", "sub", "mul", "div")`, `parsimony_coefficient=0.001`,
`p_crossover=0.9`, the three mutation probabilities `0.01` each, `p_point_replace=0.05`,
`max_samples=1.0`, `low_memory=False`, `n_jobs=1`. `max_samples < 1` enables out-of-bag
fitness, `oob_fitness_`; `low_memory=True` discards parent generations.
`SymbolicRegressor.__str__` returns the program string.

### `_program.py`: `_Program`
A program is a flat prefix list of `_Function` nodes, integer feature indices and float
constants. `build_program` grows a random tree within `init_depth`; `crossover`,
`subtree_mutation`, `hoist_mutation` and `point_mutation` produce offspring;
`execute(X)` evaluates the prefix list with a stack; `raw_fitness` applies the metric and
`fitness` subtracts or adds `parsimony_coefficient * length_` according to the metric's
direction. `length_` and `depth_` are node count and tree depth. `export_graphviz` writes a
dot tree. There is no constant-optimisation step anywhere in the module.

### `functions.py`: the function set
`_Function(function, name, arity)` wraps a numpy callable. `make_function(function, name,
arity, wrap=True)` checks arity, output shape, and **closure**: the function must return
finite values on all-zero and all-minus-one inputs, otherwise it raises. The protected
built-ins:

- `_protected_division`: `x1 / x2`, or `1` where `abs(x2) <= 0.001`
- `_protected_log`: `log(abs(x1))`, or `0` where `abs(x1) <= 0.001`
- `_protected_sqrt`: `sqrt(abs(x1))`
- `_protected_inverse`: `1 / x1`, or `0` where `abs(x1) <= 0.001`

`_function_map` names `add`, `sub`, `mul`, `div`, `sqrt`, `log`, `abs`, `neg`, `inv`, `max`,
`min`, `sin`, `cos`, `tan`.

### `fitness.py`: metrics
`_fitness_map`: `pearson`, `spearman` (weighted, greater is better), `mean absolute error`,
`mse`, `rmse`, `log loss` (smaller is better). `make_fitness(function, greater_is_better,
wrap=True)` adds a custom metric.

## Dependencies

`numpy`, `scikit-learn >= 1.8`, `joblib >= 1.3`, `scipy` (rank data for `spearman`).
Python `>= 3.11`.

## Verified behaviour

Established by direct call against `gplearn 0.4.3` with scikit-learn `1.9`:

| Call | Result |
|---|---|
| `_protected_division([1, 1, 1, 2, -4], [0, 1e-4, 1e-2, 0, 0])` | `[1, 1, 100, 1, 1]` |
| `_protected_log([0, 1e-4, -2, 4])` | `[0, 0, 0.693, 1.386]` |
| `_protected_sqrt([-4, 4])` | `[2, 2]` |
| `_protected_inverse([0, 1e-4, 0.5])` | `[0, 0, 2]` |
| fit `y = x0^2 - x1 + 0.5`, 2000 × 15 generations | `sub(add(add(X0, 0.489), mul(X0, X0)), add(X0, X1))`, relative RMS `0.016` |
| fit `y = 30 x0` | 15-node program built from `div(X0, -0.036)` and `div(X0, -0.775)`, relative RMS `5e-4` |
| target of scale `1e-3`, `parsimony_coefficient=0.001` | `sub(X0, X0)`, relative RMS `1.13` |
| same target, `parsimony_coefficient="auto"` | a program of hundreds of nodes, relative RMS `1.13` |
| probabilities summing above one | `ValueError`: should total to 1.0 or less |
| `feature_names=["q", "t"]` | program printed with `q`, `t` |
