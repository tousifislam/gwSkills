---
name: gwBenchmarks
description: >
  A benchmark suite measuring whether an LLM can do gravitational wave physics: eight
  tasks (waveform generation, remnant kicks, orbital dynamics, ringdown QNMs, analytic
  waveforms, model validity, template banks, beyond-GR physics) scored by numeric,
  physics-motivated metrics rather than by text similarity. Load this when evaluating a
  model on GW tasks, adding a benchmark task, or interpreting gwBenchmarks scores.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [llm_agents]
package: gwbenchmarks
mapped_against: "gwbenchmarks 0.1.0, repository state of 2026-08-19"
repository: https://github.com/tousifislam/gwBenchmarks
repository_access: public
pypi: none
documentation: https://tousifislam.com/gwBenchmarks/
related: [gwAgent, gwModels, gw_remnant, qnmfits]
---

# gwBenchmarks

Eight benchmark tasks, each a `BaseBenchmark` subclass with an `evaluate()` method, run
against LLM backends through a small model registry. The metrics are numeric and
physics-motivated (waveform mismatch, relative error on remnant properties, frequency
accuracy), not prose grading.

`gwSkills` is a companion to this benchmark, hence the `CONTRIBUTING.md` firewall at the
root of `gwSkills`: skills carry task-general knowledge and must never carry
benchmark-specific recipes. When writing a skill, use this map to know what to stay away
from.

## Links

| | |
|---|---|
| Repository | https://github.com/tousifislam/gwBenchmarks |
| PyPI | not on PyPI |
| Install | clone and `pip install -e .` |
| Import | `import gwbenchmarks` |
| Documentation | https://tousifislam.com/gwBenchmarks/ |
| Key papers | [2605.11269](https://arxiv.org/abs/2605.11269), [2602.08833](https://arxiv.org/abs/2602.08833) |

Repository name `gwBenchmarks`, import name `gwbenchmarks`.

## What it is for

| Task | Where to go |
|---|---|
| Run benchmarks | `runner.BenchmarkRunner` |
| The eight tasks | `benchmarks/{waveform,remnant,dynamics,ringdown,analytic,validity,template_bank,new_physics}.py` |
| Add a task | subclass `benchmarks.base.BaseBenchmark` |
| Add a model backend | `models/registry.py`, `models/base.LLMModel` |
| Scoring | `metrics.py` |
| Datasets and their curation | `datasets/<task>/scripts/` |

## Minimal use

```python
from gwbenchmarks import BenchmarkRunner, WaveformBench, get_model

model = get_model("claude-opus")
runner = BenchmarkRunner(benchmarks=[WaveformBench()], models=[model])
results = runner.run()
```

## Conventions and traps

- Running the suite calls paid LLM APIs. Cost scales with tasks times models times
  samples, and there is no free dry-run mode.
- A score is meaningful only against a stated model version and a stated dataset split.
  Model endpoints move under fixed names; record what you actually called.
- Contaminating the benchmark is easy and irreversible: anything published that teaches
  a specific task raises scores without raising competence, hence the firewall rule in
  `../../../CONTRIBUTING.md`.
- The installed package has been observed to be missing a `gemini` model module present
  in the registry. Check `models/registry.py` against the files on disk before assuming
  a backend exists.

## Structure

`CODEMAP.md` in this directory maps the benchmark classes, the model interfaces, the
dataset curation scripts, and the agent-evaluation area.

## Falling back to exploration

Mapped against gwbenchmarks 0.1.0 (repository state of 2026-08-19).

```python
import gwbenchmarks
print(getattr(gwbenchmarks, "__version__", "?"), gwbenchmarks.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something.
