# gwBenchmarks — Code Map

> **Provenance.** Mapped against gwbenchmarks 0.1.0, repository state of 2026-08-19.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
gwBenchmarks/
├── pyproject.toml
├── gwbenchmarks/
│   ├── __init__.py                      # exports all 8 benchmark classes + BenchmarkRunner
│   ├── runner.py                       # BenchmarkRunner — orchestrates benchmark evaluation
│   ├── metrics.py                      # physics-motivated numeric metrics
│   ├── plot_settings.py                # matplotlib styling
│   ├── rg_tail_reference.py            # ringdown tail reference data
│   ├── benchmarks/
│   │   ├── base.py                     # BaseBenchmark — abstract base class
│   │   ├── waveform.py                 # WaveformBench — waveform generation accuracy
│   │   ├── remnant.py                  # RemnantBench — remnant kick velocity prediction
│   │   ├── dynamics.py                 # DynamicsBench — orbital dynamics implementation
│   │   ├── ringdown.py                 # RingdownBench — QNM frequency prediction
│   │   ├── analytic.py                 # AnalyticBench — analytic waveform expressions
│   │   ├── validity.py                 # ValidityBench — model validity range assessment
│   │   ├── template_bank.py           # TemplateBankBench — template bank construction
│   │   └── new_physics.py             # NewPhysicsBench — beyond-GR implementation
│   └── models/
│       ├── base.py                     # LLMModel — abstract LLM interface
│       ├── anthropic.py                # ClaudeModel — Anthropic API wrapper
│       ├── openai.py                   # OpenAIModel — OpenAI API wrapper
│       └── registry.py                # MODELS dict + get_model() factory
├── datasets/                            # benchmark datasets with curation scripts
│   ├── waveform/scripts/
│   ├── remnant/scripts/
│   ├── dynamics/scripts/
│   ├── ringdown/scripts/
│   ├── analytic/scripts/
│   └── validity/scripts/
├── llm_agents/                          # agent evaluation scripts and results
│   ├── generate_prompt.py
│   ├── evaluate_template_bank.py
│   └── results/                        # per-model results (opus, haiku, gpt, kimi)
├── llm_behaviours/                      # behavioral analysis
├── configs/                             # benchmark configuration files
└── docs/                                # documentation
```

## Module guide

### `benchmarks/` — 8 benchmark tasks
Each inherits from `BaseBenchmark` and implements `evaluate()`. Benchmarks cover: waveform generation, remnant kicks, orbital dynamics, ringdown QNMs, analytic waveforms, model validity, template banks, and new-physics implementations. All use fully numeric, physics-motivated metrics.

### `models/` — LLM interfaces
Abstract `LLMModel` base with concrete `ClaudeModel` and `OpenAIModel`. Registry pattern via `get_model(name)`.

### `runner.py` — orchestration
`BenchmarkRunner` runs selected benchmarks against selected models, collects results, and generates reports.

### `metrics.py` — evaluation metrics
Physics-specific metrics: waveform mismatch, relative error on remnant properties, frequency accuracy, etc.

## Dependencies

**Hard:** numpy, scipy, matplotlib, anthropic, openai

**Optional:** huggingface_hub (dataset download)

## Entry points

```python
from gwbenchmarks import BenchmarkRunner, WaveformBench, get_model

model = get_model("claude-opus")
runner = BenchmarkRunner(benchmarks=[WaveformBench()], models=[model])
results = runner.run()
```
