---
name: RIFT
description: >
  Rapid parameter estimation by iterative fitting: marginalize the extrinsic parameters
  exactly per intrinsic point, then fit and refine the marginal likelihood over the
  intrinsic space. Load this before running RIFT or reading a RIFT-based result. Covers
  the two-stage structure that is the method, the grid refinement that is the convergence
  question, and why its failure mode is coverage rather than mixing.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [parameter_estimation]
package: RIFT
mapped_against: "research-projects-RIT at commit d6711ae, 2026-08-11, read 2026-09-02"
repository: https://github.com/oshaughn/research-projects-RIT
repository_access: public
pypi: https://pypi.org/project/RIFT/
documentation: repository docs and https://github.com/oshaughn/research-projects-RIT
related: [bilby, bilby_pipe, cogwheel, dot-PE, lalsuite, pycbc]
knowledge:
  - knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md
  - knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md
  - knowledge/07_detection_and_inference/degeneracy_removing_coordinates_and_folding.md
  - knowledge/03_waveform_modelling/waveform_accuracy_requirements.md
---

# RIFT

**R**apid **I**terative **F**i**T**ting, O'Shaughnessy and collaborators, developed at RIT.
Parameter estimation with a structure unlike a stochastic sampler:

1. **ILE**, integrate likelihood extrinsic. For a **fixed** intrinsic point, masses and
   spins, marginalize over sky position, distance, inclination, polarization and time by
   direct Monte Carlo integration. This is exact up to Monte Carlo error and embarrassingly
   parallel.
2. **CIP**, construct intrinsic posterior. Fit the marginal likelihood as a function of the
   intrinsic parameters across the grid of evaluated points, then draw a new grid where the
   fit says the posterior is, and iterate.

**So the intrinsic posterior comes from a fitted surface, not from samples**, which makes
its failure mode coverage rather than mixing: the same structural point that
[`../dot-PE/SKILL.md`](../dot-PE/SKILL.md) makes about bank methods.

## Links

| | |
|---|---|
| Repository | https://github.com/oshaughn/research-projects-RIT |
| PyPI | https://pypi.org/project/RIFT/ |
| Documentation | repository `docs/`, and the `util_*` scripts' own help |

## Entry point

A pipeline of command-line executables rather than a library, driven by
`util_RIFT_pseudo_pipe.py` and its relatives. The core workers live in
`MonteCarloMarginalizeCode/Code/`. `integrate_likelihood_extrinsic` is the ILE stage; the
`util_ConstructIntrinsicPosterior_GenericCoordinates.py` family is CIP.

## Conventions and traps

**The intrinsic posterior is a fit, and a fit can be confidently wrong between grid
points.** Convergence here means the grid has refined until the fitted surface stops
moving, not that a chain has mixed. **Ask how many iterations were run and whether the
evidence stabilised**, since those are the diagnostics that exist.

**Coordinates are a first-class choice.** The CIP scripts are named
`GenericCoordinates` because fitting in the right coordinates is what makes the surface
smooth enough to fit. This is
`skills/knowledge/07_detection_and_inference/degeneracy_removing_coordinates_and_folding.md`
applied as a numerical necessity rather than a convenience.

**Extrinsic marginalization is Monte Carlo and carries an error per point.** ILE returns
the marginal likelihood **and** its uncertainty. A CIP fit that ignores the per-point error
weights noisy points equally with good ones.

**Distance marginalization has its own machinery and its own study.** There is a dedicated
`distance-marginalization-study.py` in the tree, which is the honest signal that the
distance integral is delicate rather than routine. Pair with
`skills/knowledge/11_multimessenger/the_distance_inclination_degeneracy_and_alert_vetting.md`.

**The repository is a research tree, not a curated library.** `MonteCarloMarginalizeCode/Code/`
holds 244 Python files including many `util_*` scripts, probes and one-off studies.
**Presence of a script is not endorsement of it**, and the pipeline drivers are the
supported surface.

**GPU paths exist and are separate implementations.** Files such as
`SphericalHarmonics_gpu_orig.py` indicate accelerated variants; confirm which was used
before comparing timings or, more importantly, numerics.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: everything is under
`MonteCarloMarginalizeCode/Code/`, with the ILE stage, the CIP stage, the pipeline drivers
and a large set of `util_*` helpers.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `d6711ae`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): find the
pseudo-pipeline driver and read the commands it emits, since in a script-driven pipeline
the emitted command lines are the analysis. Then read the ILE integrator.

A good probe: run one ILE evaluation at a known intrinsic point and check the reported
Monte Carlo error on the marginal likelihood. **That error is the resolution of everything
built on top of it.**
