---
name: dynesty
description: >
  Speagle's dynamic nested sampling: the sampler under most bilby gravitational-wave runs,
  returning the evidence and the posterior together and letting you spend samples on
  whichever you care about. Load this when a bilby run will not converge or its evidence is
  suspect, because the bounding and internal-sampling choices, not bilby, are what decide
  both.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [parameter_estimation]
package: dynesty
mapped_against: "dynesty at commit d8affbc, 2026-08-08, read 2026-09-02"
repository: https://github.com/joshspeagle/dynesty
repository_access: public
pypi: https://pypi.org/project/dynesty/
documentation: none
related: [bilby, bilby_pipe, nessai, pesummary, cwinpy, pygwb, gwpopulation]
knowledge:
  - knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md
  - knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md
  - knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md
---

# dynesty

A dynamic nested sampling package for computing Bayesian posteriors and evidences. It is
the default sampler for [`../bilby/SKILL.md`](../bilby/SKILL.md), and so the sampler
underneath a large fraction of published gravitational-wave parameter estimation.

Most users reach it through bilby.
`skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md` sets the
standard a posterior must meet, and the settings that decide whether a run meets it live
here, not in bilby.

## Links

| | |
|---|---|
| Repository | https://github.com/joshspeagle/dynesty |
| PyPI | https://pypi.org/project/dynesty/ |
| Documentation | none in-repo; `docs/` and `demos/` are the reference |

## Static and dynamic nested sampling

Nested sampling computes the evidence by construction and produces posterior samples as a
by-product, with importance weights. MCMC gives samples and no evidence.

Static nested sampling spends live points uniformly across the prior volume, which the
evidence needs; the posterior needs them concentrated where the likelihood is high.
`dynamicsampler.py` adds batches adaptively, and `weight_function` selects which of the two
the run targets. A run tuned for the evidence and a run tuned for the posterior are
different runs, and a Bayes factor from a posterior-tuned run is suspect.

## Conventions and traps

**`bound` and `sample`.** The two settings that matter. `bounding.py` supplies the methods
that approximate the iso-likelihood contour: single ellipsoid, multiple ellipsoids, balls,
cubes. `internal_samplers.py` supplies the method for drawing a new point inside it:
uniform, random walk, slice, and their variants. In high dimension, uniform bounding fails
and the run stalls or misses a mode and finishes cleanly.

**Gravitational-wave posteriors.** The hard case for the bound. Fifteen dimensions with
strong degeneracies make the iso-likelihood surface non-ellipsoidal, and
`skills/knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md`
records why the local curvature picture that motivates ellipsoids stops applying.

**`nlive`.** It sets the resolution in log-evidence and the number of independent
posterior samples together. Raising it improves both and diagnoses neither.

**Stopping criterion.** Explicit and adjustable: `stopping_function` in
`dynamicsampler.py`. A run that stopped has not necessarily converged; the criterion
concerns the remaining evidence, not the posterior's shape.

**Importance weights.** `results.py` and `compute_weights`. Nested sampling output is
weighted, and treating the raw samples as posterior samples without resampling is a common
error that raises no warning. `dynesty.utils.resample_equal` is the fix.

**`pool.py`.** Parallelises, with real pickling constraints. A likelihood that cannot be
pickled cannot be parallelised, the usual reason a gravitational-wave run is serial by
accident.

**`priors.py`.** Sits at the top level, outside the package. Check it before importing.

**`AGENTS.md`.** At the top level, the repository's guidance for automated contributors.
Read it before proposing changes.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

This map describes commit `d8affbc`; where the code disagrees, the code wins. Follow the
protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read `dynamicsampler.py`,
specifically `weight_function` and `stopping_function`, then `bounding.py`.

Probe: run the same likelihood twice with `bound='single'` and `bound='multi'` and compare
both the evidence and the posterior. If the evidences disagree beyond their quoted
uncertainties, the bound is the reason, and extra live points will not fix it.
