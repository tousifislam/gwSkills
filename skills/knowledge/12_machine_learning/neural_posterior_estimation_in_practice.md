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
[[amortized-inference-and-the-training-prior]] were built from a review that reports
`DINGO` second hand. **This file reads the primary sources**, which changes two things:
the numbers are exact rather than order-of-magnitude, and the design decisions that
produced them become visible.

## The lineage

| | Contribution |
|---|---|
| Green, Simpson & Gair (2020) | autoregressive flows, low-dimensional proof of concept |
| Green & Gair (2020) | complete parameter inference for GW150914 |
| **Dax et al. (2021)** | **`DINGO`**: eight GWTC-1 events, `O(day)` to **`20 s`** |
| Dax et al. (2022) | importance sampling, [[importance-sampling-and-the-sample-efficiency]] |
| Dax et al. (2021) | group equivariance, [[equivariance-and-the-pose-of-the-data]] |
| Wildberger et al. (2022) | noise-distribution shift, [[conditioning-on-the-noise-and-the-analysis-settings]] |
| Wildberger et al. (2023) | flow matching, `30 %` less training time |
| Dax et al. (2024) | **`DINGO-BNS`**, [[real-time-inference-for-neutron-star-mergers]] |
| Kofler et al. (2026) | **`DINGO-T1`**, flexible analysis settings |
| Leyde et al. (2026) | **`DINGO-Pop`**, [[end-to-end-population-inference]] |

**The sequence is not a sequence of accuracy improvements.** After the 2021 paper the
accuracy was already "very close quantitative agreement with standard inference codes".
Everything since addresses a different objection each time: verifiability, symmetry,
noise drift, signal length, configuration flexibility, and the level of the inference.

## What was frozen, and what was done about it

[[amortized-inference-and-the-training-prior]] lists what a trained network has baked in
and treats retraining as the only remedy. **The primary sources show that most of those
entries were subsequently turned into conditioning variables instead**, which is the
substantive engineering story of the family:

| Frozen at training | What was done |
|---|---|
| the noise power spectral density | **conditioned on**, from the 2021 paper onward |
| the parameter prior | **conditioned on**, "prior-conditioning" in `DINGO-BNS` |
| detector network and frequency range | **conditioned on**, `DINGO-T1` |
| arrival time and sky position | **removed by symmetry**, GNPE |
| the waveform model | still frozen |

**Conditioning is not the same as removing.** A network conditioned on the power
spectral density can be evaluated at any spectrum **in the distribution it was trained
over**, and that distribution is itself frozen, which is the problem
[[conditioning-on-the-noise-and-the-analysis-settings]] is about. But the practical
difference is large: the box the network is valid in becomes a set of settings rather
than a single one.

## The speed, stated so it means something

```
nested sampling     O(day)                 baseline
DINGO (2021)        20 s per event         4300x
DINGO-BNS (2024)    1 s, all 17 parameters 86000x
```

**[verified]** arithmetic. The 2021 paper is explicit that this "should enable real-time
data analysis without sacrificing accuracy", and real time is the point: nothing in
gravitational-wave astronomy needed a posterior faster than a day **except** the things
that need it within seconds, which are electromagnetic follow-up and, now, population
inference over large catalogues.

**So the speed is not a convenience, it is a change of what is possible**, and the two
files it enables are [[real-time-inference-for-neutron-star-mergers]] and
[[end-to-end-population-inference]]. For an ordinary archival analysis a day was never
the constraint.

## The thing that makes it work at all

The 2021 paper says the network is trained on simulated data "including an estimate of
the detector-noise characteristics near the event", encoding signal and noise models
"within millions of neural-network parameters", and that this "enables inference for any
observed data consistent with the training distribution".

**That last clause is the whole contract**, and it is the same one
[[amortized-inference-and-the-training-prior]] states: the network is exact inference
under a simulator, and the simulator is the model. Everything the simulator gets wrong
the network reproduces faithfully.

## Inputs and output

Input: strain data, a power spectral density estimate, and whatever else the network is
conditioned on. Output: posterior samples in seconds. **The output is a sample from an
approximation whose error is not bounded by anything internal**, which is why
[[importance-sampling-and-the-sample-efficiency]] exists.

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

1. **Reading the speed as the contribution.** The accuracy was established in 2021; the
   six papers since address objections, not accuracy.
2. **Treating a conditioning variable as unconstrained.** The network is valid over the
   distribution of conditioning values it was trained on, which is itself frozen.
3. **Excluding training cost from a comparison.** Amortization pays off above a
   break-even event count, and the core papers do not state it.
4. **Assuming the waveform model is a conditioning variable.** It is not, in any of these
   papers. A different waveform is a different network.
5. **Using an archival analysis as the motivation.** A day was never the constraint
   there; the speed matters where seconds do.
6. **Reading "agreement with standard inference codes" as validation against truth.**
   Both share the same waveform and noise models, so agreement bounds the sampling, not
   the systematics.
7. **Citing the 2020 papers as `DINGO`.** They are the precursors; `DINGO` is the 2021
   paper. See `references/sources.md`.

## Boundary of this source

These papers establish the method and its accuracy against standard samplers. **None of
them tabulates which frozen quantities were later turned into conditioning variables,
which is the shape of the whole programme**; that table is assembled here across the
lineage. The papers do not treat training cost, the break-even event count, or what a
user should do when an event falls outside the training distribution beyond the
diagnostic of [[importance-sampling-and-the-sample-efficiency]].

## Source

Dax, M., Green, S. R., Gair, J., Macke, J. H., Buonanno, A. and Schölkopf, B. (2021).
"Real-Time Gravitational Wave Science with Neural Posterior Estimation."
arXiv:2106.12594. **Open access.**

Green, S. R. and Gair, J. (2020). "Complete parameter inference for GW150914 using deep
learning." arXiv:2008.03312. **Open access.**

Green, S. R., Simpson, C. and Gair, J. (2020). "Gravitational-wave parameter estimation
with autoregressive neural network flows." arXiv:2002.07656. **Open access.**
See `references/sources.md`.
