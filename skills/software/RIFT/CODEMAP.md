# RIFT — Code Map

> **Provenance.** Mapped against research-projects-RIT at commit `d6711ae`, dated
> 2026-08-11, read 2026-09-02. Every path below is relative to the repository root. No path
> here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
MonteCarloMarginalizeCode/
└── Code/                     # ~244 Python files: the whole codebase
    ├── RIFT/                 # the installable package
    ├── integrate_likelihood_extrinsic*        # ILE: the extrinsic integral
    ├── util_ConstructIntrinsicPosterior_*     # CIP: the intrinsic fit
    ├── util_RIFT_pseudo_pipe*                 # the pipeline drivers
    ├── util_*                                 # a large set of helpers and probes
    ├── SphericalHarmonics_gpu_orig.py         # GPU variants
    ├── ourio.py                               # I/O
    └── distance-marginalization-study.py      # a study, not a component
setup.py
.travis/
```

## The two stages

### ILE, integrate likelihood extrinsic
For a fixed intrinsic parameter point, marginalize the likelihood over the extrinsic
parameters by Monte Carlo. **Exact up to Monte Carlo error, and trivially parallel across
intrinsic points**, which is the source of the method's speed on a cluster.

Returns the marginal likelihood and its uncertainty. **The uncertainty is part of the
output** and downstream fitting should weight by it.

### CIP, construct intrinsic posterior
Fits the marginal likelihood as a function of the intrinsic parameters over the evaluated
grid, then proposes a refined grid. The `GenericCoordinates` naming reflects that the
coordinate system used for the fit is a deliberate choice; a badly chosen one makes the
surface hard to fit and the posterior wrong between points.

Iterating ILE and CIP is the algorithm.

## Module guide

### `RIFT/` — the installable package
The importable library beneath the scripts. When something needs to be reused rather than
run, it is here.

### The `util_*` scripts
The operational surface. They include the pipeline drivers, grid manipulation, frame
handling (`util_TruncateMergeFrames.py`), plotting (`plot_BasicIteration.py`), and
equation-of-state annotation (`annotate_ViaEOS.py`).

**This is a research repository.** Many of these are studies or one-offs;
`distance-marginalization-study.py` and `ILE_data_handling_probe.py` name themselves as
such. The supported path is the pseudo-pipeline.

### GPU variants
`SphericalHarmonics_gpu_orig.py` and similar. Accelerated implementations that exist
alongside the CPU ones. **Confirm which path a result used** before comparing numbers, not
only timings.

## Dependencies

`numpy`, `scipy`, `lalsuite`, `h5py`, `matplotlib`, `astropy`, and for the accelerated
paths `cupy` or equivalent. HTCondor for the pipeline.

## Relationship to the other PE codes in this tree

| | how the posterior is obtained |
|---|---|
| [`bilby`](../bilby/SKILL.md) | stochastic sampling |
| [`jim`](../jim/SKILL.md) | flow-enhanced MCMC, gradients |
| [`cogwheel`](../cogwheel/SKILL.md) | relative binning plus sampling |
| [`dot-PE`](../dot-PE/SKILL.md) | matrix multiplication over a bank |
| **`RIFT`** | **exact extrinsic marginalization, fitted intrinsic surface** |

**RIFT and dot-PE share a failure mode that the samplers do not**: both can be confidently
wrong where they did not evaluate, rather than failing to converge.
