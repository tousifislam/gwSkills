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

Explain why waveform requirements for LISA cannot be inferred by scaling
ground-based practice. Three structural differences do the work, and each one
breaks a method that works today.

## The likelihood is the same

```
p(d|theta) = 1 / sqrt(det(2 pi C)) exp( -(1/2) r^dagger C^-1 r )   [LWG Eq. (5)]
```

with `r = d - SUM_i h_i` the residual after subtracting the **discrete** signals,
and `C_ij ~ <n_i|n_j>` the noise covariance. [`LWG` Sec. 3.1]

Two things follow that are easy to miss.

**A stochastic background is not a discrete signal.** It enters the data model as a
**noise** term, modifying `C` with covariances that distinguish it from instrument
noise. It is inferred by changing the noise model, not by subtracting a waveform.

**The likelihood does not prescribe a data representation.** The aim is to choose a
representation that makes `C^-1` as sparse as possible. Under **stationary** noise
the discrete Fourier transform diagonalizes `C`, which is the entire reason
gravitational-wave analysis is done in the frequency domain.

**For LISA that assumption is, in `LWG`'s words, "dubious at best"**, because the
signals are long-duration. Analysis may therefore move to time-frequency methods,
short Fourier transforms or discrete wavelet transforms. The likelihood is
unchanged; the basis is not. **A frequency-domain mismatch inherits the
stationarity assumption**, which is worth knowing before quoting one.

## Difference 1: signal dominated, not data mining

| | Ground-based today | LISA |
|---|---|---|
| Signal density | sparse; `O(10 s)` in band, a few per week | tens of thousands of continuous Galactic sources |
| Noise floor | instrument dominated | **Galactic sources overpower instrument noise below about 3 mHz** |
| Loud events | rare, moderate SNR | several MBHB mergers in band for weeks to months at very high SNR |
| Problem shape | sift a large volume of noise for rare weak signals | disentangle many simultaneous signals |

[`LWG` Sec. 3.1]

So the two primary LISA challenges are **source confusion**, and **model accuracy**
for two distinct reasons: the number of waveform cycles over which a model must
stay phase coherent, and the need to subtract very high SNR sources well enough
not to contaminate lower-amplitude ones. The second is the contamination channel of
[[waveform-accuracy-requirements]] and it simply does not arise when the
instrument is noise dominated.

## Difference 2: the parameter space is too large for a grid

Ground-based searches for compact mergers span component masses of order
`1` to `100` solar masses, which is small enough that **precomputed template bank
grids** work.

The LISA comparable-mass parameter space spans `O(1e3)` to `O(1e8)` solar masses,
several orders of magnitude larger, which

- **eliminates grid-based template banks**, and
- widens the range of mass ratios the analysis must handle.

[`LWG` Sec. 3.1] The most successful prototype analyses instead use **stochastic
sampling**, still using template waveforms but concentrating waveform evaluations
in high-probability regions of parameter space. That is why waveform **speed**
becomes a first-class requirement rather than an implementation detail, and it is
the subject of `LWG` Sec. 5.

## Difference 3: inference is a joint fit

LISA parameter inference nominally involves a **joint multi-source fit** for all
sources in the data, the global fit. [`LWG` Sec. 3.2.2] The accuracy criteria of
[[waveform-accuracy-requirements]] approximate this as independent per-source
inference, resolving each source against detector noise plus the confusion noise of
everything else. **That approximation is made for tractability and is acknowledged
as an approximation**, so requirements derived from it inherit its limits.

## Failure modes

1. **Scaling ground-based accuracy practice to LISA.** All three differences above
   break the analogy in a different place.
2. **Treating a stochastic background as a signal to be subtracted.** It is a
   modification of `C`.
3. **Assuming frequency-domain analysis is automatic.** It follows from
   stationarity, which LISA's long signals undermine.
4. **Assuming a template-bank grid.** The mass range forbids it.
5. **Ignoring waveform evaluation cost.** With stochastic sampling, speed is a
   requirement, not an optimization.
6. **Reading per-source requirements as if the global fit were solved
   independently.** It is not; that is a simplifying assumption.
7. **Assuming the instrument noise floor sets sensitivity below 3 mHz.** Galactic
   confusion does.

## Boundary of this source

`LWG` describes the regime and the prototype approaches. It does not specify the
global-fit algorithm, the noise model, or the LISA response and time-delay
interferometry, which are separate documents. Detector response for a
space-based instrument is layer 06; `skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md` in this repository is
explicitly the long-wavelength, ground-based case.

## Source

LISA Consortium Waveform Working Group, arXiv:2311.01300**v3**, Sec. 3.1 and
Eq. (5), with the joint-fit framing from Sec. 3.2.2.
