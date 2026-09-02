---
id: rapid-inference
title: Amortised inference removes the waveform from the inner loop and puts the prior there instead
domain: data_analysis
version: 0.1.0
status: partially-addressed
maturity: active-research
origin_type: review
statement_strength: community-identified-opportunity
question: Can inference fast enough for electromagnetic follow-up and for the global fit be trusted, when its speed comes from having decided the prior before the data arrived?
requires: [neural-posterior-estimation-and-js-divergence, amortized-inference-and-the-training-prior, importance-sampling-and-the-sample-efficiency, real-time-inference-for-neutron-star-mergers, posterior-sampling-and-calibration, faster-high-accuracy-waveforms]
possible_routes: [importance sampling to restore exactness, conditioning on the noise realisation, retraining under prior shift, hybrid amortised proposals for classical samplers]
software: [bilby, cogwheel, pycbc]
sources: [arXiv:2412.15046, arXiv:2311.01300]
checks: scripts/check_rapid_inference.py
---

## Question

**Amortised inference is fast because the expensive part happened before the data existed.
What does that cost, and what makes it recoverable?**

## Why it matters

Two applications need it and they need different things. **Electromagnetic follow-up needs
a sky map in seconds**, before the kilonova fades
(`skills/knowledge/11_multimessenger/kilonova_timescales_and_the_opacity_split.md`).
**The global fit needs `3e10` waveform evaluations it cannot afford**
([[faster-high-accuracy-waveforms]]). The first is a latency problem and the second is a
throughput problem, and amortisation is the only technique that addresses both.

## The size of the gap

**The speedup is real and its location matters.** Classical sampling pays
`N_eval x t_waveform` per event. An amortised network pays that once, in training, and
then evaluates in milliseconds per event. **[verified]** For `1e6` evaluations at `0.1` s:

| | per event | for `100` events |
|---|---|---|
| Classical | `1.2` days | `3.2` months |
| Amortised, after training | `1` ms | `0.1` s |
| Amortised, including training | | `1.2` days amortised over all events |

**The crossover is one event.** Training costs what analysing a single event costs, so
amortisation pays from the second event onward, and by the hundredth it has bought three
orders of magnitude. This is why the technique is not optional for LISA.

**The cost is that the prior is baked in.** [[amortized-inference-and-the-training-prior]]
establishes it: the network learned `p(theta | d)` under the training prior, and using a
different prior at analysis time is not a reweighting the network knows about.
**A source outside the training distribution does not produce a wide posterior. It produces
a confident wrong one**, which is the failure mode that matters, because it is invisible.

**And there is a repair.** [[importance-sampling-and-the-sample-efficiency]] establishes
that reweighting network samples by the true likelihood restores exactness, at a cost set
by the sample efficiency, and **the efficiency is itself the diagnostic**: a network that
has drifted from the target produces a low efficiency, so the failure announces itself.
**That combination, a fast proposal plus an exact reweighting whose cost measures its own
trustworthiness, is the strongest structure in this domain**, and it generalises well
beyond machine learning.

## What is missing

1. **Sample efficiency at LISA parameter dimension.** The reweighting works at `15`
   parameters. Efficiency falls with dimension, and [[global-fit-problem]] has `2.4e5`.
   **Nobody has established where it stops being usable.**
2. **Amortisation over the noise.** [[conditioning-on-the-noise-and-the-analysis-settings]]
   handles a varying noise curve. LISA's noise includes the galactic foreground, which is
   itself part of the inference.
3. **Calibration evidence at high signal-to-noise ratio.** Networks are validated at
   current-generation loudness. [[waveform-systematics-at-high-snr]] says a `40 sigma` bias
   appears at `rho = 1000` from an error invisible at `rho = 25`, and **the same argument
   applies to network error, which is a model error like any other.**

Item 3 is the one to worry about. **Every published validation of a posterior network sits
below the signal-to-noise ratio at which the problem it is being proposed for begins.**

## Possible routes

- **Importance sampling as standard practice**, not as a check, so exactness is never
  claimed without it.
- **Condition on the noise**, including the foreground amplitude.
- **Retrain under prior shift**, cheap relative to sampling and rarely done.
- **Use the network as a proposal for a classical sampler**, which keeps exactness by
  construction and gives up amortisation's latency advantage while keeping its throughput
  advantage.

## How you would know you succeeded

Calibrated posteriors at `rho = 1000`, with sample efficiency reported, on sources drawn
from outside the training prior. All three clauses are load bearing and are usually
reported one at a time.

## Epistemic status

The machine-learning review and the LISA white paper both identify rapid inference as an
opportunity [**community-identified-opportunity**]. The prior dependence, the importance
sampling repair and the efficiency diagnostic are established in
`skills/knowledge/12_machine_learning/`. **The crossover-at-one-event argument, and the
observation that network error is subject to the same `rho`-linear bias growth as waveform
error and has never been tested there, are derived here.**

## Sources

Cuoco, E. *et al.* (2024). arXiv:2412.15046. **Open access.**

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. **Open access.** Sec. 5.
