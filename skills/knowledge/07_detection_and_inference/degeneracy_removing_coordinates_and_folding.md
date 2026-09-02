---
id: degeneracy-removing-coordinates-and-folding
title: Multimodality is a symmetry, and folding removes it exactly
layer: 07_detection_and_inference
version: 0.1.0
maturity: provisional
primary_source: arXiv:2207.03508
source_equations: ["4", "5", "27b", "30", "31", "32", "33"]
requires:
  - posterior-sampling-and-calibration
  - bayesian-parameter-estimation-and-the-fisher-matrix
used_by: []
checks:
  - scripts/check_sampling.py
---

## Purpose

`bayesian_parameter_estimation_and_the_fisher_matrix.md` establishes that
correlations inflate errors and that a degenerate direction stays unmeasured at any
signal-to-noise. That is a diagnosis. **This file is the constructive reply:
correlations and multimodality are properties of the chosen coordinates, and both can
be removed.**

## Two separate problems, two separate fixes

Of 15 parameters, gravitational-wave observations typically constrain only about
**10 independent combinations**. `Roulet` separates the resulting difficulty into two
things that are usually conflated:

| problem | cause | fix |
|---|---|---|
| **correlation** | continuous degeneracy, a ridge in the posterior | change to coordinates that align with the ridge |
| **multimodality** | **approximate discrete symmetries** | fold the distribution |

**Naming the second cause is the paper's central observation.** Multimodality is not
generic roughness; it is the posterior being nearly invariant under a known finite
group of parameter reflections. And a *known* symmetry can be handled exactly rather
than sampled through.

## Coordinates: the connection to the Fisher matrix

A coordinate change with **unit Jacobian** leaves the prior unchanged, `Roulet`
Eqs. (4), (5), which is why the transformations are built as a chain of simple maps.

The payoff is exactly the inequality from
`bayesian_parameter_estimation_and_the_fisher_matrix.md`. In a basis where the Fisher
matrix is diagonal, the off-diagonal terms vanish and

```
( Gamma^-1 )_ii  =  1 / Gamma_ii
```

**[verified]**: rotating to the eigenbasis makes the marginalized error equal the
conditional one, and the inflation factor drops to exactly 1. **The correlation
penalty is a coordinate artefact, not information loss** - the volume of the
posterior is invariant, but the sampler's difficulty is not.

**And that is why this matters computationally rather than statistically.** The
information content is unchanged; what changes is whether a sampler can move through
the space.

## The symmetries

`Roulet` identifies the physical origin. The map
`(cos theta_JN, phi_JL) -> (-cos theta_JN, phi_JL + pi)` inverts the propagation
direction in the binary's frame: **observing the system from the antipodal
direction.** For a precessing quadrupole this reverses the handedness of the wave,
which **coaligned detectors cannot distinguish.**

The symmetry is *approximate* because the Earth's curvature means the detectors are
not perfectly coaligned, so the arrival phase at a second detector carries some
information. **Virgo breaks it**: a signal loud in Virgo and one LIGO detector
typically has a unimodal posterior in these variables.

**So multimodality here is a statement about detector geometry, not about the
source.** The same event in a different network is not multimodal.

## The folding algorithm

With `N = 4` folded parameters there are `2^N = 16` discrete maps `sigma_i`. Define
the **folded** distribution, `Roulet` Eq. (32),

```
Ptilde(thetatilde)  =  sum_(i=1)^(2^N)  P( sigma_i(thetatilde) )
```

sample that, then **unfold**: assign each folded sample `thetatilde_j` to one branch
`sigma_i(thetatilde_j)` with probability proportional to `P(sigma_i(thetatilde_j))`.

**The reconstruction is exact.** **[verified]** by simulation: folding a deliberately
multimodal distribution, sampling the unimodal fold, and unfolding reproduces the
original distribution to within Monte Carlo error, and the recovered mode weights
match the true ones. **This is not an approximation that trades accuracy for speed.**

Two consequences:

- **The mode count falls by up to `2^N = 16`**, **[verified]** as an exact factor when
  the symmetry is exact and a reduction when it is approximate.
- **The cost does not rise by `2^N`.** The folded parameters are extrinsic, so the
  expensive waveform is computed once and reused; only the antenna factors are
  recomputed per branch.

**Crucially the folding does not require the symmetry to be exact.** It sums the
actual posterior over the branches, so an approximate symmetry folds to a nearly
unimodal distribution and the unfolding still reconstructs `P` exactly.

## Why this changes results, not just runtime

`Roulet` benchmarks against nested sampling in the standard coordinates: **only the
run with 16384 live points found all the modes, and even it undersampled one.**
Every run using the new coordinates and folding found all modes, at every live-point
count.

**A missing mode is not a slow answer, it is a wrong one**, and it is invisible from
inside a single run. This is the concrete failure that
`posterior_sampling_and_calibration.md`'s "compare independent samplers" advice is
meant to catch, and it shows the advice is not sufficient: two samplers in the same
bad coordinates can miss the same mode.

## A new observable

One coordinate introduced, the modified spin azimuth `phihat_JL`, describes the
azimuth of the orbital angular momentum about the total angular momentum, and is
**measured remarkably well in several GWTC-3 events.** `Roulet` suggests it is a
sensitive indicator of orbital precession, hence of spin-orbit misalignment, which
bears on the formation-channel question in
`skills/knowledge/08_black_hole_astrophysics/formation_channels.md`.

**Choosing better coordinates surfaced a measurable quantity that was previously
spread across correlated ones.** That is the strongest argument in the paper for
taking parametrization seriously.

## Assumptions and domain of validity

1. **Quasi-circular binary black holes**, 15 parameters. Eccentricity and matter
   effects add more.
2. **The symmetries are approximate**, and their quality depends on the detector
   network. In a well-aligned network they are near-exact; Virgo breaks them.
3. **Unit-Jacobian transformations**, so priors carry over unchanged. A general
   coordinate change does not have this property and requires care.
4. **The folding assumes the symmetry group is known in advance.** It cannot discover
   unexpected modes.
5. **`N = 4` and `2^N = 16` are specific to the parametrization used.**
6. **The cost saving relies on the folded parameters being extrinsic.** Folding an
   intrinsic parameter would require recomputing waveforms.

## Failure modes

1. **Treating multimodality as sampler noise.** It has a known cause and an exact
   remedy.
2. **Concluding a degeneracy means lost information.** The Fisher volume is
   coordinate independent; only the sampler's difficulty is not.
3. **Assuming agreement between two samplers proves convergence.** In the same poor
   coordinates both can miss the same mode.
4. **Changing coordinates without a unit Jacobian and reusing the prior.**
5. **Expecting folding to find modes outside the assumed symmetry group.**
6. **Carrying these symmetries to a different detector network** without rechecking;
   they are geometry dependent.
7. **Reporting a spin azimuth without stating the convention.** It is a new
   coordinate, and conventions are not yet standard.

## Boundary of this source

`Roulet` develops the coordinates and the folding algorithm and demonstrates them on
GWTC-3 events. It does not treat eccentric or matter-containing systems, does not
prove the symmetry group is complete, and does not address waveform systematics. The
astrophysical interpretation of the spin azimuth is raised as a suggestion, not
established.

## Source

Roulet, J., Olsen, S., Mushkin, J., Islam, T., Venumadhav, T., Zackay, B. and
Zaldarriaga, M. (2022). "Removing degeneracy and multimodality in gravitational wave
source parameters." *Phys. Rev. D* **106**, 123015. arXiv:2207.03508.
**Open access.** The `cogwheel` package implements the methods.
