---
name: gwAgent
description: >
  A project repository, not a package: two research workflows, one using LLMs to discover
  interpretable analytic expressions for eccentric waveform modulations (reaching LIGO
  mismatch of order 7e-4), one a numba implementation of fast eccentric EOB dynamics.
  Load this when reproducing the gwAgent paper, working on LLM-driven symbolic waveform
  modelling, or reusing the eccentric EOB dynamics implementation.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [llm_agents, waveform_modelling]
package: not a Python package
mapped_against: "unversioned, repository state of 2026-05-13"
repository: https://github.com/tousifislam/gwAgent
repository_access: public
pypi: none
documentation: repository global_workflow.md
related: [gwBenchmarks, gwModeller, gwMiner, teobresums]
---

# gwAgent

The demonstration half of the pair whose measurement half is `gwBenchmarks`: it shows an
agentic workflow doing GW modelling rather than scoring one. Two independent pieces live
here.

`modulation_learning/` drives an LLM to search for interpretable closed-form expressions
approximating eccentric waveform modulations, with Pareto analysis over accuracy against
expression complexity. `dynamics_implementation/` is a numba implementation of eccentric
EOB dynamics: Hamiltonian, flux, evolution equations, eccentricity corrections, mode
construction.

## Links

| | |
|---|---|
| Repository | https://github.com/tousifislam/gwAgent |
| PyPI | not on PyPI |
| Install | not a package; run scripts from a checkout |
| Documentation | `global_workflow.md` in the repository |
| Key paper | [2605.11280](https://arxiv.org/abs/2605.11280) |

## What it is for

| Task | Where to go |
|---|---|
| Eccentric EOB dynamics integrator | `dynamics_implementation/src/dynamics.py` |
| EOB Hamiltonian, flux, ODE system | `dynamics_implementation/src/{hamiltonian,flux,evolution_equations}.py` |
| Eccentricity corrections | `dynamics_implementation/src/ecc_{corrections,mode_corrections}.py` |
| LLM-driven expression search | `modulation_learning/spin/scripts/fit.py` |
| Interpretability and Pareto analysis | `modulation_learning/spin/interpretability/` |
| Validation against references | `dynamics_implementation/comparison_scripts/` |

## Conventions and traps

- **This is a project repository.** There is no installable package, no stable API, and
  no promise that a script runs unchanged outside its original environment. Treat every
  path in it as a research artifact.
- The `modulation_learning` workflow calls a paid LLM API and its results depend on the
  model version used. A rerun with a different model is a different experiment.
- Numba compilation dominates first-call time in `dynamics_implementation`. A slow first
  evaluation is expected, not a bug.
- Reference material under `context/` includes Mathematica supplements from published
  papers. Check licensing before redistributing anything from there.

## Structure

`CODEMAP.md` in this directory maps both workflows and their scripts.

## Falling back to exploration

Mapped against an **unversioned** checkout (repository state of 2026-05-13). Research
repositories drift faster than packages, and this one has no version to check against.

Read `global_workflow.md` and the comparison scripts before running anything; then go to
[`../EXPLORATION.md`](../EXPLORATION.md). This map lists what was found; it never proves
what is absent.
