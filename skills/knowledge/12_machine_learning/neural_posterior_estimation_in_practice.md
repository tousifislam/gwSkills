---
id: neural-posterior-estimation-in-practice
title: The speed is real and it is not the interesting part
layer: 12_machine_learning
version: 0.1.0
maturity: provisional
primary_source: Dax et al. (2021), arXiv:2106.12594; Green & Gair (2020), arXiv:2008.03312
source_equations: []
requires:
  - neural-posterior-estimation-and-js-divergence
  - amortized-inference-and-the-training-prior
used_by:
  - importance-sampling-and-the-sample-efficiency
  - equivariance-and-the-pose-of-the-data
checks:
  - scripts/check_dingo.py
---

## Purpose

[[neural-posterior-estimation-and-js-divergence]] and
[[amortized-inference-and-the-training-prior]] rest on a review that reports `DINGO`
second hand. The primary sources give exact numbers (`20 s` per event in 2021, `1 s` in
2024) and show that most quantities frozen at training were later turned into
conditioning variables.

## The lineage

| | Contribution |
|---|---|
| Green, Simpson & Gair (2020) | autoregressive flows, low-dimensional proof of concept |
| Green & Gair (2020) | complete parameter inference for GW150914 |
| Dax et al. (2021) | `DINGO`: eight GWTC-1 events, `O(day)` to `20 s` |
| Dax et al. (2022) | importance sampling, [[importance-sampling-and-the-sample-efficiency]] |
| Dax et al. (2021) | group equivariance, [[equivariance-and-the-pose-of-the-data]] |
| Wildberger et al. (2022) | noise-distribution shift, [[conditioning-on-the-noise-and-the-analysis-settings]] |
| Wildberger et al. (2023) | flow matching, `30 %` less training time |
| Dax et al. (2024) | `DINGO-BNS`, [[real-time-inference-for-neutron-star-mergers]] |
| Kofler et al. (2026) | `DINGO-T1`, flexible analysis settings |
| Leyde et al. (2026) | `DINGO-Pop`, [[end-to-end-population-inference]] |

After the 2021 paper the accuracy was already
"very close quantitative agreement with standard inference codes". Each later paper addresses a different objection:
verifiability, symmetry, noise drift, signal length, configuration flexibility, and the
level of the inference.

## What was frozen, and what was done about it

[[amortized-inference-and-the-training-prior]] lists what a trained network has baked in
and treats retraining as the only remedy. The primary sources turned most of those
entries into conditioning variables:

| Frozen at training | What was done |
|---|---|
| the noise power spectral density | conditioned on, from the 2021 paper onward |
| the parameter prior | conditioned on, "prior-conditioning" in `DINGO-BNS` |
| detector network and frequency range | conditioned on, `DINGO-T1` |
| arrival time and sky position | removed by symmetry, GNPE |
| the waveform model | still frozen |

A network conditioned on the power spectral density can be evaluated at any spectrum in
the distribution it was trained over, and that distribution is itself frozen
([[conditioning-on-the-noise-and-the-analysis-settings]]). The network's domain of
validity becomes a set of settings rather than a single one.

## The speed

```
nested sampling     O(day)                 baseline
DINGO (2021)        20 s per event         4300x
DINGO-BNS (2024)    1 s, all 17 parameters 86000x
```

The 2021 paper states that this "should enable real-time data analysis without
sacrificing accuracy". A posterior faster than a day is needed only within seconds, for
electromagnetic follow-up, and at scale, for population inference over large catalogues:
[[real-time-inference-for-neutron-star-mergers]] and
[[end-to-end-population-inference]]. For an ordinary archival analysis a day was never
the constraint.

Checked in `scripts/check_dingo.py`: `check_the_speed_ladder`.

## Training on the simulator

The 2021 paper says the network is trained on simulated data "including an estimate of
the detector-noise characteristics near the event", encoding signal and noise models
"within millions of neural-network parameters", and that this "enables inference for any
observed data consistent with the training distribution".

The last clause is the contract of [[amortized-inference-and-the-training-prior]]: the
network is exact inference under a simulator, the simulator is the model, and the network
reproduces whatever the simulator gets wrong.

## Inputs and output

Input: strain data, a power spectral density estimate, and whatever else the network is
conditioned on. Output: posterior samples in seconds, from an approximation whose error
has no internal bound; [[importance-sampling-and-the-sample-efficiency]] supplies one.

## Assumptions and domain of validity

Quasi-circular binary black holes for the core papers, with the waveform model fixed at
training. The `20 s` figure is per event on the hardware of 2021 and after training,
which is excluded. The eight-event and 42-event studies are the published validations;
they do not bound the error on an event unlike any in them.

## Conventions

`DINGO` for the family, `NPE` for neural posterior estimation, `SBI` for simulation-based
inference. Times are per event and exclude training. `DGG` denotes Dax, Green, Gair
et al.; `GG` Green & Gair.

## Failure modes

1. **Reading the speed as the contribution.** The accuracy was established in 2021; the six papers since address objections, not accuracy.
2. **Treating a conditioning variable as unconstrained.** The network is valid over the trained distribution of conditioning values, which is itself frozen.
3. **Excluding training cost from a comparison.** Amortization pays off above a break-even event count, which the core papers do not state.
4. **Assuming the waveform model is a conditioning variable.** It is fixed in all these papers; a different waveform is a different network.
5. **Using an archival analysis as the motivation.** A day was never the constraint there; the speed matters where seconds do.
6. **Reading "agreement with standard inference codes" as validation against truth.** Both share the same waveform and noise models, so agreement bounds the sampling, not the systematics.
7. **Citing the 2020 papers as `DINGO`.** They are the precursors; `DINGO` is the 2021 paper (see `references/sources.md`).

## Boundary of this source

These papers establish the method and its accuracy against standard samplers. None
tabulates which frozen quantities were later turned into conditioning variables; that
table is assembled here across the lineage. The papers do not treat training cost, the
break-even event count, or what to do when an event falls outside the training
distribution beyond the diagnostic of [[importance-sampling-and-the-sample-efficiency]].

## Source

Dax, M., Green, S. R., Gair, J., Macke, J. H., Buonanno, A. and Schölkopf, B. (2021).
"Real-Time Gravitational Wave Science with Neural Posterior Estimation."
arXiv:2106.12594. Open access.

Green, S. R. and Gair, J. (2020). "Complete parameter inference for GW150914 using deep
learning." arXiv:2008.03312. Open access.

Green, S. R., Simpson, C. and Gair, J. (2020). "Gravitational-wave parameter estimation
with autoregressive neural network flows." arXiv:2002.07656. Open access.
See `references/sources.md`.
