---
id: second-order-self-force-waveforms
title: Second-order self-force is necessary and sufficient for EMRIs, and exists only for the simplest orbit
domain: waveform_modelling
version: 0.1.0
status: partially-addressed
maturity: established-open-problem
origin_type: white-paper
statement_strength: community-consensus
question: Can the post-adiabatic self-force expansion be completed for generic Kerr orbits, given that adiabatic order is useless and the term beyond post-adiabatic is unnecessary?
requires: [first-law-and-self-force-comparison, self-force-information-in-eob, kerr-geodesics-and-the-carter-constant, teukolsky-equation, waveform-accuracy-requirements]
possible_routes: [extending 2SF from Schwarzschild quasicircular to Kerr, eccentric and inclined 2SF, multiscale expansion with numerical source terms, effective one body absorbing self-force information]
software: [FastEMRIWaveforms, bhptoolkit, KerrGeoPy, BHPTNRSurrogate]
sources: [arXiv:2311.01300]
checks: scripts/check_emri_phasing.py
---

## Question

**Is second-order self-force the right stopping point, and what is stopping it from
covering the orbits EMRIs actually have?**

## Why it matters

**The stopping point is not a matter of taste, and the argument that fixes it is three
lines long.** Getting it right tells the field exactly how much theory to build, which is
rare.

## The size of the gap

The inspiral phase in the two-timescale expansion, with `eps` the mass ratio:

```
Phi  =  (1/eps) [ Phi_0  +  eps Phi_1  +  O(eps^2) ]
```

`Phi_0` is adiabatic and comes from orbit-averaged fluxes. `Phi_1` is post-adiabatic and
needs the **second-order** self-force. Evaluate the three terms. **[verified]**

| `eps` | system | adiabatic `1/eps` | **omitted at adiabatic order** | **omitted at post-adiabatic order** |
|---|---|---|---|---|
| `1e-5` | EMRI | `1e5` rad | `1` rad | **`1e-5` rad** |
| `1e-3` | light IMRI | `1e3` rad | `1` rad | `1e-3` rad |
| `1e-2` | IMRI | `1e2` rad | `1` rad | `1e-2` rad |

**Both halves of the argument are in that table.**

**Adiabatic order is not enough**, because it omits a term of order `1` radian regardless
of mass ratio, and coherently tracking `1e5` cycles needs far better than a radian.

**Post-adiabatic order is more than enough**, because what it omits is `O(eps)`, and at
`eps = 1e-5` that is `1e-5` rad. The requirement from [[waveform-accuracy-requirements]]
at `rho = 1000` is an rms dephasing of `1.4e-3` rad, so **the neglected term is `141`
times below the requirement** **[verified]**. Third-order self-force is not merely
unnecessary, it is unnecessary by two orders of magnitude.

**That is an unusually clean result: the theory has a floor and a ceiling, and they are
one order apart.** Almost nothing else in waveform modelling does.

## What is established

- [[first-law-and-self-force-comparison]]: how self-force quantities are compared
  gauge-invariantly, which is what makes 2SF results checkable at all.
- [[self-force-information-in-eob]]: EOB already absorbs first-order information, so the
  route by which 2SF reaches a usable model exists.
- [[kerr-geodesics-and-the-carter-constant]]: the generic orbit has three frequencies,
  which is the whole difficulty below.
- [[teukolsky-equation]]: the field equation the sources have to be built for.

## What is missing

**Second-order self-force has been computed for quasicircular orbits in Schwarzschild.
EMRIs are eccentric, inclined and around Kerr.** The missing cases, in increasing order
of difficulty:

1. **Kerr rather than Schwarzschild.** The primary is a rapidly spinning massive black
   hole. Nothing about the astrophysics suggests `a = 0`.
2. **Eccentric orbits.** The white paper puts EMRI eccentricity in `0 < e < 0.2` at
   plunge, having decayed from much larger values. `e = 0` is the one case solved.
3. **Inclined orbits.** Generic Kerr geodesics are triperiodic, so the source is a triple
   Fourier series rather than a single frequency.
4. **The spin of the secondary**, which enters at post-adiabatic order and is therefore
   *required* at exactly the order being computed, not a refinement.

## Possible routes

- **Extend 2SF outward from the solved case**, one parameter at a time. Well posed, and
  slow: each added dimension multiplies the mode sums.
- **Multiscale expansion with numerically computed source terms**, avoiding closed forms.
- **Let EOB carry it**, using 2SF results to fix EOB functions and then evaluating EOB
  across the parameter space. [[self-force-information-in-eob]] is the precedent, and this
  is the route by which the calculation reaches a waveform anyone can run.

## How you would know you succeeded

A post-adiabatic waveform for a generic Kerr inspiral, with eccentricity and inclination,
whose accumulated phase over `1e5` cycles agrees with an independent calculation to better
than `1e-2` rad, and which evaluates fast enough to sample. Both clauses have failed
before, separately.

## Epistemic status

The `Phi = eps^-1 (Phi_0 + eps Phi_1 + ...)` structure and the identification of 2SF as
the post-adiabatic requirement are standard and are stated in the white paper
[**community-consensus**]. **The tabulated comparison of the omitted terms against the
`1.4e-3` rad requirement, the factor of `141`, and the framing that the theory's floor and
ceiling are one order apart are derived here.** The coefficients of the `O(eps)` remainder
are not known, so `1e-5` rad is a scaling with an unknown coefficient of order one and not
a computed bound.

## Sources

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. **Open access.**
Sec. 2.2, Sec. 4.3.3 and Sec. 4.3.5.
