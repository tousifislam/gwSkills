---
id: phase-transitions
title: The millihertz band maps onto the electroweak scale, and the mapping is fixed by redshift alone
domain: cosmology
version: 0.1.0
status: open
maturity: established-open-problem
origin_type: white-paper
statement_strength: community-consensus
question: Which energy scales does a given gravitational-wave band probe through a first-order phase transition, and what limits the inference from a detected background?
requires: [stochastic-background-detection, cmb-and-inflationary-background, gw-frequency-bands, cosmological-propagation-and-standard-sirens, early-universe-backgrounds]
possible_routes: [spectral shape fitting, separating the astrophysical foreground, lattice simulations of the transition, anisotropy of the background]
software: [bilby, pycbc]
sources: [arXiv:2204.05434]
checks: scripts/check_phase_transitions.py
---

## Question

A detector band corresponds to a temperature in the early universe. Which one, and how
tightly is the correspondence fixed?

## Why it matters

The detector band fixes the physics target with no astrophysical modelling: the
correspondence is set by the expansion history between the transition and today.

## The size of the gap

A transition at temperature `T_*` produces gravitational waves with a characteristic
frequency set by the Hubble rate at that time, redshifted to today. The standard result,

```
f_0  =  1.65e-5 Hz  x  (f_*/H_*)  x  (T_*/100 GeV)  x  (g_*/100)^(1/6)
```

evaluates, for a bubble scale `f_*/H_* = 10` and `g_* = 100`, to

| `T_*` | `f_0` | band |
|---|---|---|
| `0.1` GeV, QCD | `1.7e-7` Hz | pulsar timing |
| `1` GeV | `1.7e-6` Hz | pulsar timing |
| `100` GeV, electroweak | `1.7e-4` Hz | LISA |
| `1e3` GeV | `1.7e-3` Hz | LISA |
| `1e5` GeV | `0.17` Hz | decihertz, none exists |

The electroweak scale lands in the middle of the LISA band and the QCD scale in the
pulsar timing band, both as consequences of the linear scaling of `f_0` with `T_*`.
Inverting the relation, the LISA band from `1e-4` to `1e-1` Hz corresponds to `60` GeV to
`6e4` GeV, three decades in energy centred slightly above the electroweak scale.

The mapping is insensitive to the degrees of freedom. The number of relativistic degrees
of freedom enters as `g_*^(1/6)`, so an uncertainty of a factor of `10` in `g_*` moves the
frequency by `1.47`, less than a bin. The dependence on the bubble scale `f_*/H_*` is
linear and is the real uncertainty: it spans roughly an order of magnitude across models,
and it moves the inferred `T_*` by the same factor.

Checked in `scripts/check_phase_transitions.py`: `check_the_tabulated_mapping`,
`check_the_map_is_linear_in_temperature`, `check_the_inversion_of_the_lisa_band`,
`check_the_degrees_of_freedom_barely_matter`, `check_the_bubble_scale_is_the_real_uncertainty`.

## What is established

- [[stochastic-background-detection]]: how a background is measured, and that it enters
  the noise covariance rather than the signal model.
- [[cmb-and-inflationary-background]]: the other primordial background, and why it is
  at a different frequency.
- [[gw-frequency-bands]]: which instrument covers which band.

## What is missing

1. **Separation from the astrophysical foreground.**
   `../data_analysis/overlapping_lisa_sources.md` establishes that unresolved galactic
   binaries dominate below about `1.09` mHz. The electroweak prediction at `1.7e-4` Hz sits
   below that, inside the foreground, so detecting it is a spectral separation problem
   rather than a sensitivity problem.
2. **A predicted spectral shape accurate enough to fit.** The transition's spectrum
   depends on bubble collisions, sound waves and turbulence, which contribute different
   power laws, and the relative weights are not settled.
3. **A degeneracy-breaking observable.** `T_*` and `f_*/H_*` enter the peak frequency as a
   product, so a peak frequency alone measures the product and not either factor. The
   spectral *shape* breaks it, which is why item 2 matters.

Checked in `scripts/check_phase_transitions.py`:
`check_the_electroweak_target_sits_inside_the_galactic_foreground`.

## Possible routes

- **Spectral shape fitting**, which addresses item 3 and needs item 2.
- **Foreground separation**, the same problem as the global fit, and the priority if the
  electroweak scale is the target.
- **Lattice simulations of the transition**, supplying item 2 from theory.
- **Anisotropy**, since a cosmological background is isotropic and the galactic foreground
  is not. This separation uses information the spectral approach discards.

## How you would know you succeeded

A measured background with a spectral shape inconsistent with the sum of known
astrophysical foregrounds, and a `T_*` quoted with the `f_*/H_*` degeneracy either broken
by the shape or explicitly marginalised.

## Epistemic status

First-order phase transitions as a LISA target are the cosmology white paper's
[community-consensus], and the frequency relation is standard. Derived here, not in the
source: the tabulated mapping, the inversion giving `60` GeV to `6e4` GeV for the LISA
band, the `1.47` insensitivity to `g_*`, and the placement of the electroweak prediction
below the galactic confusion boundary of `../data_analysis/overlapping_lisa_sources.md`.

## Sources

Auclair, P. *et al.* (2023). *Cosmology with the Laser Interferometer Space Antenna*.
Living Reviews in Relativity **26**, 5. arXiv:2204.05434. Open access.
