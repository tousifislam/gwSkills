---
id: waveform-extraction-and-the-error-budget
title: The waveform is defined at infinity and computed on a finite grid
layer: 10_numerical_relativity
version: 0.1.0
maturity: provisional
primary_source: arXiv:0810.1903
source_equations: []
requires:
  - the-3plus1-decomposition-and-hyperbolicity
  - the-2005-breakthrough
used_by: []
checks:
  - scripts/check_numerical_relativity.py
---

## Purpose

A gravitational waveform is defined at future null infinity, and a Cauchy simulation
has a finite grid with an artificial outer boundary. The resulting numerical-relativity
error has four sources, only one of which is a convergence error. The accuracy targets of
`skills/knowledge/03_waveform_modelling/waveform_accuracy_requirements.md` are set against
numerical relativity without accounting for this error.

## What is extracted

The waveform is read from the Weyl scalar `Psi_4`, one of the five Newman-Penrose
scalars. `Centrella` notes it is built from components of the Weyl tensor, which
carries the curvature that survives in vacuum where the Ricci tensor vanishes.

`Psi_4` is the second time derivative of the strain, so recovering `h` requires
integrating twice, and double integration of a signal with any constant offset
produces a term growing as `t^2`, the origin of the well-known drift that must be
fixed by careful integration constants.

`skills/knowledge/04_black_holes/teukolsky_asymptotics_and_boundary_conditions.md`
establishes why `psi_4` and not `psi_0`: it is the variable falling as `1/r` for
outgoing radiation. The same peeling argument governs numerical extraction.

Checked in `scripts/check_numerical_relativity.py`: `check_psi4_double_integration_creates_quadratic_drift`.

## The squeeze

`Winicour` states the tension. Extraction happens on a finite worldtube inside the
outer boundary, and that radius must satisfy two competing demands:

| Requirement | Pushes the radius |
|---|---|
| approximate null infinity well | outward |
| stay causally and numerically isolated from outer-boundary error | inward |

No radius satisfies both, and the residual is a systematic rather than a convergence
error: the worldtube must sit inside the boundary's past-directed causal influence
region while being far enough that the `1/r` expansion is accurate.

`Winicour` adds that the finite worldtube introduces gauge effects as well as
asymptotic-approximation error, two distinct contributions, neither of which shrinks
with grid resolution.

Checked in `scripts/check_numerical_relativity.py`: `check_extraction_radius_is_squeezed_from_both_sides`.

## Two ways out, and what each costs

**Extrapolation.** Extract at several radii and extrapolate to infinite radius.
`Centrella` notes that when multiple radii are used this is standard practice. It
removes the leading `1/r` error at the cost of a fit, and the extrapolation order is
a choice whose spread is part of the error budget.

**Cauchy-characteristic extraction.** Evolve the exterior on null hypersurfaces
using the characteristic initial value problem, matched to the Cauchy solution on a
worldtube. `Winicour`: this "eliminates error due to asymptotic approximations and
the gauge effects introduced by the choice of a finite extraction worldtube."

CCE gives the waveform at null infinity rather than an approximation to it, which is
why it is the reference method where available, and why `skills/software/scri/`
exists in the software tree.

`Winicour` notes that the finite-radius approach "is not an ideally efficient
approach and is especially impractical to apply to simulations of stellar collapse."

## The error budget

Four contributions, with different scaling:

| Source | Shrinks with resolution? | Shrinks with extraction radius? |
|---|---|---|
| finite differencing / truncation | yes, at the convergence order | no |
| finite extraction radius | no | yes |
| outer boundary contamination | no | no (worse) |
| junk radiation from initial data | no | no |

Only one of the four is a convergence error. A resolution study that shows clean
convergence says nothing about the other three, and a stated "numerical error" that is
only a truncation estimate is understated.

Refinement reaches a floor. With a fourth-order scheme and any resolution-independent
systematic, the coarse regime returns a clean order of `4` while the fine regime
returns under `2`, and the total error never falls below the systematic however fine
the grid. A convergence study run only in the coarse regime measures the differencing
order accurately and misses the floor.

Checked in `scripts/check_numerical_relativity.py`: `check_only_one_error_source_is_a_convergence_error`, `check_refinement_eventually_exposes_the_systematic`.

## Junk radiation

Binary initial data are not the data of a true inspiral: they are constructed by
solving the constraints under simplifying assumptions, commonly conformal flatness,
which a real binary does not satisfy. The difference radiates away as an initial
burst, junk radiation, before the simulation settles.

Consequences: the first part of every waveform is discarded, the discarded length is
a judgement call, and the binary's parameters after the junk has left differ slightly
from the ones the initial data were built for.

For a spinning hole the junk is unavoidable. `initial_data_and_junk_radiation.md`
records the theorem: no conformally flat slicing of Kerr exists, so conformally flat
data for a spinning black hole cannot be the stationary spacetime it is meant to
represent. The junk vanishes at zero spin and grows with it.

## Assumptions and domain of validity

1. **Vacuum, asymptotically flat.** Extraction assumes a well-defined null infinity.
2. **`Psi_4` extraction assumes a suitable tetrad**, and tetrad choice is a further
   gauge ambiguity at finite radius.
3. **Extrapolation assumes a `1/r` series** whose leading behaviour is resolved by the
   available radii.
4. **CCE assumes a valid matching worldtube** and its own characteristic evolution,
   with its own errors.
5. **The four error sources are not independent** in practice; boundary error can
   contaminate a convergence study.
6. **Structure, not numbers.** Actual magnitudes are code-,
   resolution- and configuration-dependent; `catalogue_error_budgets.md` quotes what
   the SXS, RIT and MAYA collaborations report, and the catalogue papers remain the
   authority.

## Failure modes

1. **Quoting a convergence study as the error budget.** It bounds one of four terms.
2. **Reading `Psi_4` as the strain.** It is the second time derivative, and integrating it is its own problem.
3. **Extracting at one radius and not extrapolating.** The finite-radius error does not shrink with resolution.
4. **Pushing the extraction radius outward without regard to the boundary.** The two requirements conflict.
5. **Using the start of a numerical waveform.** Junk radiation contaminates it.
6. **Assuming the quoted binary parameters describe the post-junk system.** They describe the initial data.
7. **Treating extrapolation and CCE as equivalent.** One approximates null infinity; the other reaches it.
8. **Comparing waveforms from different catalogues without checking extraction method.** Extrapolation order and CCE differ systematically.

## Boundary of this source

`Winicour` is a Living Review on characteristic evolution; this file takes its framing
of the extraction problem and the case for CCE, not the characteristic formalism, the
Bondi-Sachs metric, matching algorithms, or any numerical implementation. `Centrella`
supplies `Psi_4` and the practice of multiple-radius extraction; its survey of merger
simulations, recoil and spin results is not used. Quantitative error budgets for
specific catalogues are outside both.

## Source

Winicour, J. (2012). "Characteristic Evolution and Matching." *Living Rev. Rel.* **15**,
2. arXiv:0810.1903. Open access.

Centrella, J., Baker, J. G., Kelly, B. J. and van Meter, J. R. (2010). "Black-hole
binaries, gravitational waves, and numerical relativity." *Rev. Mod. Phys.* **82**,
3069. arXiv:1010.5260v2. Open access.

Cook, G. B. (2000). "Initial Data for Numerical Relativity." *Living Rev. Rel.* **3**,
5. arXiv:gr-qc/0007085. Open access. For the constraint-solving origin of junk
radiation.
