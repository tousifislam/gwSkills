---
id: short-wave-expansion
title: Geometric optics for gravitational waves, and the three transport laws
layer: 06_propagation_and_cosmology
version: 0.1.0
maturity: provisional
primary_source: Ezquiaga and van de Meent (2026), NBI lecture notes
source_equations: ["6.1.6", "6.1.7", "6.1.8", "6.1.9", "6.1.10", "6.1.11"]
requires:
  - geometric-optics-regime
used_by:
  - cosmological-propagation-and-standard-sirens
  - wave-lensing-and-the-morse-phase
checks:
  - scripts/check_propagation.py
---

## Purpose

`skills/knowledge/01_fundamentals/geometric_optics_regime.md` defines a gravitational wave
as a short-wavelength ripple on a slowly varying background, and hands off: it names
"the transport equations that evolve amplitude and polarization along null
geodesics" as outside its source. **This file is that hand-off**, and it supplies
the three laws that everything else in this layer uses.

## The expansion

Write the perturbation as a fast phase times a slowly varying amplitude, `EvdM`
Eq. (6.1.6),

```
h_mu_nu = Re[ ( A_mu_nu + eps A^(1)_mu_nu + eps^2 A^(2)_mu_nu + ... ) e^(i theta / eps) ]
```

with `k_mu = grad_mu theta`, scalar amplitude `A = sqrt(A*_mu_nu A^mu_nu)` and
polarization `eps_mu_nu = A_mu_nu / A`. The bookkeeping parameter `eps` counts
`lambdabar / L_B`, the wavelength against the background curvature scale.

**The one structural difference from flat space** is the term `2 Rbar_(a mu b nu)
hbar^(ab)` in the propagation equation, which **behaves as a mass term**. It is
absent at the two leading orders and first appears at `O(eps^0)`, `EvdM`
Eq. (6.1.11). That ordering is why geometric optics works at all, and why it fails
when the curvature scale approaches the wavelength.

## Order by order

**At `O(eps^-2)`:**

```
gbar^(mu nu) k_mu k_nu = 0          k^mu grad_mu k_nu = 0
```

**Gravitational waves travel on null geodesics of the background, at the speed of
light.** The equations are the flat-space ones with `eta -> gbar`. In this limit
the null geodesics are the **rays**.

**At `O(eps^-1)`, three transport laws:**

| | Law | Meaning |
|---|---|---|
| Eq. (6.1.8) | `grad_mu (A^2 k^mu) = 0` | **graviton number is conserved** |
| Eq. (6.1.9) | `k^a grad_a eps_mu_nu = 0` | **polarization is parallel transported** |
| Eq. (6.1.10) | `k^a eps_(a mu) = 0` | **transversality is preserved** |

Each carries a consequence worth stating separately.

**Amplitude.** `grad_mu(A^2 k^mu) = 0` is a conservation law for a current, not a
statement about `A` itself. In flat space with spherical symmetry it integrates to
`A^2 r^2 = const`, hence **`A ~ 1/r`** **[verified]** by solving the equation rather
than asserting the fall-off. **The familiar `1/r` is the geometric-optics
conservation law in disguise**, and in a curved background the same law gives a
different fall-off, which is where the luminosity distance of
`cosmological_propagation_and_standard_sirens.md` comes from.

**Polarization.** Parallel transport means the polarization does not rotate relative
to a frame carried along the ray, and **`+` does not convert into `x`**. Any claimed
polarization mixing during propagation is a departure from geometric optics, from
General Relativity, or both.

**Transversality.** `k^a eps_(a mu) = 0` is preserved by the transport, so a wave
that starts transverse stays transverse. The gauge conditions are not re-imposed at
each point; they propagate.

## What "geometric optics" and its synonyms mean

`EvdM` is explicit that **short-wave expansion, eikonal approximation, geometric
optics and WKB are the same approximation** under four names, inherited from
different fields. The repository uses all four in different layers:
`light_ring_and_the_eikonal_correspondence.md` calls it eikonal,
`geometric_optics_regime.md` calls it geometric optics, and the QNM literature calls
it WKB. **They are one condition, `lambdabar << L_B`.**

## Assumptions and domain of validity

1. **`lambdabar << L_B`.** Everything here is the leading two orders in that ratio.
2. **Vacuum background.** `EvdM` solves the vacuum propagation equation; matter
   changes the Riemann coupling.
3. **The Riemann term is subleading.** It enters at `O(eps^0)` as an effective mass,
   so it does not affect the null-geodesic or transport results, but it does affect
   the first corrections.
4. **Lorenz gauge**, which is what gives Eq. (6.1.10).
5. **The expansion is asymptotic**, not convergent, and `eps` is a bookkeeping
   device rather than a physical parameter.

## Failure modes

1. **Assuming `A ~ 1/r` universally.** The conserved quantity is `A^2 k^mu`, and the
   fall-off follows from the background. In cosmology it becomes `1/(a r)`.
2. **Expecting polarization mixing from propagation.** Parallel transport forbids it
   at this order.
3. **Using geometric optics when the wavelength approaches the lens scale.** That is
   the diffraction regime of `wave_lensing_and_the_morse_phase.md`.
4. **Reading "GWs travel at `c`" as exact.** It is the `O(eps^-2)` result; the
   Riemann term at `O(eps^0)` acts like a mass and induces dispersion.
5. **Treating the four names as four approximations.** They are one.
6. **Applying the vacuum result inside a matter distribution**, where the Riemann
   coupling need not vanish.

## Boundary of this source

`EvdM` derives the expansion to `O(eps^0)` and stops at writing Eq. (6.1.11) without
solving it. It does not treat the subleading corrections quantitatively, wave-optics
propagation in a general background, birefringence in modified gravity, or the
graviton mass constraints that the effective mass term would control.

## Source

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen. Sec. 6.1,
Eqs. (6.1.5)-(6.1.11). Version dated 3 March 2026; see `references/sources.md`.
