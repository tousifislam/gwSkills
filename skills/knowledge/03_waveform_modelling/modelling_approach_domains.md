---
id: modelling-approach-domains
title: Which waveform formalism is valid where
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: lisa-wg-2311.01300
source_equations: []
requires: [waveform-accuracy-requirements]
used_by: []
checks: scripts/check_accuracy_requirements.py
---

## Purpose

Six waveform approaches are in use, and each is defined by what it expands in, which fixes
its domain. A phase-error contour converts to mismatch as `1 - M = (delta_phi)^2 / 24`, so
the `pi/4` and `pi/16` contours of `LWG` Fig. 2 are adequate only up to SNR ~6 and ~25.

## The four that solve the field equations

| Approach | Expands in | Valid where | Fails where |
|---|---|---|---|
| Numerical relativity (NR) | nothing; solves the field equations directly | any mass ratio, any field strength, exact up to numerical error | long inspirals, and small mass ratio, both on cost |
| Post-Newtonian (PN) | orbital velocity `v/c` | large separation, any mass ratio | strong field, late inspiral, merger |
| Post-Minkowskian (PM) | `G`, around flat space, with no restriction on velocity | weak field at arbitrary speed, so scattering and unbound orbits | strong field |
| Gravitational self-force (GSF) | the mass ratio | small mass ratio, any separation including strong field | comparable masses |

[`LWG` Sec. 4 introduction]

PN and PM are both weak-field expansions, but PN restricts the velocity and PM does not,
which makes PM the natural language for scattering and high-velocity encounters.

GSF and PN are complementary: GSF is unrestricted in separation and restricted in mass
ratio; PN is the reverse. Their overlap region allows cross-validation.

## The two effective frameworks

Neither is a solution of the field equations. Both aim to cover large portions of
parameter space by construction.

- **Effective-one-body (EOB).** Maps the two-body problem onto the motion of a
  test body in the spacetime of a deformed single black hole, taking its
  inspiration from the Newtonian reduction to a one-body problem. It absorbs PN
  and PM results analytically and is then calibrated against NR and GSF.
- **Phenomenological (Phenom).** Models the waveform directly without solving the
  relativistic two-body problem, building on fast PN models with further calibration
  from NR and GSF.

[`LWG` Sec. 4 introduction] Both are heavily used in current ground-based analysis.

EOB and Phenom inherit their strong-field accuracy from the NR and GSF data they were
calibrated against. Outside the calibration region they extrapolate, and their quoted
accuracy does not transfer. For LISA the parameter space is orders of magnitude larger
than the ground-based one; see [[lisa-analysis-regime]].

## Reading the applicability figure

`LWG` Fig. 2 maps these regions in the orbital separation versus mass ratio
plane, for non-spinning quasi-circular binaries, with contours where the
cumulative orbital phase error is less than `pi/4` and `pi/16` radians.

`LWG` attaches two caveats to its figure:

- The 1PA (first post-adiabatic) region shown is a prediction from fitting NR
  data, not a direct calculation. Recent direct 1PA calculations suggest the
  region is over-optimistic for `nu > 0.1`, while confirming it for
  `nu < 0.1`.
- The reference grey lines mark binaries with 10, 100 and 1000 orbits remaining
  before the innermost stable circular orbit.

### Converting a phase error into a mismatch

The figure is drawn in phase error; the requirements of
[[waveform-accuracy-requirements]] are stated in mismatch. For a dephasing that
accumulates linearly across a segment, with the match maximized over time and
constant phase,

```
1 - M  =  (delta_phi)^2 / 24
```

The `24` is `2 x 12`: `1 - M ~ Var(delta_phi)/2`, and a linear ramp of total range
`delta_phi` has variance `delta_phi^2/12`.

This is the leading small-angle relation, so its relative error grows as
`delta_phi^2`, empirically about `delta_phi^2/80`:

| `delta_phi` | mismatch | error in the formula |
|---|---|---|
| `0.01` | `4.17e-6` | `1.3e-6` |
| `pi/16` | `1.61e-3` | `4.8e-4` |
| `pi/4` | `2.55e-2` | `7.7e-3` |
| `1.0` | `4.11e-2` | `1.2e-2` |

It is accurate for small dephasings and good to under a percent even at `pi/4`.

Applying it to the figure's own contours, with the single-source criterion
`1 - M <~ 1/SNR^2`:

| Contour | Mismatch | Adequate for SNR up to |
|---|---|---|
| `pi/4` | `2.6e-2` | ~6 |
| `pi/16` | `1.6e-3` | ~25 |

The contours correspond to modest-SNR accuracy. They suit the EMRI-scale sources the
figure is drawn for, and are far from the `1e-7` an MBHB population analysis would
demand, so a validity region read off the figure does not meet that requirement.

Checked in `scripts/check_accuracy_requirements.py`:
`check_phase_error_to_mismatch_conversion`, `check_variance_argument_behind_the_24`,
`check_figure_two_contours_correspond_to_modest_snr`.

## Failure modes

1. **Treating PN and PM as the same expansion.** PM has no velocity restriction.
2. **Using GSF language for comparable masses**, or PN for the strong field.
3. **Quoting an EOB or Phenom accuracy outside its calibration region.** Both are
   calibrated models, not derivations.
4. **Reading Fig. 2's regions as accuracy-independent.** They are drawn at a stated
   phase-error contour, which converts to a specific mismatch and hence a specific
   SNR ceiling.
5. **Using the 1PA region for `nu > 0.1`.** `LWG` says it is over-optimistic there.
6. **Assuming NR is always the reference.** It is exact only up to numerical error,
   and `LWG` Sec. 3.2.3 notes that insufficiently resolved grids leave residuals
   large enough to contaminate analysis even at the right parameters.

## Boundary of this source

Covered: the taxonomy and the domains only. The state of each approach,
its open problems, and the development needed for LISA occupy `LWG` Secs. 4.1
through 4.6 and are not summarized here. Quasi-normal modes and the post-merger
regime are `LWG` Sec. 4.4 and belong to layer 04.

## Source

LISA Consortium Waveform Working Group, arXiv:2311.01300v3, Sec. 4
introduction and Fig. 2. Derived here, not in `LWG`: the phase-error to mismatch
conversion.
