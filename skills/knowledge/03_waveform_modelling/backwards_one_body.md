---
id: backwards-one-body
title: Run the light-ring congruence backwards and the merger falls out with nothing fitted
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: McWilliams (2019), arXiv:1810.00040
source_equations: ["1", "2", "4", "6", "7", "8"]
requires:
  - light-ring-and-the-eikonal-correspondence
  - modelling-approach-domains
used_by:
  - bob-validation-and-the-superkick-disagreement
  - the-direct-wave-and-what-bob-explains
checks:
  - scripts/check_bob.py
---

## Purpose

This layer now covers three modelling families, and all three fit the merger to
numerical relativity. Effective-one-body calibrates it
([[seobnrv5-construction]]), Phenom fits an ansatz to it
([[phenomenological-construction]]), and a surrogate interpolates it
([[surrogates-and-the-numerical-relativity-error-floor]]). **BOB derives it**, and
whether or not one prefers the result, the fact that a merger-ringdown waveform can be
written down from the remnant's geometry alone is worth having on the record.

## The observation the model is built on

`skills/knowledge/04_black_holes/light_ring_and_the_eikonal_correspondence.md` establishes that
a perturbed black hole's quasinormal modes are the light ring: the frequency is the null
orbital frequency and the damping is the Lyapunov exponent of nearby null geodesics.
Separately, the effective-one-body picture puts the *peak* of the merger amplitude at the
perturber crossing the light ring of the effective spacetime.

`McW` states the resulting puzzle directly: **how can the waveform at merger and the
waveform long after both correspond to disturbances at the light ring?** His answer is
that they are the same disturbance at different times, and that the ringdown is the
late-time behaviour of a null congruence that *converged* at the peak.

**So run it backwards.** Quasinormal-mode derivations follow the congruence forwards from
the light ring and keep the late-time exponential. Following it back to where the bundle
converges gives the amplitude before the peak, which is the merger.

## The amplitude, and a factor of two hiding in it

Perturbing null geodesics away from the light ring in all directions, `McW` Eq. (1), and
imposing that they remain null, gives radial divergence `dr ~ cosh[gamma(t - t_p)]`. The
transport equation relating the congruence's cross-section to the wave amplitude is then
`k^mu partial_mu (dr A) = 0`, `McW` Eq. (4), so

```
A  =  A_p  sech[ gamma (t - t_p) ]
```

**`McW` flags that this differs from the standard treatment**, which uses the empty-space
transport law `k^mu partial_mu (dA^(1/2) A) = 0` and would give `sech^(1/2)` instead. His
argument is that the light-ring-to-quasinormal-mode duality is a near-zone property of
the Kerr solution, a feature of the source rather than of the emission, so the strong-field
transport applies.

**The difference is not cosmetic.** At late times `sech(x)` decays at rate `1` and
`sech^(1/2)(x)` at rate `1/2` **[verified]**, so at fixed `gamma` the two differ by
**exactly a factor of two in the ringdown damping time**: `10.39 M` against `20.79 M`
for a Schwarzschild remnant **[verified]**. Choosing the wrong exponent while keeping the
right `gamma` gives a ringdown twice as long as the black hole's.

**Which fixes the convention for `gamma`.** Layer 04 gives `omega_I = (n + 1/2) lambda`
with `lambda` the Lyapunov exponent, so the fundamental decays at `lambda/2`. Matching
`sech` requires

```
gamma  =  lambda / 2  =  omega_I         tau = 1 / omega_I
```

**[verified]** against `qnm`: `omega_I / (lambda/2)` converges to `0.9990` by `l = 20`.
**BOB's `gamma` is the quasinormal damping rate, which is half the Lyapunov exponent**,
and `McW` notes that his perturbation convention "amounts to a different convention for
the Lyapunov coefficient". The exponent and the convention are entangled, and getting one
right while getting the other wrong is a factor of two.

## The frequency, and what its exponent tells you

`McW` closes the model with a relation between the news amplitude and the frequency,
`McW` Eq. (6),

```
|N_lm|^2  =  16 pi xi_lm  Omega Omegadot  =  8 pi xi_lm  d(Omega^2)/dt
```

with `xi_lm = m^2 dJ/dOmega` approximately constant through the late inspiral and merger.
Assigning the `sech` to `psi_4` and using `|N| = |psi_4| / Omega`, this integrates
**[verified]** symbolically to

```
Omega  =  [ Omega_0^4  +  k ( tanh[(t-t_p)/tau] - tanh[(t_0-t_p)/tau] ) ]^(1/4)
```

which is `McW` Eq. (7), with `k` fixed by `McW` Eq. (8) so that `Omega` approaches the
remnant's quasinormal frequency.

**The exponent on `Omega` records which quantity carries the `sech`.** Assigning it to
the news instead gives `Omega^2 = C + k tanh` **[verified]**, not `Omega^4`. That is not a
detail: [[bob-validation-and-the-superkick-disagreement]] records that the later
literature finds the news is where the ansatz works best, and the frequency formula must
be built consistently with that choice.

## What is fitted, which is nothing

| Ingredient | Where it comes from |
|---|---|
| damping time `tau` | the remnant's quasinormal mode |
| asymptotic frequency `Omega_QNM` | the remnant's quasinormal mode |
| peak amplitude `A_p` | continuity with the inspiral |
| `t_0 - t_p`, `Omega_0` | continuity with the inspiral, `McW` Eq. (9) |

**No parameter is fitted to numerical relativity.** Against `442` simulations for
`SEOBNRv5HM`, `1528` for `NRSur7dq4`, and a parameter-space fit for Phenom, that is a
different kind of object, and it is why `McW` can claim the model "maintains accuracy back
to the innermost stable circular orbit", reducing the need for phenomenological degrees of
freedom in the late inspiral.

**The scientific value is not primarily accuracy.** A model with no free parameters that
agrees with simulations is evidence that the physical picture behind it is right, which is
what `McW` claims: the agreement "strongly suggests that the description of the binary
that motivates the model is providing a physically meaningful description".

## Inputs and output

Input: a remnant mass and spin, and the amplitude, frequency and frequency derivative at
a transition point in the inspiral. Output: the merger-ringdown. **The remnant is an
input, not an output**, so BOB inherits the accuracy of whatever supplies it, which is
`skills/knowledge/04_black_holes/final_mass_and_spin.md` or
[[remnant-surrogates]].

## Assumptions and domain of validity

The construction assumes nonlinear effects remain small throughout the coalescence, which
is the same assumption behind the close-limit approximation and the effective-one-body
merger. The congruence argument is derived for `l = |m|` modes; `McW` notes that a
numerical study suggests radial expansion dominates for `l > |m|` too, and shows agreement
for `(2,1)`, but leaves it open. `xi_lm` constant is an approximation checked in earlier
work, not derived here.

## Conventions

`gamma = 1/tau` is the quasinormal damping rate, **not** the Lyapunov exponent, which is
`2 gamma`. `t_p` is the time of peak amplitude. `Omega` is an orbital frequency, so the
mode frequency is `m Omega`. `McW` denotes McWilliams.

## Failure modes

1. **Using `sech^(1/2)` with BOB's `gamma`.** A ringdown twice as long as the remnant's
   **[verified]**.
2. **Confusing `gamma` with the Lyapunov exponent.** They differ by two, and layer 04
   uses the Lyapunov convention.
3. **Taking the `Omega^4` form while assigning the `sech` to the news.** The exponent
   follows from the choice; mixing them is inconsistent.
4. **Reading "no fitted parameters" as "no inputs".** The remnant mass and spin come from
   elsewhere and carry their own error.
5. **Applying the congruence argument to `l > |m|` without qualification.** `McW` leaves
   it open, and those modes suffer mode mixing anyway
   ([[ringdown-mode-mixing]]).
6. **Expecting the model to supply the inspiral.** It supplies the merger-ringdown and a
   matching condition; the inspiral is someone else's, which is what
   [[bob-validation-and-the-superkick-disagreement]] covers.
7. **Assuming a parameter-free model must be less accurate.** The validation record says
   otherwise, and the point of having no parameters is that agreement is then evidence
   about the physics.

## Boundary of this source

`McW` derives the model and demonstrates agreement with numerical relativity for example
cases spanning the testable parameter space. **The paper does not state the factor of two
between the two transport laws in terms of the damping time, does not identify its
`gamma` with the quasinormal damping rate against layer 04's Lyapunov convention, and does
not note that the exponent on `Omega` encodes which waveform quantity carries the `sech`.**
All three are derived here. The paper does not treat precession, eccentricity, or the
systematic validation across a catalogue, which is
[[bob-validation-and-the-superkick-disagreement]].

## Source

McWilliams, S. T. (2019). "Analytical Black-Hole Binary Merger Waveforms."
*Phys. Rev. Lett.* **122**, 191102. arXiv:1810.00040v2. Eqs. (1), (2), (4), (6), (7), (8),
(9). **Open access.** Quasinormal frequencies from `qnm` 0.4.4; the eikonal correspondence
is `skills/knowledge/04_black_holes/light_ring_and_the_eikonal_correspondence.md`.
See `references/sources.md`.
