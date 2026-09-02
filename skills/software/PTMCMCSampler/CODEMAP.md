# PTMCMCSampler: module guide

**Provenance.** Read at commit `dd837f9`, 2025-10-24, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.**

## Layout

| Path | Role |
|---|---|
| `PTMCMCSampler/PTMCMCSampler.py` | **The sampler**, one class |
| `PTMCMCSampler/nutsjump.py` | No-U-Turn-style gradient jump |
| `PTMCMCSampler/nompi4py.py` | Import shim when MPI is absent |
| `examples/` | Worked cases |
| `docs/`, `Dockerfile`, `Makefile` | |

## `PTSampler`

| Method | Role |
|---|---|
| `__init__` | Dimensions, likelihood, prior, covariance |
| `initialize` | Sets up the proposal cycle and output |
| `sample` | **The run loop** |
| `PTMCMCOneStep` | One step of one chain |
| `PTswap` | **Temperature exchange between chains** |
| `temperatureLadder(Tmin, Tmax, tstep)` | Builds the ladder |
| `updateChains` | Bookkeeping across the ladder |
| `writeOutput`, `_writeToFile` | Streams chains to disk |
| `_updateRecursive` | Running covariance estimate |
| `_updateDEbuffer(iter, burn)` | Differential-evolution history buffer |

### Jump proposals

| Method | Kind |
|---|---|
| `covarianceJumpProposalSCAM` | Single-component adaptive Metropolis |
| `covarianceJumpProposalAM` | Adaptive Metropolis, full covariance |
| `DEJump` | Differential evolution |

### Extending the cycle

| Method | Role |
|---|---|
| `addProposalToCycle(func, weight)` | **The extension point** |
| `addAuxilaryJump(func)` | A jump applied every iteration |
| `randomizeProposalCycle` | Shuffles the weighted cycle |

## Reading order

1. `PTSampler.sample`
2. `PTMCMCOneStep`, then `PTswap`
3. `covarianceJumpProposalSCAM` and `DEJump`
4. `addProposalToCycle`, then `enterprise_extensions/sampler.py` for how it is used
