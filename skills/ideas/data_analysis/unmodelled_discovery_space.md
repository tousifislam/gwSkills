---
id: unmodelled-discovery-space
title: Every other file in this tree assumes a template exists, and without one the reachable volume is four orders of magnitude smaller
domain: data_analysis
version: 0.1.0
status: open
maturity: established-open-problem
origin_type: white-paper
statement_strength: community-identified-opportunity
question: How much of the millihertz band is searchable without a waveform model, and what is the sensitivity cost of not having one?
requires: [matched-filtering-optimality, search-pipeline-architecture, detection-thresholds-and-coincidence, burst-sources-and-the-energy-distance-wall, stochastic-background-detection, global-fit-problem, lisa-analysis-regime]
possible_routes: [excess power and time-frequency searches, wavelet-domain residual analysis, anomaly detection on the global-fit residual, parameterised families broad enough to catch the unexpected]
software: [pycbc, bilby, cogwheel]
sources: [arXiv:1904.01438, arXiv:1907.06482]
checks: scripts/check_discovery_space.py
---

## Question

**Opening a band has historically produced sources nobody predicted. What is the
sensitivity to a source with no template?**

## Why it matters

**This file exists because of a property of the other thirty-two.** Every one of them
assumes a waveform model: the accuracy gap is about how good the model is, the global fit
is about fitting many models at once, the tests of general relativity are about a residual
against a model. **None of them covers the case where there is no model**, and that case
is where the history of astronomy says the discoveries are.

## The size of the gap

**Matched filtering is optimal, and that is the problem.**
[[matched-filtering-optimality]] establishes that the optimal filter is the signal itself,
which is exactly what an unknown source does not provide. The fallback is an excess-power
or time-frequency search, which looks for power in a pixel without asking what shape it
has, and pays for the freedom.

The penalty is set by the number of independent pixels searched. A threshold that
controls the false alarm rate over `N` pixels scales as `N^(1/4)` in signal-to-noise
ratio. For a four-year observation across a `10` mHz band: **[verified]**

```
N  =  T x B  =  1.26e8 s  x  1e-2 Hz  =  1.26e6 pixels

SNR penalty     N^(1/4)  =  33.5
distance reach           =  1/33.5
volume reach    N^(3/4)  =  3.8e4   times smaller
```

**An unmodelled source must be `33` times louder to be seen, so the searchable volume is
smaller by a factor of `3.8e4`** **[verified]**. That is the price of not knowing what you
are looking for, and it is the number this file exists to put on the discovery-potential
argument, which the white papers make qualitatively.

**The penalty is weak in the exponent and brutal in the volume**, which is worth stating
carefully because both halves matter. Searching ten times more pixels costs only `1.8` in
signal-to-noise ratio, so broadening a search is cheap. But the starting deficit against a
matched filter is already `33`, and volume goes as the cube.

## The part that is specific to a signal-dominated instrument

[[lisa-analysis-regime]] establishes that LISA is signal dominated rather than noise
dominated. **So an unmodelled search there is not looking for excess power over
instrument noise. It is looking for excess power over the residual of a global fit**, and
[[global-fit-problem]] establishes that the residual is not a solved object: its dimension
is unknown and its convergence has no accepted diagnostic.

**That inverts the usual order of work.** In a noise-dominated instrument the unmodelled
search is the simplest analysis, needing no templates. Here it is downstream of the
hardest one, because a discovery is a feature in a residual and the residual is an output
of the global fit. **A source with no template can only be found after everything with a
template has been subtracted correctly.**

## What is missing

1. **A time-frequency or wavelet search designed for this regime.**
   [[lisa-analysis-regime]] already records that the stationarity assumption behind
   frequency-domain analysis is dubious for LISA and that wavelet methods may be needed;
   the unmodelled search is where that matters most, because a transient of unknown shape
   is exactly what a stationary basis represents worst.
2. **A statement of what a null result excludes.** An unmodelled search that finds nothing
   constrains a region of signal space that is hard to describe, so the result is rarely
   quoted in a form another analysis can use.
3. **Anomaly detection on the residual, with a false-alarm rate.** Machine-learning
   methods are the obvious candidate and
   `skills/knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md`
   carries the warning: a converged classifier reproduces the likelihood ratio and
   therefore the matched filter, so **a network trained on simulated signals inherits the
   template assumption it was supposed to escape.** An anomaly detector must be trained on
   the noise, not on the signals.

Item 3 is the one where the framing usually goes wrong, and this repository already has
the result that shows why.

## Possible routes

| Route | What it must overcome |
|---|---|
| Excess power, time-frequency | The `33` times penalty, which is structural |
| Wavelet-domain residuals | Needs the global fit first |
| Anomaly detection on noise | Must not be trained on templates, or it is a matched filter |
| Very broad parameterised families | Cheap in pixels, and only catches what the family spans |

## How you would know you succeeded

An unmodelled search on realistic simulated data containing an injected signal drawn from
outside every family in the analysis, recovered with a stated false-alarm rate, in the
presence of a full source population rather than in instrument noise alone.

## Epistemic status

The discovery-potential argument, that opening a band historically reveals unanticipated
sources and that the millihertz discovery space is large, is the white papers'
[**community-identified-opportunity**]. **The `N^(1/4)` penalty applied to a four-year
millihertz observation, the resulting `33` in signal-to-noise ratio and `3.8e4` in volume,
the observation that an unmodelled search here is downstream of the global fit rather than
independent of it, and the point that a classifier trained on templates cannot escape the
template assumption are derived here.** The `N^(1/4)` scaling is the standard
threshold behaviour for an incoherent search over independent pixels; a coherent search
over a restricted family does better, by an amount that depends on the family.

## Sources

Cornish, N. J., Berti, E., Holley-Bockelmann, K., Larson, S., McWilliams, S. *et al.*
(2019). *The Discovery Potential of Space-Based Gravitational Wave Astronomy*.
arXiv:1904.01438. **Open access.**

Baker, J., Bellovary, J., Bender, P. L., Berti, E., Caldwell, R. *et al.* (2019).
*The Laser Interferometer Space Antenna: Unveiling the Millihertz Gravitational Wave Sky*.
arXiv:1907.06482. **Open access.**
