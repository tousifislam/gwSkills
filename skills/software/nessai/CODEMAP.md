# nessai: module guide

**Provenance.** Read at commit `fe11c84`, 2026-06-29, on 2026-09-02. PyTorch backend.
**If the code in front of you disagrees with this map, the code wins.**

## Layout

| Path | Role |
|---|---|
| `src/nessai/proposal/` | **The learned proposal**, the idea of the package |
| `src/nessai/flows/` | Normalizing flow architectures |
| `src/nessai/flowmodel/` | Training and management of the flow |
| `src/nessai/reparameterisations/` | **Parameter transformations the flow sees** |
| `src/nessai/samplers/` | The nested samplers |
| `src/nessai/flowsampler.py` | The user-facing driver |
| `src/nessai/model.py` | The user's likelihood and prior interface |
| `src/nessai/livepoint.py` | The live point structure |
| `src/nessai/evidence.py` | Evidence accumulation |
| `src/nessai/posterior.py` | Posterior extraction |
| `src/nessai/stopping_criteria.py` | When to stop |
| `src/nessai/experimental/` | **Not for published work without reading it** |
| `src/nessai/plot.py`, `config.py`, `utils/` | |
| `examples/`, `docs/`, `tests/` | |

## `proposal/`

| File | Role |
|---|---|
| `flowproposal/` | **The flow-guided proposal** |
| `importance.py` | Importance nested sampling variant |
| `rejection.py` | Plain rejection, the baseline |
| `analytic.py` | Analytic proposals, for testing |
| `augmented.py` | Augmented parameter space |
| `base.py`, `utils.py` | |

## `flows/`

| File | Architecture |
|---|---|
| `realnvp.py` | RealNVP |
| `maf.py` | Masked autoregressive flow |
| `nsf.py` | Neural spline flow |
| `base.py`, `nets.py`, `distributions.py`, `utils.py` | Shared |

## Reading order

1. `proposal/flowproposal/`
2. `reparameterisations/`
3. `flowmodel/`, for when and how the flow is retrained
4. `samplers/` and `flowsampler.py`
5. `model.py`, to see what a user must supply
