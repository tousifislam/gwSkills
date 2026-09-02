---
id: phenomenological-construction
title: Phenom solves no equation of motion, so calibration is not one ingredient among several
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Pratten et al. (2020), arXiv:2001.11412; García-Quirós et al. (2020), arXiv:2001.10914
source_equations: []
requires:
  - modelling-approach-domains
used_by:
  - stationary-phase-and-the-time-domain-families
  - multibanding-and-the-phase-curvature
  - ringdown-mode-mixing
checks:
  - scripts/check_phenom.py
---

## Purpose

[[modelling-approach-domains]] says that Phenom "does not attempt to solve the two-body
problem" and that calibration is the load-bearing word. **This layer has since developed
the effective-one-body side in six files and left the family that most LIGO-Virgo-KAGRA
analyses actually run undescribed.** This file is the construction, and the structural
consequence of not solving an equation of motion, which is not that Phenom is less
accurate but that its accuracy has a different shape.

## What a Phenom model is

A Phenom model writes the amplitude and phase of each spherical-harmonic mode as
**piecewise closed-form expressions**, in the frequency domain for the `X` family and in
the time domain for the `T` family. There is no differential equation and nothing is
integrated at evaluation time: the model is a formula whose coefficients are functions of
the binary parameters, fitted to hybrid waveforms.

The regions and what supplies each:

| Region | Where the functional form comes from |
|---|---|
| inspiral | post-Newtonian, extended by fitted pseudo-PN coefficients |
| intermediate | a fitted ansatz with no independent derivation |
| merger-ringdown | perturbation theory, a Lorentzian in the ringdown frequency |

The regions are joined by continuity conditions. **An `N`-region ansatz has `N-1`
boundaries, and imposing continuity of the phase and its first derivative consumes
`2(N-1)` free coefficients** **[verified]**. For the standard three-region split that is
four coefficients spent on smoothness before any physics is fitted, which is why the
ansatz in each region carries more free parameters than its physical content suggests.

## What follows from having no equation of motion

**Every other model in this layer has a limit in which it is exact and nothing is
fitted.** `SEOBNRv5`'s Hamiltonian reduces to the Kerr Hamiltonian in the test-mass limit
([[seobnrv5-construction]]); `TEOBResumS`'s resummations reduce to the post-Newtonian
series they were built from; a surrogate reduces to the numerical-relativity waveforms it
interpolates. **Phenom has no such limit.** Away from the calibration region it is a
polynomial ansatz evaluated at parameters where nothing constrained it.

That is the honest form of the warning in [[modelling-approach-domains]], and it cuts
both ways:

| | consequence |
|---|---|
| **inside** the calibration region | accuracy is bounded by the fit quality, which is measured and good |
| **outside** it | there is no physical content to degrade gracefully towards |

`IMRPhenomXAS`'s response to this is instructive: it extends the calibration to
**extreme mass ratios** by including Teukolsky waveforms, up to mass ratio `1000` in
`IMRPhenomXHM`. **The test-mass limit that EOB gets for free is something Phenom has to
buy with data.** Having bought it, the two families agree there; the difference is in
what happens at parameters nobody simulated.

## The compensating advantage

**Closed-form evaluation is the entire point.** A frequency-domain Phenom waveform is
evaluated pointwise with no ODE solve and no time-domain-to-frequency-domain transform,
which is why the family dominates parameter estimation. The speed is not a convenience:
[[multibanding-and-the-phase-curvature]] shows it is a further factor of tens on top,
and it is available only because the model is a formula.

**The subdominant modes are built by stretching the dominant one.** `LKF`'s `PhenomHM`,
the first higher-multipole Phenom model, rescales the `(2,2)` amplitude and phase using
post-Newtonian results for the inspiral and perturbation theory for the ringdown, with a
smooth transition, and **required no additional tuning to numerical relativity**. That is
a genuinely economical construction, and its accuracy is bounded by how well a single
mode's shape, stretched, resembles another's. `IMRPhenomXHM` replaces it with modes
calibrated individually against hybrids.

## Inputs and output

Input: masses, aligned spins, a reference frequency. Output: mode amplitudes and phases
as closed-form functions. **The frequency-domain models return `htilde(f)` directly**, so
there is no windowing or tapering choice and none of the associated artefacts, which is a
real difference from any time-domain model in this layer.

## Assumptions and domain of validity

Quasi-circular, and for the base models aligned-spin. Precession is added by rotation
([[twisting-up-and-its-limits]]), eccentricity by a separate construction
([[eccentric-phenom-models]]), and matter by a phase additive
([[tidal-phase-and-the-love-number]]). **Each of those is a bolt-on to the aligned-spin
quasi-circular core**, which is a structural fact about the family and the reason its
extensions can be developed and validated independently.

## Conventions

`X` denotes the frequency-domain `IMRPhenomX` family, `T` the time-domain `IMRPhenomT`
family. Mass ratio `q = m1/m2 >= 1`. `PHF` denotes Pratten, Husa, Estellés et al.
(`IMRPhenomXAS`); `GCH` García-Quirós, Colleoni, Husa et al. (`IMRPhenomXHM`); `LKF`
London, Khan, Fauchon-Jones et al. (`PhenomHM`).

## Failure modes

1. **Treating a Phenom accuracy figure as a property of the model rather than of the
   calibration set.** There is no physics underneath it to fall back on.
2. **Extrapolating in mass ratio or spin.** `IMRPhenomXAS` bought the extreme-mass-ratio
   limit with Teukolsky data precisely because the ansatz does not supply it.
3. **Assuming the intermediate region has physical content.** It is an interpolating
   ansatz between two regions that do.
4. **Reading `PhenomHM`'s higher modes as independently calibrated.** They are the
   `(2,2)` stretched, with no extra tuning; `IMRPhenomXHM`'s are not.
5. **Assuming C1 continuity at the region boundaries implies smoothness of observable
   quantities.** The phase is C1; the time-domain waveform's second derivative is not,
   and derived quantities that differentiate twice will show the joins.
6. **Comparing a Phenom unfaithfulness to an EOB one without the catalogue.** Same
   category error as everywhere else in this layer.
7. **Assuming the frequency-domain and time-domain families are the same model in two
   representations.** They are separately constructed and separately calibrated; see
   [[stationary-phase-and-the-time-domain-families]].

## Boundary of this source

`PHF` and `GCH` present the models and their calibration. **Neither states the structural
consequence of having no exact limit, and neither counts the coefficients consumed by
continuity**; both are set out here. These papers cover the non-precessing quasi-circular
dominant and subdominant modes; everything else in the family is a separate paper and a
separate file. None of them treats the systematic-error implications of extrapolation,
which is [[waveform-accuracy-requirements]].

## Source

Pratten, G., Husa, S., García-Quirós, C., Colleoni, M., Ramos-Buades, A., Estellés, H.
and Jaume, R. (2020). "Setting the cornerstone for the IMRPhenomX family of models."
arXiv:2001.11412v1. **Open access.**

García-Quirós, C., Colleoni, M., Husa, S., Estellés, H., Pratten, G., Ramos-Buades, A.,
Mateu-Lucena, M. and Jaume, R. (2020). "IMRPhenomXHM: A multi-mode frequency-domain
model." arXiv:2001.10914v2. **Open access.**

London, L., Khan, S., Fauchon-Jones, E., García, C., Hannam, M., Husa, S.,
Jiménez-Forteza, X., Kalaghatgi, C., Ohme, F. and Pannarale, F. (2018). "First
higher-multipole model of gravitational waves from spinning and coalescing black-hole
binaries." arXiv:1708.00404. **Open access.** See `references/sources.md`.
