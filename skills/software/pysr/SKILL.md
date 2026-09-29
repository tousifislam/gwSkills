---
name: pysr
description: >
  Symbolic regression by multi-population evolution, a scikit-learn style Python front end
  over the Julia package SymbolicRegression.jl. Load this before searching for a closed-form
  expression for a waveform amplitude, frequency, residual or fit coefficient, before
  quoting an expression PySR returned, or before comparing it against another regressor.
  Covers which equation `predict` and `sympy` actually use, why a seed alone does not make a
  run reproducible, the renamed `loss` argument, the variable names it refuses, the Julia
  installation that happens at import, and where results are written.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [machine_learning, waveform_modelling]
package: pysr
mapped_against: "pysr 1.5.10 with SymbolicRegression.jl ~1.11, installed package state of 2026-09-14"
repository: https://github.com/MilesCranmer/PySR
repository_access: public
pypi: https://pypi.org/project/pysr/
documentation: https://ai.damtp.cam.ac.uk/pysr/
related: [gplearn, gwAgent, gwBenchmarks]
knowledge:
  - knowledge/03_waveform_modelling/the_parametric_fit_is_the_remaining_free_choice.md
---

# pysr

Miles Cranmer's PySR searches for analytic expressions by evolving expression trees in many
populations that migrate between each other, with constants optimised numerically inside the
search. The Python package is a front end: the search itself runs in Julia, in
`SymbolicRegression.jl`, reached through `juliacall`. The method paper is Cranmer 2023,
arXiv:2305.01582.

A fit returns a Pareto front: one best equation per complexity. Which of them a downstream
call uses is set by a selection rule whose default is not the most accurate row (first trap
below).

## Links

| | |
|---|---|
| Repository | https://github.com/MilesCranmer/PySR |
| PyPI | https://pypi.org/project/pysr/ |
| Documentation | https://ai.damtp.cam.ac.uk/pysr/ |
| Paper | https://arxiv.org/abs/2305.01582 |
| Julia backend | https://github.com/MilesCranmer/SymbolicRegression.jl |

Install with `pip install pysr`. The first `import pysr` installs Julia and the backend if
they are missing (see traps).

## Entry point

```python
from pysr import PySRRegressor

model = PySRRegressor(
    niterations=100,
    binary_operators=["+", "-", "*", "/"],
    unary_operators=["cos", "exp", "log"],
    maxsize=30,
    elementwise_loss="loss(prediction, target) = (prediction - target)^2",
    model_selection="accuracy",
    deterministic=True, parallelism="serial", random_state=0,
    output_directory="pysr_runs",
)
model.fit(X, y, variable_names=["q", "t"])

model.equations_          # the Pareto front, one row per complexity
model.get_best()          # the row model_selection chose
model.sympy()             # that row as a sympy expression
model.predict(X, index=3) # evaluate a specific row
```

`equations_` columns: `complexity`, `loss`, `equation`, `score`, `sympy_format`,
`lambda_format`.

## Conventions and traps

**`predict`, `sympy` and `get_best` use `model_selection`.** With `model_selection="best"` (the default) PySR keeps the equations
whose loss is within a factor `1.5` of the minimum and takes the one with the highest
`score`, the negated slope of log-loss against complexity. In a verified run the default
selected row 7 (loss `0.327`) over row 9 (loss `0.221`), and the two rows' predictions
differed by up to `0.88` on the training data. For the lowest-loss row, set
`model_selection="accuracy"` or pass `index=` explicitly, and say which rule chose any
expression you quote.

**A seed alone does not make a run reproducible.** `random_state=0` with the default
parallelism gave different fronts on two identical runs. Reproducibility needs
`deterministic=True`, `parallelism="serial"` and `random_state` together;
`deterministic=True` without serial parallelism raises `ValueError`. Serial runs are slower.

**`loss=` is the old name.** It still works and emits a `FutureWarning`: "`loss` has been
renamed to `elementwise_loss`". The full-objective argument moved in the same way,
`full_objective` to `loss_function`, and `npop` to `population_size`
(`deprecated.py`, `DEPRECATED_KWARGS`).

**The loss string is Julia.** `elementwise_loss` is Julia source evaluated per sample, so
`^` is power and `abs`, `max` are Julia's. A relative loss such as
`abs(prediction - target) / (abs(target) + 1e-10)` weights points where the target passes
through zero heavily, which for an oscillating waveform is most of them; fit an amplitude
or a phase rather than the oscillating real part if you want a relative loss.

**Variable names must be valid sympy symbols that are not sympy functions.** `E`, `S` and
`N` are refused with `ValueError: Variable name E is already a function name`; so is any
name with characters outside letters, digits, underscores and subscript digits.

**Defaults are small and unpenalised.** `niterations=100`, `populations=31`,
`population_size=27`, `maxsize=30`, `parsimony=0.0`, with complexity controlled through
`adaptive_parsimony_scaling=1040.0` and `maxsize`. Population sizes below
`tournament_selection_n` raise `ValueError`, typically when shrinking a run for a quick test.

**Complexity is a node count.** Every operator, variable and
constant counts `1` unless `complexity_of_operators`, `complexity_of_constants` or
`complexity_of_variables` say otherwise. An equation of complexity `12` can contain
nested `exp` and `log` that no post-Newtonian expression would. See the knowledge pairing for what symbolic
regression has and has not delivered on waveform fits.

**Constants are float32 by default.** `precision=32` governs the search; in a verified run a
coefficient of `123.456` was still recovered to the printed digits, but for coefficients
needing more than about seven significant figures set `precision=64` and re-optimise the
constants of the chosen expression in Python before quoting them.

**Results are written to disk on every fit.** Each run creates
`output_directory/run_id/` holding `hall_of_fame.csv`, its `.bak` and `checkpoint.pkl`;
`run_id` defaults to a timestamp plus a random suffix. `PySRRegressor.from_file(run_directory=...)`
reloads a run. Without `output_directory` the files go to an `outputs/` directory under the
working directory, which fills up across many runs.

**Julia is installed and resolved at import time.** `import pysr` imports `juliacall`, which
reads the package's `juliapkg.json` (here `SymbolicRegression ~1.11.0` and a Julia
compatibility range starting at `1.10`) and installs or resolves Julia packages into one
Julia project per Python environment. The first import can therefore take minutes and needs
network access; later imports took `3.4 s`. PySR sets `PYTHON_JULIACALL_HANDLE_SIGNALS=yes`,
`PYTHON_JULIACALL_THREADS=auto` and `PYTHON_JULIACALL_OPTLEVEL=3` if unset, and warns if
`juliacall` was imported before it, because it can then no longer set them.

**Other packages that use `juliapkg` share that Julia project.** `sxs` declares its own
`juliapkg.json` for the `PostNewtonian` Julia extension. Two packages resolving into one Julia
project can pin incompatible dependencies, and PySR and the `sxs` Julia extension have not
coexisted reliably in one environment. Keep them in separate environments, or disable one
package's Julia requirements, and check `import pysr` still resolves after installing
anything else that uses `juliapkg`.

**Upstream is on `2.x`.** Mapped version: `pysr 1.5.10`; the upstream repository is on the
`2.x` series (`v2.4.0` at the time of mapping). Check every name here against `2.x` before use.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). In brief: `sr.py` holds `PySRRegressor` and the
model-selection rule, `julia_import.py` and `julia_helpers.py` start Julia, `export_*.py`
turn equations into sympy, numpy, JAX, PyTorch and LaTeX, `expression_specs.py` defines
template and parametric expressions, `denoising.py` and `feature_selection.py` are optional
preprocessing, and `deprecated.py` maps old argument names to new ones.

## Falling back to exploration

Mapped against `pysr 1.5.10`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): check
`pysr.__version__`, read `inspect.signature(pysr.PySRRegressor.__init__)` for the arguments
that exist, then `sr.py` for the behaviour you need. A cheap probe of both the Julia
installation and the selection rule is a serial deterministic fit to
`y = 2.5 cos(x0) + x1^2 - 0.3` with `niterations=20`, followed by comparing
`model.get_best().name` with `model.equations_["loss"].idxmin()`.
