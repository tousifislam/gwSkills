---
id: environmental-dephasing
title: Why environments enter at negative PN order, and why that hands the problem to LISA
layer: 05_environmental_effects
version: 0.1.0
maturity: provisional
primary_source: arXiv:2511.14841
source_equations: ["4.5.36", "4.5.39", "4.7.44", "4.7.45", "4.7.46", "4.7.47", "4.7.48"]
requires:
  - dynamical-friction-and-accretion
  - pn-order-counting
  - taylor-approximants
used_by: []
checks:
  - scripts/check_environments.py
---

## Purpose

`dynamical_friction_and_accretion.md` gives forces. This file converts them into the
only thing a detector measures, the phase, and extracts the single structural fact
that governs the whole subject: **environmental effects enter the phase at large
negative post-Newtonian orders.** Everything about which detector can constrain
them, and about which parameters they bias, follows from that one statement.

## The machinery

Add a generic environmental term to the radiation-reaction equation, `CG`
Eq. (4.7.44):

```
rdot_p = - (64/5) m_p M^2 r_p^-3  -  epsilon K r_p^gamma / M^gamma
```

with `epsilon` proportional to the environment density. Expanding to first order in
`epsilon` and integrating gives a phase correction, `CG` Eqs. (4.7.46), (4.7.47),

```
Psi_gw = (3/128) (pi m_p^(3/5) M^(2/5) f_gw)^(-5/3) [ 1 - K_Psi x^(-3-gamma) ]
```

Since a term scaling as `x^n` inside that bracket sits at `n` PN order, **the PN
order of an environmental effect is exactly `-3 - gamma`**, where `gamma` is the
power of separation in its contribution to `rdot`.

**`CG` supplies its own cross-check on this mapping.** A charged binary emitting
dipole radiation has `gamma = -2`, and `-3 - (-2) = -1`, which is the known
`-1PN` order of dipole radiation. **[verified]**, and it confirms the reading of
Eq. (4.7.46) rather than assuming it.

## The three orders, derived

From the spherically symmetric environment of `CG` Sec. 4.5:

| Effect | `rdot_p` | `gamma` | **PN order** |
|---|---|---|---|
| Collisionless accretion, Eq. (4.5.36) | `-32 pi r_p m_p rho / (v beta)`, `v = sqrt(M/r_p)` | `3/2` | **-4.5** |
| Isotropic collisionless friction, Eq. (4.5.39) | `-2 (kappa/beta) m_p r_p^(5/2) rho / M^(3/2)` | `5/2` | **-5.5** |
| Depleted accretion disk, Eq. (4.6.43) | migration torque, `Sigma` constant | `9/2` | **-7.5** |

The first two `gamma` values are **[verified]** by differentiating `CG`'s own
expressions, with the Keplerian `v` substituted, rather than read off the list in
Eq. (4.7.48). The third is `CG`'s, under stated assumptions; see
`references/sources.md`.

## Why the sign is the whole story

A **positive** PN order is a correction that grows toward merger. **Every one of
these is negative**, so it grows in the opposite direction: **environmental effects
are largest at wide separation and low frequency, and negligible near merger.**

The size of the effect is brutal. Relative to the leading term, a `-4.5PN`
contribution scales as `x^-4.5`, so moving from a late ground-based inspiral at
`x ~ 0.1` to an early LISA inspiral at `x ~ 0.001`:

| Order | growth factor over that range |
|---|---|
| -4.5PN | `1e9` |
| -5.5PN | `1e11` |

**[verified]**. **This is why the constraints in `CG` Fig. 4.3 are many orders of
magnitude tighter for LISA than for ground-based detectors**, and it is not a
statement about sensitivity or noise curves at all. It is the PN order.

**Three consequences follow directly:**

1. **Ground-based detectors are nearly blind to environments**, and correspondingly
   nearly immune to being biased by them. A LIGO parameter estimate is safe from
   this class of systematic.
2. **LISA is exquisitely sensitive and correspondingly exposed.** Extreme and
   intermediate mass-ratio inspirals accumulate cycles precisely where the effect is
   largest. **An unmodelled environment biases the recovered masses, spins and
   distance**, and it is a systematic, so more signal does not average it away.
3. **Environmental terms are nearly orthogonal to PN corrections.** They live at
   `-4.5` and below, while vacuum PN physics lives at `0` and above, so in principle
   they can be separated. That separation is the basis for using a *lack* of
   dephasing to constrain density.

## Constraining a density from a non-detection

The logic in `CG` Fig. 4.3 is that measuring no dephasing bounds `epsilon`, hence
`rho`. The forecast quoted covers densities from accretion-disk scales down to dark
matter scales, over roughly eighteen decades. **The direction of inference is worth
being clear about: this constrains the environment, and it is only a test of
General Relativity once the environment is independently known.** `CG` is explicit
that any claim of new physics requires environmental effects to be under control
first, and this is why.

## Assumptions and domain of validity

1. **First order in `epsilon`.** The expansion assumes the environmental term is a
   small perturbation on radiation reaction, which fails at large separation, which
   is exactly where the effect is largest. **The regime of interest is the regime
   where the approximation is weakest.**
2. **A single `gamma`.** A real environment mixes accretion, friction and torques,
   each with its own `gamma`, and the total is not a single power law.
3. **Constant density, or a fixed power-law profile.** `rho` in these expressions is
   evaluated on the orbit and treated as static; no depletion, no feedback.
4. **Circular, adiabatic, non-spinning inspiral.**
5. **The Newtonian drag and accretion inputs** carry every caveat in
   `dynamical_friction_and_accretion.md`, including the Coulomb logarithm.
6. **`kappa` and `beta` are order-unity constants**, not derived here, and `beta`
   depends on whether a central massive body is present.

## Failure modes

1. **Reading a negative PN order as a small effect.** It is small near merger and
   enormous in the early inspiral, by nine orders of magnitude over LISA's band.
2. **Concluding LIGO can constrain environments competitively.** It cannot, by
   construction, and the reason is the exponent, not the detector.
3. **Claiming a modified-gravity detection from dephasing without bounding the
   environment.** Dipole radiation sits at `-1PN` and environmental terms at `-4.5`
   and below, so those are separable in principle, but only if both are modelled.
   **`G(t)` theory and extra dimensions sit at `-4PN`, half an order from
   collisionless accretion**, and are not comfortably separable at all; see
   `skills/knowledge/09_tests_of_general_relativity/parametrized_post_einsteinian_framework.md`.
4. **Using the linearized result where `epsilon x^(-3-gamma)` is not small.**
   Check it, since the interesting regime is the marginal one.
5. **Assuming the environment is static over the inspiral.** Accretion changes
   `m_p`, and the perturber depletes its own disk.
6. **Quoting `-4.5PN` for all environmental effects.** Accretion, friction and disk
   torques are three different orders, and the disk case at `-7.5` is the steepest.
7. **Treating these as a bias on the phase only.** They are degenerate with mass and
   spin, so they propagate into every recovered parameter.

## Boundary of this source

`CG` derives the leading-order dephasing and stops. It gives no Fisher matrix or
covariance with the vacuum parameters, no treatment of eccentric or precessing
systems, no self-consistent evolution of the environment alongside the binary, and
no relativistic derivation of the drag it feeds in. `CG` itself calls the approach
"a primitive way to consider environmental effects" and notes the background is a
vacuum solution with matter placed on it by hand, with no back-reaction. The
strong-field treatments in its Sec. 4.8 are not used here.

## Source

Cardoso, V., Biswas, S. and Sarkar, S. (2025). "The Physics of Black Holes and
Their Environments: Consequences for Gravitational Wave Science."
arXiv:2511.14841. **Open access.** Secs. 4.5, 4.6, 4.7,
Eqs. (4.5.31)-(4.5.39), (4.6.40)-(4.6.43), (4.7.44)-(4.7.48).
