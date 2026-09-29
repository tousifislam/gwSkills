---
id: lisa-analysis-regime
title: Why LISA analysis is not ground-based analysis
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: lisa-wg-2311.01300
source_equations: ["5"]
requires: [waveform-accuracy-requirements]
used_by: [modelling-approach-domains]
checks: null
---

## Purpose

Waveform requirements for LISA cannot be obtained by scaling ground-based practice: the
data are signal dominated, the parameter space is too large for a template grid, and
inference is a joint fit.

## The likelihood is the same

```
p(d|theta) = 1 / sqrt(det(2 pi C)) exp( -(1/2) r^dagger C^-1 r )   [LWG Eq. (5)]
```

with `r = d - SUM_i h_i` the residual after subtracting the discrete signals,
and `C_ij ~ <n_i|n_j>` the noise covariance. [`LWG` Sec. 3.1]

A stochastic background enters the data model as a noise term, modifying `C` with
covariances that distinguish it from instrument noise. It is inferred by changing the
noise model, not by subtracting a waveform.

The likelihood does not prescribe a data representation; the aim is a representation that
makes `C^-1` as sparse as possible. Under stationary noise the discrete Fourier transform
diagonalizes `C`, which is why gravitational-wave analysis is done in the frequency
domain.

For LISA that assumption is, in `LWG`'s words, "dubious at best", because the signals are
long-duration. Analysis may therefore move to time-frequency methods, short Fourier
transforms or discrete wavelet transforms. The likelihood is unchanged; the basis is not.
A frequency-domain mismatch inherits the stationarity assumption.

## Difference 1: signal dominated, not data mining

| | Ground-based today | LISA |
|---|---|---|
| Signal density | sparse; `O(10 s)` in band, a few per week | tens of thousands of continuous Galactic sources |
| Noise floor | instrument dominated | Galactic sources overpower instrument noise below about 3 mHz |
| Loud events | rare, moderate SNR | several MBHB mergers in band for weeks to months at very high SNR |
| Problem shape | sift a large volume of noise for rare weak signals | disentangle many simultaneous signals |

[`LWG` Sec. 3.1]

The two primary LISA challenges are source confusion and model accuracy. Accuracy matters
for two reasons: the number of waveform cycles over which a model must stay phase
coherent, and the need to subtract very high SNR sources well enough not to contaminate
lower-amplitude ones. The second is the contamination channel of
[[waveform-accuracy-requirements]], absent when the instrument is noise dominated.

## Difference 2: the parameter space is too large for a grid

Ground-based searches for compact mergers span component masses of order
`1` to `100` solar masses, small enough for precomputed template bank grids.

The LISA comparable-mass parameter space spans `O(1e3)` to `O(1e8)` solar masses,
several orders of magnitude larger, which

- eliminates grid-based template banks, and
- widens the range of mass ratios the analysis must handle.

[`LWG` Sec. 3.1] The most successful prototype analyses instead use stochastic
sampling, still using template waveforms but concentrating waveform evaluations
in high-probability regions of parameter space. Waveform speed therefore becomes a
first-class requirement, the subject of `LWG` Sec. 5.

## Difference 3: inference is a joint fit

LISA parameter inference nominally involves a joint multi-source fit for all sources in
the data, the global fit. [`LWG` Sec. 3.2.2] The accuracy criteria of
[[waveform-accuracy-requirements]] approximate this as independent per-source
inference, resolving each source against detector noise plus the confusion noise of
everything else. The approximation is made for tractability and acknowledged as such, so
requirements derived from it inherit its limits.

## Failure modes

1. **Scaling ground-based accuracy practice to LISA.** Each of the three differences
   breaks the analogy in a different place.
2. **Treating a stochastic background as a signal to be subtracted.** It is a
   modification of `C`.
3. **Assuming frequency-domain analysis is automatic.** It follows from
   stationarity, which LISA's long signals undermine.
4. **Assuming a template-bank grid.** The mass range forbids it.
5. **Ignoring waveform evaluation cost.** With stochastic sampling, speed is a
   requirement.
6. **Reading per-source requirements as if the global fit were solved
   independently.** Independence is a simplifying assumption.
7. **Assuming the instrument noise floor sets sensitivity below 3 mHz.** Galactic
   confusion does.

## Boundary of this source

`LWG` describes the regime and the prototype approaches. It does not specify the
global-fit algorithm, the noise model, or the LISA response and time-delay
interferometry, which are separate documents. No knowledge file covers detector response
for a space-based instrument; `skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md`
is the long-wavelength, ground-based case.

## Source

LISA Consortium Waveform Working Group, arXiv:2311.01300v3, Sec. 3.1 and
Eq. (5), with the joint-fit framing from Sec. 3.2.2.
