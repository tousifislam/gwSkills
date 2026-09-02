---
id: bayesian-parameter-estimation-and-the-fisher-matrix
title: Errors fall as one over SNR, and correlations always make them worse
layer: 07_detection_and_inference
version: 0.1.0
maturity: provisional
primary_source: Ezquiaga and van de Meent (2026), NBI lecture notes
source_equations: ["7.2.31", "7.2.33", "7.2.36", "7.2.37", "7.2.38", "7.2.44", "7.2.45", "7.2.46", "7.2.47", "7.2.50", "7.2.53"]
requires:
  - matched-filtering-optimality
used_by:
  - hierarchical-population-inference
checks:
  - scripts/check_inference.py
---

## Purpose

Every parameter this repository computes, a chirp mass, a spin, a remnant mass, is
reported with an uncertainty that comes from this machinery. This file records where
those uncertainties come from, what they scale with, and the one systematic mistake
that makes them look smaller than they are.

## From the likelihood to the posterior

With `n = d - h(theta)` and the Gaussian likelihood of
`matched_filtering_optimality.md`, `EvdM` Eq. (7.2.36):

```
Lambda(d|theta) ~ exp[ -(d - h|d - h)/2 ]
                = exp[ (d|h) - (h|h)/2 - (d|d)/2 ]
```

**[verified]** by expanding the inner product bilinearly. The `(d|d)` term does not
depend on `theta`, so it is absorbed into the normalization, and Bayes' theorem gives
`EvdM` Eq. (7.2.37):

```
p(theta|d)  ~  p(theta) exp[ (d|h(theta)) - (h(theta)|h(theta))/2 ]
```

**The two surviving terms are exactly the two pieces of a matched filter**: `(d|h)`
is the filter output, `(h|h)/2` penalizes template power. **Detection and parameter
estimation are the same calculation read two ways**, one maximizing over a bank, the
other mapping the whole surface.

With flat priors the maximum of the posterior is the maximum-likelihood point, at
`(d_i h|d) - (d_i h|h) = 0`, `EvdM` Eq. (7.2.39).

## The Fisher matrix

Expanding about the maximum, where the first derivative vanishes by construction,
gives a Gaussian, `EvdM` Eqs. (7.2.44)-(7.2.47):

```
p(theta|d) ~ exp[ -Gamma_ij dtheta^i dtheta^j / 2 ]
Gamma_ij = (d_i d_j h | h - d) + (d_i h | d_j h)  ~  (d_i h | d_j h)
C = Gamma^-1 = <dtheta_i dtheta_j>          sigma_i^2 = (Gamma^-1)_ii
```

The dropped term is proportional to the noise realization `h - d`, so **the
approximation is the high-signal-to-noise limit**, not an expansion in anything
physical.

## Two results worth separating

**Errors fall as `1/rho`.** Since `h` appears twice, `Gamma ~ rho^2`, so
`C ~ rho^-2` and `sigma ~ 1/rho` **[verified]** across an order of magnitude in
signal-to-noise. `EvdM`'s toy model `htilde = A e^(i phi)` makes it explicit:

```
Gamma = rho^2 [[1, 0], [0, 1]]        =>      sigma_(ln A) = sigma_phi = 1/rho
```

**[verified]**, including `Gamma_12 = (h|ih) = 0`: amplitude and phase are exactly
uncorrelated because the inner product takes a real part and `Int |htilde|^2/S_n` is
real. **A fractional amplitude error and a phase error in radians are the same
number**, which is why a signal-to-noise of 8 gives roughly 12% distance precision
before inclination degeneracies are included.

**Correlations always inflate errors, never shrink them.** For any Fisher matrix,

```
( Gamma^-1 )_ii  >=  1 / Gamma_ii
```

**[verified]** symbolically for the two-parameter case and numerically for larger
ones, with **equality if and only if the parameter is uncorrelated with all others.**

**This is the most common quantitative error in the subject.** `1/sqrt(Gamma_ii)` is
the error you would have if every other parameter were known exactly, the
**conditional** error; `sqrt((Gamma^-1)_ii)` is the error when the others are
unknown and must be marginalized over. They can differ by an order of magnitude for
strongly correlated pairs, and it is always the marginalized one that is quoted as a
measurement.

## What a corner plot is

The posterior lives in a high-dimensional space and is displayed as all
two-dimensional marginals plus the one-dimensional ones. **Every panel of a corner
plot is an integral, not a slice.** A narrow one-dimensional marginal can hide a long
thin degeneracy in a pair, and a slice through the same point would look far tighter
than the marginal does.

## Assumptions and domain of validity

1. **High signal-to-noise.** The Fisher matrix is the leading term of an expansion;
   at `rho ~ 10` it is known to misestimate real posteriors.
2. **Flat priors over the relevant range.** With informative priors the posterior is
   not the likelihood, and the Fisher matrix does not describe it.
3. **A unimodal posterior.** Multimodality, which is common for sky position and for
   spin, is invisible to a quadratic expansion.
4. **The model is correct.** A Fisher matrix quantifies statistical error only;
   waveform systematics are not in it, and
   `skills/knowledge/03_waveform_modelling/waveform_accuracy_requirements.md` is where those
   live.
5. **`Gamma` must be invertible.** A degenerate direction makes it singular, and
   numerically it is often near-singular, so the inversion is delicate.
6. **Stationary Gaussian noise**, inherited from `matched_filtering_optimality.md`.

## Failure modes

1. **Quoting `1/sqrt(Gamma_ii)` as the measurement error.** That is the conditional
   error and it is always an underestimate.
2. **Trusting a Fisher forecast at moderate signal-to-noise.** It is a high-`rho`
   result, and it is routinely optimistic.
3. **Inverting a near-singular Fisher matrix without checking its condition number.**
   The large errors it reports may be numerical.
4. **Reading a corner plot panel as a slice.** Each is a marginal.
5. **Assuming higher `rho` improves every parameter equally.** It scales the whole
   matrix, but degeneracies are unaffected: a perfectly degenerate direction stays
   unmeasured at any signal-to-noise.
6. **Forgetting that priors matter where the likelihood is flat.** For poorly
   measured parameters the posterior reports the prior.
7. **Treating the Fisher matrix as including waveform error.** It does not.

## Boundary of this source

`EvdM` gives Bayes' theorem, the likelihood, the Fisher matrix and one toy example,
and names `bilby` as the practical tool. It does not treat sampling algorithms,
nested sampling and evidence computation, model selection, the known failure modes of
Fisher forecasts, priors beyond flat ones, or the multi-detector network case.

## Source

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen. Sec. 7.2.2,
Eqs. (7.2.30)-(7.2.53). Version dated 3 March 2026.
