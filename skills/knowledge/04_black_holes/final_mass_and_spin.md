---
id: final-mass-and-spin
title: The remnant mass and spin, and the two limits that anchor the fits
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: jimenez-forteza-et-al-2017
source_equations: ["2", "12"]
requires: [kerr-qnm-spectrum, circular-orbit-energy-and-flux]
used_by: [black-hole-spectroscopy]
checks: scripts/check_final_state.py
---

## Purpose

Numerical-relativity fits map binary parameters onto the remnant; an equal-mass
non-spinning merger gives `a_f = 0.6864` and `M_f / M = 0.9516`. They bridge layer 02
and layer 04: the quasinormal spectrum needs `(M_f, a_f)`, and nothing in
post-Newtonian theory supplies them.

## Where the numbers come from

There is no closed-form answer. `M_f` and `a_f` are obtained from fits to
numerical relativity. `JF` combine 427 aligned-spin simulations from four
independent codes: SXS (161), RIT (107), GaTech (114) and BAM (45), after
removing 16 cases on data-quality grounds. [`JF` Sec. II A]

These are data-driven fits, not derivations, and inherit the calibration range and
the error budget of the simulations behind them.

## The canonical numbers

Equal mass, non-spinning:

```
a_f      = 0.6864
M_f / M  = 0.9516
E_rad    = 4.84 percent of the total mass
```

A worked example, GW150914-like at `36 + 29 M_sun` non-spinning:
`M_f = 61.9 M_sun`, `a_f = 0.680`, `E_rad = 3.08 M_sun`.

Roughly five percent of the total mass leaves as gravitational waves in the last
moments, the largest energy release of any known process.

Checked in `scripts/check_final_state.py`: `check_equal_mass_nonspinning_values`, `check_gw150914_like_case`.

## Two analytic limits are built in, not fitted

`JF` constrain the ansatz with the extreme-mass-ratio limit rather than fitting it,
so the fits stay sensible far outside the simulated range.

**Orbital angular momentum.** As `eta -> 0` the remnant spin is the orbital angular
momentum of the test particle at the Schwarzschild innermost stable circular orbit:

```
a_f / eta  ->  2 sqrt(3)  =  3.4641                           [JF Eq. (12)]
```

The ratio is `3.1532` at `q = 10`, `3.4399` at `q = 200`, `3.4591` at
`q = 1000`.

**Radiated energy.** As `eta -> 0` it is the test-particle binding energy at ISCO,
from `JF` Eq. (2) with `rho_ISCO = 6`:

```
E_rad / eta  ->  1 - sqrt(8/9)  =  0.057191
```

The ratio is `0.062612` at `q = 100`, `0.057750` at `q = 1000`, `0.057247` at
`q = 10000`.

Both limits are the test-mass results of layer 02, fixed by the Schwarzschild ISCO
of `innermost_circular_orbit.md`.

Checked in `scripts/check_final_state.py`: `check_extreme_mass_ratio_spin_limit`, `check_extreme_mass_ratio_energy_limit`.

## Do not use the linear estimate at comparable mass

The extreme-mass-ratio limit suggests `a_f ~ 2 sqrt(3) eta`, which overestimates the
spin at comparable mass:

| `q` | `eta` | `a_f` | `2 sqrt(3) eta` | overestimate |
|---|---|---|---|---|
| 1 | 0.2500 | 0.6864 | 0.8660 | 26 percent |
| 4 | 0.1600 | 0.4716 | 0.5543 | 18 percent |
| 100 | 0.0098 | 0.0335 | 0.0340 | 1 percent |

The linear form is a limit, not an approximation.

Checked in `scripts/check_final_state.py`: `check_linear_estimate_fails_at_comparable_mass`.

## The hang-up effect

Aligned spins resist merger, the binary hangs up at larger separation, and both the
final spin and the radiated energy rise sharply. Equal mass, `chi_1 = chi_2`:

| `chi` | `a_f` | `M_f/M` | `E_rad` |
|---|---|---|---|
| -0.80 | 0.4268 | 0.9665 | 3.35 percent |
| 0.00 | 0.6864 | 0.9516 | 4.84 percent |
| +0.80 | 0.9076 | 0.9112 | 8.88 percent |
| +0.99 | 0.9491 | 0.8875 | 11.25 percent |

The radiated energy more than triples between strongly anti-aligned and strongly
aligned spins, so a remnant estimate that ignores spin is off by a factor, not a
percentage.

The Kerr bound holds: over a grid in `q` up to 20 and both spins
up to `0.99`, the maximum `a_f` is `0.989`, always below one. The fits do not
produce naked singularities.

Checked in `scripts/check_final_state.py`: `check_hangup_effect`, `check_kerr_bound_is_respected`.

## Why this matters for the ringdown

The quasinormal spectrum of [[kerr-qnm-spectrum]] is a function of `(M_f, a_f)`,
not of the total mass and the initial spins.

- `f ~ 1/M_f`, so using `M` instead of `M_f` biases the frequency by about
  5 percent for a non-spinning equal-mass merger, and more for aligned spins.
- `a_f = 0.686` rather than `0` shifts the fundamental `(2,2,0)` frequency by tens
  of percent, from `M omega_R = 0.374` to `0.53`, per the table in
  [[kerr-qnm-spectrum]].

Both errors shift the ringdown frequency in the same direction and neither is small,
so a ringdown prediction built from the pre-merger masses fails.

Checked in `scripts/check_final_state.py`: `check_remnant_mass_biases_the_ringdown_frequency`, `check_spin_shifts_the_ringdown_frequency_further`.

## Accuracy

`JF` report that under two-dimensional fits, 90 percent of relative errors on the
final spin are below 3 percent, with absolute residuals `Delta chi_f <= 0.025`.
[`JF` Sec. II]

Two independent implementations, the UIB2016 fit and the PhenomD final-spin fit,
agree with each other to between `5e-5` and `3e-4` across mass ratios from 1 to 100.
That agreement is much tighter than the fits' accuracy against NR, which is the
relevant error bar.

Checked in `scripts/check_final_state.py`: `check_two_fits_agree`.

## Assumptions and domain of validity

1. **Non-precessing**, aligned or anti-aligned spins only. Precessing remnants
   need a different treatment, and LALSimulation exposes separate routines.
2. **Quasi-circular** inspiral. Eccentric mergers are outside the calibration.
3. **Vacuum binary black holes.** Neutron star mergers radiate differently and may
   not form a black hole at all.
4. Calibrated within the simulated range in `q` and spin; the extreme-mass-ratio
   behaviour is imposed analytically, but intermediate extrapolation is still
   extrapolation.
5. The fits give the final state, after the transient. They say nothing about
   when the remnant becomes a stationary Kerr black hole, which is the ringdown
   start-time problem.

## Failure modes

1. **Using `a_f ~ 2 sqrt(3) eta` at comparable mass.** 26 percent high at equal
   mass.
2. **Computing a ringdown frequency from the total mass** rather than `M_f`. A
   5 percent frequency bias before spin is even considered.
3. **Ignoring spin in a remnant estimate.** The radiated energy varies by more than
   a factor of three across the aligned-spin range.
4. **Applying non-precessing fits to a precessing binary.**
5. **Treating the fits as exact.** They are calibrated to NR at the few-percent
   level, and that uncertainty propagates into every ringdown prediction.
6. **Assuming the remnant spin can approach 1 for comparable masses.** Equal-mass
   non-spinning mergers land near `0.686`, and even maximal aligned spins stay
   below `0.95` in these fits.
7. **Forgetting that `M_f < M`.** Roughly 5 percent of the mass is gone.

## Boundary of this source

`JF` cover aligned-spin final spin and radiated energy. Precessing remnants,
remnant recoil (the kick), and eccentric or matter-containing systems are all
outside it. The excitation amplitudes of the quasinormal modes, which decide
how loud each mode is in the ringdown, are a separate problem and remain the
largest open item in this layer.

## Source

Jiménez-Forteza, X., Keitel, D., Husa, S., Hannam, M., Khan, S. and Pürrer, M.
(2017). "Hierarchical data-driven approach to fitting numerical relativity data for
nonprecessing binary black holes with an application to final spin and radiated
energy." *Phys. Rev. D* **95**, 064024. arXiv:1611.00332. Open access.
Secs. II, III, Eqs. (2) and (12).

Numerical values computed with LALSimulation's
`bbh_final_mass_non_precessing_UIB2016` and
`bbh_final_spin_non_precessing_UIB2016`, cross-checked against
`SimIMRPhenomDFinalSpin`.
