# pysr: Code Map

> **Provenance.** Mapped against pysr 1.5.10 with SymbolicRegression.jl ~1.11, installed
> package state of 2026-09-14. Every path below is relative to the installed package root.
> No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
pysr/
├── __init__.py                 # imports Julia first, then exports PySRRegressor and helpers
├── __main__.py                 # `python -m pysr` command-line entry
├── _cli/main.py                # the CLI: install and test commands
├── sr.py                       # PySRRegressor, model selection, scoring, parallelism mapping
├── julia_import.py             # sets juliacall environment variables, imports Julia
├── julia_helpers.py            # Julia initialisation and data conversion
├── julia_registry_helpers.py   # registry fallback during Julia package operations
├── julia_extensions.py         # optional Julia extensions (e.g. autodiff backends)
├── juliapkg.json               # the Julia dependencies resolved at import
├── expression_specs.py         # ExpressionSpec, TemplateExpressionSpec, ParametricExpressionSpec
├── export.py                   # shared export plumbing
├── export_sympy.py             # equation strings to sympy
├── export_numpy.py             # sympy to numpy callables (lambda_format)
├── export_jax.py               # sympy2jax
├── export_torch.py             # sympy2torch
├── export_latex.py             # LaTeX strings and tables
├── denoising.py                # optional Gaussian-process denoising of y before the search
├── feature_selection.py        # optional select_k_features preprocessing
├── logger_specs.py             # TensorBoardLoggerSpec
├── deprecated.py               # removed functions and DEPRECATED_KWARGS renames
├── sklearn_monkeypatch.py      # scikit-learn validation patch
├── param_groupings.yml         # documentation grouping of the constructor arguments
├── utils.py                    # argument checks and helpers
└── test/                       # the package's own tests
```

## Module guide

### `__init__.py`: the public surface
Imports `julia_import` before anything else, so importing `pysr` starts Julia. Exports
`PySRRegressor`, `sympy2jax`, `sympy2torch`, the expression specs, `TensorBoardLoggerSpec`,
`load_all_packages`, `jl` and `SymbolicRegression`, and the deprecated stubs `best`,
`best_row`, `best_tex`, `best_callable`, `install`, `pysr`, which only raise or warn.

### `sr.py`: `PySRRegressor`
A scikit-learn estimator (`MultiOutputMixin`, `RegressorMixin`, `BaseEstimator`) with 95
constructor arguments. The methods that matter:

| method | does |
|---|---|
| `fit(X, y, weights=None, variable_names=None, X_units=None, y_units=None, ...)` | runs the Julia search, fills `equations_` |
| `predict(X, index=None)` | evaluates the `model_selection` row, or row `index` |
| `get_best(index=None)` | the chosen row of `equations_` |
| `sympy`, `latex`, `jax`, `pytorch` | exports of the chosen row, or of `index` |
| `from_file(run_directory=...)` | reload a previous run |
| `refresh(run_directory=None)` | re-read the hall of fame from disk |
| `get_hof()` | the hall of fame as a DataFrame |

Module-level functions:

- `idx_model_selection(equations, model_selection)` implements `"accuracy"` (minimum
  loss), `"best"` (maximum score among losses within `1.5` times the minimum) and
  `"score"` (maximum score); it falls back to `"accuracy"` when no `score` column exists.
- `calculate_scores` defines score as the negated change in log-loss per unit complexity.
- `_map_parallelism_params` reconciles `parallelism` and `procs`.
- `_check_assertions` validates shapes, variable names (via
  `assert_valid_sympy_symbol`) and units.

The determinism rule lives in `_run`: `deterministic=True` without
`parallelism="serial"` raises, and `random_state` without both emits a warning.

### `julia_import.py` and `julia_helpers.py`: starting Julia
`julia_import.py` warns if `juliacall` was already imported, sets
`PYTHON_JULIACALL_HANDLE_SIGNALS`, `PYTHON_JULIACALL_THREADS` and
`PYTHON_JULIACALL_OPTLEVEL` defaults, then imports `juliacall.Main as jl`, with a registry
fallback from `julia_registry_helpers.py`. `julia_helpers.py` converts arrays and loads the
backend.

### `export_*.py`: getting an expression out
`export_sympy.py` parses equation strings with the operator mappings (extend with
`extra_sympy_mappings` for custom operators), `export_numpy.py` builds the `lambda_format`
callables used by `predict`, `export_jax.py` and `export_torch.py` convert sympy trees for
differentiable use, `export_latex.py` writes LaTeX and tables.

### `expression_specs.py`: structured searches
`TemplateExpressionSpec` fixes an outer functional form and searches only for sub-expressions;
`ParametricExpressionSpec` adds per-category parameters, used with `predict(..., category=)`.
This is the route to imposing a physics skeleton on the search.

### `deprecated.py`: old names
`DEPRECATED_KWARGS` maps camelCase and old arguments to current ones, including
`loss -> elementwise_loss`, `full_objective -> loss_function`, `npop -> population_size`.

## Dependencies

Python: `juliacall`, `numpy`, `pandas`, `scikit-learn`, `sympy`, `click`,
`typing-extensions`. Julia, from `juliapkg.json`: `SymbolicRegression ~1.11.0`,
`Serialization`. Optional: `jax`, `torch` for the corresponding exports.

## Verified behaviour

Established by direct call against `pysr 1.5.10`:

| Call | Result |
|---|---|
| `import pysr`, Julia already installed | `3.4 s` |
| 200 points, `niterations=20`, 4 populations of 30, serial | fit in `5.2 s` |
| `PySRRegressor(loss=...)` | `FutureWarning`, value stored as `elementwise_loss` |
| default `model_selection="best"` on that fit | selected row 7, loss `0.327`; row 9 had loss `0.221` |
| `predict(X)` against `predict(X, index=9)` | maximum difference `0.88` |
| `random_state=0`, default parallelism, two runs | different equation fronts |
| `deterministic=True, parallelism="serial", random_state=0`, two runs | identical fronts |
| `deterministic=True` with default parallelism | `ValueError` naming `parallelism='serial'` |
| `variable_names=["E", "t"]`, `["S", "t"]`, `["q", "N"]` | `ValueError`: already a function name |
| target `123.456 x0`, `precision=32` | best equation `x0 * 123.456` |
| files written per run | `hall_of_fame.csv`, `hall_of_fame.csv.bak`, `checkpoint.pkl` under `output_directory/run_id/` |
