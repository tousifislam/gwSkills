---
id: the-distance-inclination-degeneracy-and-alert-vetting
title: The fractional distance error does not fall with signal-to-noise, which is what makes it a false-alert filter
layer: 11_multimessenger
version: 0.1.0
maturity: provisional
primary_source: Nicholl & Andreoni (2024), arXiv:2410.18274
source_equations: []
requires:
  - inclination-and-polarization-amplitudes
  - bayesian-parameter-estimation-and-the-fisher-matrix
used_by:
  - counterpart-searches-and-the-galaxy-count
checks:
  - scripts/check_localization.py
---

## Purpose

Two thirds of the observing-run alerts that trigger telescope time are not real. `NA`
surveyed the O3 alerts and found that **the single most discriminating quantity is the
fractional uncertainty on luminosity distance**, with real events falling below
`sigma_D / D ~ 0.33` and spurious ones above it. This file derives where that number
comes from, and in doing so corrects the explanation the review offers for it.

## The empirical result

From `GraceDB`, `NA` find `77` O3 alerts, of which `45` appear in GWTC-3 and `24` were
retracted. **`42 %` of what was sent to observers was spurious** **[verified]**
arithmetic. Applying cuts:

| Cut | Completeness | Purity |
|---|---|---|
| inverse false alarm rate `> 10 yr` | `0.73` | `0.80` |
| `p(terrestrial) < 0.15` | `0.98` | lower |
| **`sigma_D < 0.33 D`** | **`0.98`** | **`0.75`** |

## Why the review's explanation is not the right one

`NA` reason as follows: the amplitude `A` scales as `1/D`, its uncertainty as `1/A`, so
`sigma_D / D` should be roughly constant; they take `sigma_A / A ~ 1/8` and note that
the distance uncertainty must be larger because distance is degenerate with inclination.

**The amplitude term is not the base with the inclination as a correction. It is
negligible.** Marginalizing the distance over an isotropic inclination prior at fixed
measured amplitude:

| `rho` | `sigma_D / D` | `1/rho` | ratio |
|---|---|---|---|
| `8` | `0.411` | `0.125` | `3.3` |
| `20` | `0.409` | `0.050` | `8.2` |
| `100` | `0.412` | `0.010` | `41.2` |

**[verified]** over `4e6` samples per row. **The fractional distance uncertainty does
not fall with signal-to-noise at all.** It saturates at `0.412`, which is exactly the
`16` to `84` percentile half-width of the inclination factor

```
Theta(iota)  =  sqrt( ((1 + cos^2 iota)/2)^2  +  cos^2 iota )
```

under an isotropic prior **[verified]**, ranging from `Theta = 1.414` face-on to
`Theta = 0.500` edge-on, a factor of `2.83`.

**So the width is set by the prior, not by the data**, and that is precisely why a
*fixed* fractional cut works as a filter across events spanning a wide range of
loudness. Had the review's reasoning been right, the threshold would have to be scaled
by `1/rho` event by event, and it does not.

## Where `0.33` sits

Two geometric limits bracket it, and both are signal-to-noise independent
**[verified]**:

```
isotropic inclination prior                sigma_D / D  =  0.412
detection-weighted prior, p ~ Theta^3      sigma_D / D  =  0.226
empirical cut separating real from spurious                0.33
amplitude-only estimate, 1/rho at rho = 8                  0.125
```

The detected population is biased towards face-on, `<cos iota> = 0.74` against `0.50`
for the underlying population **[verified]**, because face-on sources are louder and
therefore reach further. That bias narrows the accessible range of `Theta` and pulls
the expected width down from `0.412` towards `0.226`. **The observed `0.33` lies between
the two, and the amplitude-only estimate lies below both by a factor of about three.**

## What a fixed cut buys and what it costs

The cut is a geometric ceiling that a real signal cannot exceed and a noise trigger has
no reason to respect. It is `98 %` complete and `75 %` pure over all O3 alerts, and
`100 %` complete but only `44 %` pure on the neutron-star-bearing subset, which is
the subset that matters for follow-up. **Purity is worse exactly where it is needed**,
because marginal neutron-star candidates are released early on purpose.

## Inputs and output

Input: the median and standard deviation of the low-latency luminosity-distance
posterior, available in the first `GCN` circular from `BAYESTAR`. Output: a
keep-or-drop decision. **The quantity is a ratio, so it needs no calibration and no
distance scale**, which is why it survives across events.

## Assumptions and domain of validity

`Theta` as written is the amplitude factor at an optimal sky position; away from
optimal it is multiplied by an antenna factor that is itself unknown, which broadens
the distance posterior further and does not narrow it. The saturation argument assumes
inclination is essentially unmeasured, which holds for a dominant-quadrupole signal at
detection-threshold loudness. **Higher modes and precession break the degeneracy** and
tighten the distance, so the ceiling does not apply to a loud, inclined, high-mass
event; `skills/knowledge/07_detection_and_inference/higher_mode_searches.md` is where that
information comes from. The `77`-event sample is small and the cuts are empirical.

## Conventions

`D` is luminosity distance, `iota` the angle between the orbital angular momentum and
the line of sight, `rho` the network signal-to-noise ratio. `Theta` here folds only the
inclination, not the antenna pattern. `NA` denotes Nicholl & Andreoni.

## Failure modes

1. **Scaling the cut by `1/rho`.** The quantity does not scale that way. A loud event
   has the same fractional distance error as a quiet one.
2. **Reading `sigma_D / D ~ 1/rho` from the Fisher matrix.** That is the amplitude-only
   result and it is wrong by a factor of three at threshold and forty at `rho = 100`.
   `skills/knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md`
   states the general rule this is a case of: correlations always make errors worse.
3. **Applying the cut automatically.** `NA` warn against this, and the warning has
   teeth: an unusually nearby event, which is exactly the one worth following up, may be
   the one that fails a strict cut.
4. **Using it on neutron-star candidates as if the quoted purity applied.** Purity
   falls from `75 %` to `44 %` on that subset.
5. **Forgetting the degeneracy is with distance, so a kilonova brightness prediction
   inherits it.** Predicting a counterpart magnitude requires the distance, and the
   distance is uncertain by a third for geometric reasons that no amount of
   signal-to-noise will fix. An electromagnetic detection breaks it; nothing in the
   gravitational-wave data does.
6. **Assuming the ceiling is a bound on a single detector's measurement.** It is a
   statement about a network measurement of a quadrupole-dominated signal.
   Polarization information from a third detector constrains `iota` and lowers it, which
   is a further reason `sky_localization_and_the_informative_non_detection.md` matters.
7. **Treating `p(terrestrial)` and the distance cut as independent tests.** Both are
   built from the same low-latency data.

## Boundary of this source

`NA` supply the O3 alert sample, the cuts and their completeness and purity, and offer
the amplitude argument for why a fractional cut should work. **They do not compute the
inclination-marginalized width, do not observe that it is independent of
signal-to-noise, and their stated mechanism attributes the effect to the wrong term.**
The derivation and the correction are done here. `NA` do not treat how `BAYESTAR`
constructs the distance posterior, nor what a spurious trigger's distance posterior
looks like, which would be needed to predict the purity rather than measure it.

## Source

Nicholl, M. and Andreoni, I. (2024). "Electromagnetic follow-up of gravitational waves:
review and lessons learned." *Phil. Trans. R. Soc. A*. arXiv:2410.18274v1. Sec. 4(a),
Fig. 9, Table 2, and conclusion (iv). **Open access.** The inclination amplitudes are
those of `skills/knowledge/02_binary_dynamics/inclination_and_polarization_amplitudes.md`.
See `references/sources.md`.
