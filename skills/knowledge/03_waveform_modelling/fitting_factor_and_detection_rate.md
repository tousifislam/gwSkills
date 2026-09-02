---
id: fitting-factor-and-detection-rate
title: Fitting factor, range, and the cube law for detection rate
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: lisa-wg-2311.01300
source_equations: ["6"]
requires: [waveform-accuracy-requirements]
used_by:
  - eccentric-inspiral-matched-to-a-circular-merger
checks: scripts/check_accuracy_requirements.py
---

## Purpose

Quantify what an imperfect waveform model costs in detections, as opposed to what
it costs in parameter bias.

## Core equation

```
F = max over lambda of
      <h_true | h_model(lambda)>
      / sqrt( <h_true|h_true> <h_model(lambda)|h_model(lambda)> )   [LWG Eq. (6)]
```

The maximization runs over the model's **full parameter vector** `lambda`, not
only over time and phase. That is what separates the fitting factor from the match
of [[waveform-accuracy-requirements]]: a model may be a poor match at the true
parameters and still have a high fitting factor, because it recovers the signal at
*biased* parameters. **A high fitting factor is therefore compatible with a large
parameter bias, and often causes it.**

## The cube law

The fitting factor is the fractional loss in recovered SNR. So

```
range     scales as  F
volume    scales as  F^3
detection rate scales as F^3
```

for sources distributed uniformly through a spatially flat universe.
[`LWG` Sec. 3.2.1] **[verified]**

| `F` | SNR loss | Rate loss |
|---|---|---|
| 0.99 | 1% | **3.0%** |
| 0.97 | 3% | **8.7%** |
| 0.90 | 10% | **27.1%** |

**The rate penalty is roughly three times the SNR penalty**, which is the number
worth carrying: a model that looks acceptable at the 3 percent level in overlap is
losing nearly a tenth of the events.

## When it does not matter

`LWG` is careful here, and the caveat is the useful part. **Whether a poor fitting
factor costs anything depends on whether the source class is range limited.**

- **MBHBs in the higher-mass-seed scenario are so loud that even the earliest and
  furthest events are easily detectable.** For those, the fitting factor has
  little or no effect on the detection rate, and the cube law is irrelevant.
- **EMRIs, SOBHBs and Galactic binaries are range limited**, so for them the
  `F^3` penalty applies directly.

So the same model deficiency can be free for one source class and expensive for
another. The cube law is not a universal tax.

A secondary consequence: increasing the number of *unresolved* sources can
adversely affect searches for cosmological backgrounds, since unresolved sources
are confusion noise. [`LWG` Sec. 3.2.1]

## Two practical corrections

**Template bank discretization.** The expression above is the idealized continuous
case. A real search uses a discrete bank, so the **effective** fitting factor is
worse than `F` by the bank's spacing loss. Quoting a continuous fitting factor as
the search's performance is optimistic.

**Semi-coherent searches.** A fully coherent search of LISA data appears
infeasible. [`LWG` Sec. 3.1] Semi-coherent searches partition template and data
into short segments and maximize per segment, so **waveforms need only stay phase
coherent over a segment, not over the whole observation.** `LWG` quotes the
concrete result that templates with greater than 97 percent overlap accuracy over
`>~ 1e6 s` still detect more than 50 percent of the EMRIs that fully coherent,
precise templates would find. [`LWG` Sec. 3.2.1]

**That relaxes the accuracy requirement for detection by orders of magnitude
relative to the parameter-estimation requirement**, and the two must not be
conflated. Detection is cheap; unbiased inference is expensive.

## Assumptions and domain of validity

- The `F^3` law assumes a uniform source density in a spatially flat, non-expanding
  volume. At LISA's redshifts that is a rough approximation, and the true rate
  scaling is softer.
- The fitting factor assumes a single source, matched filtering, Gaussian noise.
- `1e6 s` is about 11.6 days, so the EMRI result is a statement about segment
  lengths of that order, not about the full multi-year observation.

## Failure modes

1. **Reading a high fitting factor as evidence of an accurate model.** It is
   maximized over parameters, so it hides bias by construction. Use the match at
   fixed parameters for accuracy, the fitting factor for detectability.
2. **Applying the `F^3` rate law to sources that are not range limited.** For the
   loudest MBHBs it is meaningless.
3. **Quoting a continuous-bank fitting factor as search performance.**
4. **Using the detection requirement as the parameter-estimation requirement.**
   Orders of magnitude apart.
5. **Assuming a fully coherent LISA search.** Current expectation is
   semi-coherent or stochastic.
6. **Forgetting that unresolved sources become noise** for other analyses.

## Boundary of this source

`LWG` does not set an admissible loss norm. It states explicitly that "an
appropriate norm for what degree of loss of sources is deemed admissible for
achieving LISA's science goals needs to be established." No such threshold should
be attributed to this paper.

## Source

LISA Consortium Waveform Working Group, arXiv:2311.01300**v3**, Sec. 3.2.1 and
Eq. (6). The fitting factor definition is attributed there to Apostolatos.
