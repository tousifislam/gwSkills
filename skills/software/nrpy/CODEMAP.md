# nrpy: module guide

**Provenance.** Read at commit `d82c1e3`, 2026-08-31, on 2026-09-02. Python and SymPy,
emitting C, CUDA and more. **If the code in front of you disagrees with this map,
the code wins.** This is NRPy version 2, not the notebook-based NRPy+.

## Layout

| Path | Role |
|---|---|
| `nrpy/equations/` | **The symbolic physics** |
| `nrpy/infrastructures/` | **Backend-specific emission** |
| `nrpy/examples/` | Runnable project generators |
| `nrpy/helpers/` | Shared support, including caching |
| `nrpy/c_codegen.py`, `c_function.py` | C emission |
| `nrpy/py_codegen.py` | Python emission |
| `nrpy/finite_difference.py` | **Stencil generation** |
| `nrpy/indexedexp.py` | **Tensor algebra: indices and symmetries** |
| `nrpy/grid.py` | Grid and gridfunction registration |
| `nrpy/params.py` | Parameter registration |
| `bin/`, `raw/` | |
| `AGENTS.md`, `CLAUDE.md`, `coding_style.md` | Contributor expectations |

## `nrpy/infrastructures/`

| Backend | Emits |
|---|---|
| `BHaH` | **BlackHoles@Home**, standalone C, the flagship |
| `ETLegacy` | Einstein Toolkit thorns |
| `CarpetX` | CarpetX-based Einstein Toolkit |
| `superB` | Charm++ projects |
| `JAX` | JAX and Python workflows |

**One physics module, five emissions.** Test on the backend you will run.

## The separation that defines the design

```
nrpy/equations/         the physics, symbolic, backend agnostic
        |
nrpy/indexedexp.py      tensor algebra: free and dummy indices, symmetries
nrpy/finite_difference.py  stencils, order as a parameter
        |
nrpy/c_codegen.py       common subexpression elimination, emission
        |
nrpy/infrastructures/   backend-specific project structure
        |
nrpy/examples/          runnable generators producing whole projects
```

**A bug lives on one side of the equations/infrastructures line**, and knowing which halves
the search.

## Reading order

1. An `nrpy/examples/` generator, run it and read the output
2. The corresponding module in `nrpy/equations/`
3. `indexedexp.py`
4. `finite_difference.py`
5. `infrastructures/BHaH/`
