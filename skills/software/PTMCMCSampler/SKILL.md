---
name: PTMCMCSampler
description: >
  The parallel-tempered MCMC sampler the pulsar-timing community runs enterprise likelihoods
  through, with adaptive, single-component-adaptive and differential-evolution jump proposals
  and a user-extensible proposal cycle. Load this when a PTA chain will not mix, because the
  proposal cycle rather than the likelihood is usually the reason.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [pulsar_timing, parameter_estimation]
package: PTMCMCSampler
mapped_against: "PTMCMCSampler at commit dd837f9, 2025-10-24, read 2026-09-02"
repository: https://github.com/jellis18/PTMCMCSampler
repository_access: public
pypi: https://pypi.org/project/ptmcmcsampler/
documentation: none
related: [enterprise, enterprise_extensions, bilby, hasasia]
knowledge:
  - knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md
  - knowledge/07_detection_and_inference/pulsar_timing_residuals_and_noise.md
  - knowledge/07_detection_and_inference/hellings_downs_correlation.md
---

# PTMCMCSampler

A **parallel-tempered MCMC sampler**, and the one
[`../enterprise/SKILL.md`](../enterprise/SKILL.md) likelihoods are conventionally run
through. `enterprise` builds a likelihood and does not sample; this is what samples it.

## Links

| | |
|---|---|
| Repository | https://github.com/jellis18/PTMCMCSampler |
| PyPI | https://pypi.org/project/ptmcmcsampler/ |
| Documentation | none; `examples/` and the docstrings |

The releases badge points at `nanograv/PTMCMCSampler`, so the project is maintained under
the NANOGrav umbrella while the canonical remote remains `jellis18`.

## Why parallel tempering, here

`skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md` covers
what a sampler must achieve. **PTA posteriors are the hard case**: tens to hundreds of
parameters, strong degeneracies between per-pulsar red noise and the common signal, and
multimodality between "the excess is per-pulsar noise" and "the excess is common". A single
chain gets stuck in one of those explanations.

**Tempering runs chains at a ladder of temperatures**, flattening the posterior so hot
chains cross between modes, and swapping states down the ladder. `temperatureLadder` builds
it, `PTswap` does the exchange.

## The proposal cycle is the part you tune

| Proposal | Method | What it does |
|---|---|---|
| Adaptive Metropolis | `covarianceJumpProposalAM` | Full covariance, learned from the chain |
| Single-component AM | `covarianceJumpProposalSCAM` | One eigen-direction at a time |
| Differential evolution | `DEJump` | Jumps along differences of past samples |

**`addProposalToCycle(func, weight)` is the extension point**, and it is how PTA analyses
actually work: `enterprise_extensions`' `empirical_distr.py` supplies problem-specific
proposals, and `sampler.py` there wires them in. **A default cycle on a PTA likelihood mixes
badly**, and the fix is proposals that know the parameter structure, not more samples.

**`addAuxilaryJump` adds a jump run every iteration** regardless of the cycle, which is how
deterministic re-parameterisations get applied.

**`_updateDEbuffer` maintains the differential-evolution buffer.** Differential evolution
draws its scale from the chain's own history, so **it is useless before burn-in and
excellent after**, which is why the buffer has a burn argument.

## Conventions and traps

**Output is files, not a return value.** `writeOutput` and `_writeToFile` stream chains to
disk as they run. **You resume and analyse from those files**, and a run that dies mid-way
is not lost.

**`nutsjump.py` provides a No-U-Turn-style jump**, an optional gradient-based proposal.
**Gradients of an `enterprise` likelihood are not free**, so this is not the default.

**`nompi4py.py` is a shim** so the package imports without MPI. **Parallel tempering across
processes needs real MPI**; without it the ladder runs in one process and the advertised
parallelism is not there.

**The chain is not the posterior until the temperature is one.** Only the cold chain samples
the target distribution. **Analysing a hot chain by mistake gives a broadened posterior that
looks like conservative error bars**, which is the failure mode to watch for.

**Convergence is yours to check.** The sampler writes chains; it does not judge them.
`skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md` is the
standard, and for the PTA case the calibrated null is
[`../enterprise_extensions/SKILL.md`](../enterprise_extensions/SKILL.md)'s sky scrambles.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `PTMCMCSampler/PTMCMCSampler.py` is the
whole sampler in one class.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `dd837f9`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`PTSampler.sample` for the loop, then `PTMCMCOneStep` and the three jump proposals.

A good probe: run the same likelihood with and without an empirical proposal distribution
and compare the autocorrelation length of the cold chain. **That ratio is what the proposal
cycle is worth**, and on a PTA problem it is usually an order of magnitude rather than a few
percent.
