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

Choose the right tool. Six approaches are in use, they are not interchangeable,
and each is defined by **what it expands in**, which is what fixes its domain.

## The four that solve the field equations

| Approach | Expands in | Valid where | Fails where |
|---|---|---|---|
| **Numerical relativity (NR)** | nothing; solves the field equations directly | any mass ratio, any field strength, exact up to numerical error | long inspirals, and small mass ratio, both on cost |
| **Post-Newtonian (PN)** | orbital velocity `v/c` | large separation, **any mass ratio** | strong field, late inspiral, merger |
| **Post-Minkowskian (PM)** | `G`, around flat space, **with no restriction on velocity** | weak field at arbitrary speed, so scattering and unbound orbits | strong field |
| **Gravitational self-force (GSF)** | the **mass ratio** | small mass ratio, **any separation including strong field** | comparable masses |

[`LWG` Sec. 4 introduction]

**The PN and PM distinction is the one that gets lost.** Both are weak-field
expansions, but PN restricts the velocity and PM does not. That is why PM is the
natural language for scattering and high-velocity encounters, and PN is not.

**GSF and PN are complementary, not competing.** GSF is unrestricted in separation
and restricted in mass ratio; PN is the reverse. Their overlap region is what
allows cross-validation.

## The two effective frameworks

Neither is a solution of the field equations. Both aim to cover large portions of
parameter space by construction.

- **Effective-one-body (EOB).** Maps the two-body problem onto the motion of a
  test body in the spacetime of a **deformed** single black hole, taking its
  inspiration from the Newtonian reduction to a one-body problem. It absorbs PN
  and PM results analytically and is then **calibrated** against NR and GSF.
- **Phenomenological (Phenom).** Does **not attempt to solve the relativistic
  two-body problem at all.** It models the waveform directly, building on fast PN
  models with further calibration from NR and GSF.

[`LWG` Sec. 4 introduction] Both are heavily used in current ground-based analysis.

**Calibration is the load-bearing word.** EOB and Phenom inherit their accuracy in
the strong field from the NR and GSF data they were calibrated against. **Outside
the calibration region they are extrapolating**, and their quoted accuracy does not
transfer. For LISA this matters because the parameter space is orders of magnitude
larger than the ground-based one; see [[lisa-analysis-regime]].

## Reading the applicability figure

`LWG` Fig. 2 maps these regions in the **orbital separation versus mass ratio**
plane, for non-spinning quasi-circular binaries, with contours where the
**cumulative orbital phase error** is less than `pi/4` and `pi/16` radians.

Two caveats `LWG` attaches to its own figure, both worth carrying:

- The 1PA (first post-adiabatic) region shown is a **prediction from fitting NR
  data**, not a direct calculation. Recent direct 1PA calculations suggest the
  region is **over-optimistic for `nu > 0.1`**, while confirming it for
  `nu < 0.1`.
- The reference grey lines mark binaries with 10, 100 and 1000 orbits remaining
  before the innermost stable circular orbit.

### Converting a phase error into a mismatch

The figure is drawn in phase error; the requirements of
[[waveform-accuracy-requirements]] are stated in mismatch. For a dephasing that
accumulates **linearly** across a segment, with the match maximized over time and
constant phase,

```
1 - M  =  (delta_phi)^2 / 24
```

The `24` is `2 x 12`: `1 - M ~ Var(delta_phi)/2`, and a linear ramp of total range
`delta_phi` has variance `delta_phi^2/12`. **[verified]**

This is the **leading small-angle** relation, so its own relative error grows as
`delta_phi^2`, empirically about `delta_phi^2/80`:

| `delta_phi` | mismatch | error in the formula |
|---|---|---|
| `0.01` | `4.17e-6` | `1.3e-6` |
| `pi/16` | `1.61e-3` | `4.8e-4` |
| `pi/4` | `2.55e-2` | `7.7e-3` |
| `1.0` | `4.11e-2` | `1.2e-2` |

So it is excellent for the small dephasings that accuracy requirements care about,
and good to under a percent even at `pi/4`.

Applying it to the figure's own contours:

| Contour | Mismatch | Adequate for SNR up to |
|---|---|---|
| `pi/4` | `2.6e-2` | ~6 |
| `pi/16` | `1.6e-3` | ~25 |

using the single-source criterion `1 - M <~ 1/SNR^2`. **[verified]**

**So the contours in this figure correspond to modest-SNR accuracy.** They are
appropriate for the EMRI-scale sources the figure is drawn for, and are nowhere
near the `1e-7` an MBHB population analysis would demand. The figure and the
requirement are answering different questions, and reading a validity region off
one while quoting the other is the error this section exists to prevent.

## Failure modes

1. **Treating PN and PM as the same expansion.** PM has no velocity restriction,
   which is the whole point of it.
2. **Using GSF language for comparable masses**, or PN for the strong field.
3. **Quoting an EOB or Phenom accuracy outside its calibration region.** Both are
   calibrated models, not derivations.
4. **Reading Fig. 2's regions as accuracy-independent.** They are drawn at a stated
   phase-error contour, which converts to a specific mismatch and hence a specific
   SNR ceiling.
5. **Using the 1PA region for `nu > 0.1`.** `LWG` says it is over-optimistic there.
6. **Assuming NR is always the reference.** It is exact only up to numerical error,
   and `LWG` Sec. 3.2.3 notes that insufficiently resolved grids leave residuals
   large enough to contaminate analysis even at exactly the right parameters.

## Boundary of this source

This file covers the taxonomy and the domains only. The state of each approach,
its open problems, and the development needed for LISA occupy `LWG` Secs. 4.1
through 4.6 and are not summarized here. Quasi-normal modes and the post-merger
regime are `LWG` Sec. 4.4 and belong to layer 04.

## Source

LISA Consortium Waveform Working Group, arXiv:2311.01300**v3**, Sec. 4
introduction and Fig. 2. The phase-error to mismatch conversion is derived and
verified here, not taken from the paper.
