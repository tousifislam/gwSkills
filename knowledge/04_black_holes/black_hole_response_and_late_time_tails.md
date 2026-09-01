---
id: black-hole-response-and-late-time-tails
title: Prompt, ringdown, tail, and the three analytic structures behind them
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: arXiv:2511.14841
source_equations: ["2.6.64", "3.1.1"]
requires:
  - quasinormal-mode-definition
  - light-ring-and-the-eikonal-correspondence
used_by:
  - spectral-instability-and-echoes
checks:
  - scripts/check_response.py
---

## Purpose

`quasinormal_mode_definition.md` establishes that a QNM expansion is not a complete
basis. This file says **what the rest of the signal is.** A black hole's response to
any perturbation has three stages, and they are not three approximations to one
thing: **each comes from a different feature of the Green's function in the complex
frequency plane.** Knowing which stage you are looking at, and which analytic
structure produced it, is what keeps a ringdown fit honest.

## The three stages and their origins

Inverting the Laplace transform means deforming a contour in the complex `omega`
plane. The integrand has three distinct features, and the time-domain signal
inherits one contribution from each:

| Stage | Analytic structure | Behaviour | Physical picture |
|---|---|---|---|
| **Prompt** | the `omega = 0` region | direct, sharp | flat-space on-light-cone propagation, source straight to observer |
| **Ringdown** | **poles** of the Green's function | damped sinusoids | radiation orbiting near the light ring, leaking out |
| **Tail** | the **branch cut** at `omega = 0` | power law `t^(-2l-3)` | backscatter off the curvature at large `r` |

**The quasinormal frequencies are, by definition, the poles**: the zeros of the
Wronskian, or of `A_in`. That is what a QNM *is*, and everything else in the signal
is not a QNM. The tail in particular can never be represented by any finite or
infinite sum of QNMs, because a branch cut is not a sum of poles.

## Why the middle stage is a light-ring phenomenon

Radiation with near-critical impact parameter orbits the hole several times before
escaping, so a distant observer sees the source, then a train of exponentially
damped pulses. The damping follows `CG` Eq. (1.4.26), the Lyapunov exponent of the
light ring, which is the correspondence established in
`light_ring_and_the_eikonal_correspondence.md`. **The ringdown is the light ring
leaking, and the QNM poles are the mathematical statement of it.**

## Price's law and the exponent that trips people

The generic late-time decay `CG` quotes is

```
Psi ~ t^(-2l-3)              at fixed radius
```

so `l = 2` gives `t^-7`. **But this exponent is location dependent**, and the
version quoted is the one at fixed `r`. At future null infinity, which is where a
gravitational-wave detector effectively sits, the decay is `u^(-l-2)`, so `l = 2`
gives `u^-4`. **[verified]** as distinct exponents; using the fixed-`r` law on a
waveform extracted at null infinity is off by three powers at `l = 2`.

**Tails exist because curvature backscatters**, so they are a statement about the
long-range `1/r` fall-off of the potential, not about the horizon. That matters for
the next file: a horizonless object shows tails too.

## What this buys a ringdown analysis

1. **A start time is not a convention.** Before the light-ring pulse arrives, the
   signal is prompt response, and no QNM fit can describe it. Fitting too early
   fits the prompt signal with damped sinusoids and returns biased frequencies.
2. **A stop time is not a convention either.** Once the tail dominates, a QNM fit
   is fitting a power law with exponentials.
3. **Overtones are poles, not corrections.** Adding overtones extends the pole sum;
   it never reproduces the branch cut.
4. **The tail amplitude is a curvature measurement**, independent of the light ring
   and of the horizon.

## Assumptions and domain of validity

1. **Linear perturbation theory** on a fixed background. The stages are defined by
   the structure of a linear Green's function.
2. **Asymptotically flat, massless fields.** A massive field has an entirely
   different late-time behaviour, oscillatory and much slower, and Price's law does
   not apply.
3. **Initially compact or static data.** The tail exponent depends on the initial
   data class; `-2l-3` is the standard case, and initially non-static data give a
   different power.
4. **The three stages overlap.** There is no sharp time at which one ends, and the
   separation is only clean when their timescales are well separated.
5. `CG` presents the picture for Schwarzschild.

## Failure modes

1. **Using `t^(-2l-3)` at null infinity.** There the exponent is `-l-2`.
2. **Expecting a QNM sum to capture the tail.** It cannot: poles versus branch cut.
3. **Fitting a ringdown from the waveform peak without justification.** The peak is
   near the transition, and the prompt contribution is not a QNM.
4. **Reading the prompt signal as a `n = 0` QNM with a weird phase.**
5. **Assuming tails prove the presence of a horizon.** They come from backscatter
   off curvature far away, and horizonless objects have them too.
6. **Applying Price's law to a massive field.** The late-time behaviour is
   qualitatively different.
7. **Treating the branch cut as a numerical artefact.** It is a genuine feature of
   the Green's function and carries real signal.

## Boundary of this source

`CG` gives the contour argument and the three-stage picture without deriving the
tail exponent, the initial-data dependence, or the location dependence of the
power law. It does not treat the nonlinear tails now seen in numerical relativity,
the Kerr case where the tail exponents differ, or the practical question of where a
ringdown fit should start, which it discusses qualitatively elsewhere.

## Source

Cardoso, V., Biswas, S. and Sarkar, S. (2025). "The Physics of Black Holes and
Their Environments: Consequences for Gravitational Wave Science."
arXiv:2511.14841. **Open access.** Secs. 2.6, 3.1.1. Price, R. H. (1972),
*Phys. Rev. D* **5**, 2419.
