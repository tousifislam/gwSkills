---
id: eccentric-precessing-binaries
title: Eccentricity and precession together are nine dimensions, and seven is already past the limit
domain: waveform_modelling
version: 0.1.0
status: open
maturity: established-open-problem
origin_type: white-paper
statement_strength: community-identified-opportunity
question: Can one waveform model carry both eccentricity and spin precession, when the parameter space is nine-dimensional and the largest catalogue ever built samples seven dimensions fewer than three points deep?
requires: [the-dimensionality-wall-in-surrogate-training, eccentric-surrogates-and-the-radial-phase, twisting-up-and-its-limits, eccentric-eob-and-generic-orbits, eccentric-phenom-models, quasi-keplerian-eccentricities, orbital-precession-and-the-carrier-phase]
possible_routes: [better parameterisation to reduce effective dimension, eccentric EOB with twisting, targeted simulations along the coupled directions, transfer between eccentric and precessing sectors]
software: [gwsurrogate, pyseobnr, teobresums, lalsuite, phenomxpy, pyEFPE]
sources: [arXiv:2311.01300, arXiv:2502.03929]
checks: scripts/check_eccentric_precessing.py
---

## Question

Is a jointly eccentric and precessing model reachable by any current technique, or does
the dimension count rule it out?

## Why it matters

Dynamically assembled binaries retain eccentricity and have isotropic spins, so the
systems most likely to be eccentric are the ones most likely to precess. Modelling the two
effects separately biases the inference of formation channel, which is what eccentricity
is measured for. The white paper puts MBHB eccentricity as high as `0.9` entering the LISA
band.

## The size of the gap

The intrinsic dimensions:

| Sector | parameters | `d` |
|---|---|---|
| Aligned spin, circular | `q, chi_1z, chi_2z` | `3` |
| Generic spin, circular | `q`, two spin vectors | `7` |
| Non-spinning, eccentric | `q, e, l` | `3` |
| Both | `q`, two spin vectors, `e`, anomaly `l` | `9` |

[[the-dimensionality-wall-in-surrogate-training]] establishes that `NRSur7dq4` samples its
`7` dimensions at `2.85` points per dimension, on `1528` simulations, the largest training
set ever assembled. Holding that density at `9` dimensions takes `2.85^9 = 12405`
simulations, `8.1` times the largest catalogue that has ever existed.

A density of `2.85` already forces `NRSur7dq4` to stop at mass ratio four and spin
magnitude `0.8`, so the target is `8.1` times the cost of the density that confines the
existing model.

The two extra dimensions are also the expensive kind. A quasi-circular simulation is
specified by its initial separation; an eccentric one must additionally place the binary at
a chosen anomaly, and eccentricity decays during the inspiral
([[eccentricity-evolution]]), so the eccentricity depends on when it is quoted.
[[eccentric-surrogates-and-the-radial-phase]] records what that costs in practice.

Checked in `scripts/check_eccentric_precessing.py`:
`check_the_seven_dimensional_density_is_the_starting_point`,
`check_adding_eccentricity_and_anomaly_makes_nine`,
`check_nine_dimensions_costs_eight_times_the_largest_catalogue`,
`check_the_density_being_extended_is_already_the_binding_one`.

## What is established

- [[twisting-up-and-its-limits]]: precession is handled by rotating an aligned-spin model
  into a precessing frame, and where that construction breaks.
- [[quasi-keplerian-eccentricities]]: there is more than one eccentricity, and they differ.
- [[eccentric-eob-and-generic-orbits]] and [[eccentric-phenom-models]]: the analytic
  families reach eccentric orbits, and are not calibrated jointly with precession.
- [[orbital-precession-and-the-carrier-phase]]: periastron advance, the timescale that
  collides with the spin-precession timescale below.

## Progress: a PN inspiral that is both, and what it does not settle

One of the three missing items below has moved. `pyEFPE` (Morras, Pratten and Schmidt,
arXiv:2502.03929, mapped at `skills/software/pyEFPE/`) is a frequency-domain
post-Newtonian model for the inspiral of binaries that are precessing and eccentric at
once, built on multiple scale analysis with analytic Fourier mode amplitudes and a
reported speedup of order `15` over the previous implementation.

`pyEFPE` is inspiral-only: the paper states it lacks higher-order PN corrections,
higher-order modes, mode asymmetries, tidal interactions and the merger-ringdown entirely.
It addresses item 3 below, whether the effects factorise, by not making the twisting-up
approximation at all, while leaving items 1 and 2 untouched.

The dimension counting is unaffected. `pyEFPE` is analytic, so it needs no training set
and pays no `2.85^9` cost, which is why it exists in this regime and a surrogate does not.
The `8.1x` figure above concerns NR-calibrated models; an analytic inspiral avoids it by
giving up the merger, the part that requires NR.

The result is an analytic precessing-eccentric inspiral plus a merger that nobody can yet
supply. The gap has narrowed to the merger and ringdown of a precessing eccentric binary,
still a nine-dimensional NR problem.

## What is missing

1. **Simulations that are both.** Essentially none exist. Everything above follows.
2. **A definition of eccentricity that survives precession.** Eccentricity is defined from
   the orbital plane's radial motion, and under precession the plane moves. The
   standardised eccentricity definitions were built for non-precessing binaries.
3. **A statement of whether the effects factorise.** Twisting up assumes precession is a
   rotation applied to a non-precessing waveform. Whether that survives eccentricity is
   not established, and there is reason to doubt it: periastron advance and spin
   precession are both orbital-timescale effects, so they can resonate rather than
   separate.

Item 3 is the cheapest and the most valuable. If the effects factorise, the problem is
much smaller than `9` dimensions; if they do not, that should be known before anyone
spends a catalogue (`check_a_factorising_model_would_not_pay_this` in
`scripts/check_eccentric_precessing.py`).

## Possible routes

- **Test factorisation first**, on a handful of simulations rather than a catalogue.
- **Reparameterise.** [[surrogates-and-the-numerical-relativity-error-floor]] records `50`
  times bought by reparameterisation with no new simulations. The dimension is a property
  of the coordinates chosen.
- **Eccentric EOB with twisting applied**, accepting an uncalibrated interaction.
- **Targeted simulations along the coupled directions only**, rather than filling `9`
  dimensions, the greedy strategy that made `NRSur7dq4` possible.

## How you would know you succeeded

A model with non-zero eccentricity and misaligned spins whose mismatch against a simulation
with both, at a mass ratio and eccentricity not used in its construction, is below `1e-3`.
The test is the out-of-sample clause.

## Epistemic status

The astrophysical eccentricity ranges and the identification of joint
eccentricity-precession modelling as an outstanding challenge are the white paper's
[community-identified-opportunity]. Derived here, not in the white paper: the
nine-dimensional count, the `12405` simulations and the `8.1` factor. The argument that
testing factorisation is the cheap decisive experiment is [agent-generated-hypothesis].

## Sources

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. Open access.
Sec. 2.1.2, Sec. 4.2.3.3, Sec. 4.6.5.
