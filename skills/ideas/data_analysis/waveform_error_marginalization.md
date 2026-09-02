---
id: waveform-error-marginalization
title: Marginalising over waveform error costs exactly the signal-to-noise ratio that made the source worth analysing
domain: data_analysis
version: 0.1.0
status: open
maturity: emerging
origin_type: agent-derived
statement_strength: agent-generated-hypothesis
question: If model error is marginalised rather than removed, how much measurement precision is lost, and is what remains better than the model error it replaced?
requires: [bayesian-parameter-estimation-and-the-fisher-matrix, waveform-systematics-at-high-snr, lisa-waveform-accuracy-gap, waveform-accuracy-requirements, posterior-sampling-and-calibration]
possible_routes: [Gaussian process model discrepancy, marginalising over a basis of model differences, hierarchical modelling of the discrepancy across events, calibration-style frequency-dependent error terms]
software: [bilby, cogwheel, gwsurrogate]
sources: [arXiv:2311.01300]
checks: scripts/check_marginalization.py
---

## Question

**Marginalising over model error removes the bias. What does it cost, and is the trade
worth taking?**

## Why it matters

[[lisa-waveform-accuracy-gap]] establishes that closing the accuracy gap by modelling
means a factor of `1000` in mismatch, and that no factor of that gap is physics.
**Marginalisation is the obvious alternative and it is routinely proposed without its
price being stated.** This file states the price.

## The size of the gap

**The result is unwelcome and it is three lines.** Let a model have a systematic bias
`b` in some parameter, and let the statistical width be `sigma`. Marginalising over a
discrepancy term wide enough to cover `b` adds it in quadrature:

```
sigma_eff  =  sqrt( sigma^2  +  b^2 )
```

so the fractional loss of precision is governed entirely by the ratio `b/sigma`, which
[[waveform-systematics-at-high-snr]] establishes grows **linearly with the
signal-to-noise ratio**. Therefore **[verified]**

| `rho` | `b/sigma` | `sigma_eff / sigma` | effective `rho` |
|---|---|---|---|
| `25` | `1.0` | `1.41` | `17.7` |
| `100` | `4.0` | `4.12` | `24.3` |
| **`1000`** | **`40`** | **`40.0`** | **`25.0`** |

**Read the last column.** Marginalising over a model error that is `1 sigma` at
`rho = 25` leaves a LISA source at `rho = 1000` measuring parameters as well as a source
at `rho = 25`. **In the loud limit the effective signal-to-noise ratio converges to the
signal-to-noise ratio at which the model was adequate**, and it does so exactly:
`sigma_eff -> b`, which is a constant, so the precision stops improving with loudness
altogether. **[verified]** at `rho = 1e5`, where the effective ratio is still `25.0`.

**That is the honest statement of the trade.** Marginalisation converts a wrong answer
into an imprecise one, and the imprecision it leaves is not a small tax. It gives back
the entire measurement advantage of the louder detector.

## What follows, and it is not that marginalisation is useless

Three things.

1. **A wrong answer and an imprecise answer are not equally bad.** A `40 sigma` bias is
   an incorrect measurement presented with confidence. The marginalised version is a
   correct measurement with a `rho = 25` error bar. **For any test of general relativity
   the second is strictly better**, because the failure mode of the first is a false
   detection of new physics.
2. **The ceiling is set by `b`, so partial modelling still pays.** `sigma_eff -> b` means
   every factor by which the model improves is a factor on the final error bar, in the
   loud limit, one for one. **Modelling and marginalisation are complements**: improving
   the model by `10` improves the marginalised result by `10`, which is not true of the
   unmarginalised one, where improving the model by `10` merely moves a bias.
3. **The parameters that are not degenerate with the error keep their precision.** The
   table above is the worst case, in which the discrepancy points along the parameter
   being measured. Only some do.

Point 2 is the useful one and it reverses the usual framing. **Marginalisation is not an
alternative to closing the accuracy gap. It is what makes closing it worth anything**,
because without it the improvement shows up as a smaller bias that nobody can see, and
with it the improvement shows up in the error bar.

## What is missing

1. **A discrepancy model.** The quadrature argument assumes the error's *size* is known.
   It is not. What is available is the difference between two model families, which
   bounds the error from below and, since families calibrated to the same simulations
   share their error, may bound it badly.
2. **A demonstration that the marginalised posterior is calibrated.** See
   [[posterior-sampling-and-calibration]]. A discrepancy term that is too narrow leaves
   the bias, and one that is too wide throws away more than the table above.
3. **The correlation structure across events.** A shared waveform family produces a
   *shared* error, so marginalising independently per event is wrong in the direction that
   matters: it lets the errors average down when they do not.

## Possible routes

- **A Gaussian process over the frequency-domain residual**, which is how detector
  calibration uncertainty is already handled and is the closest existing analogue.
- **Marginalise over a basis of model differences**, using the span of existing families
  as the discrepancy basis. Cheap, and it inherits the shared-error problem.
- **Hierarchical treatment across events**, which is the only formulation that can
  represent a common error correctly.

## How you would know you succeeded

Injections drawn from outside the model family, recovered at `rho = 1000`, with coverage
at the nominal level and an error bar smaller than `b`. Both halves are required: coverage
alone is achievable by making the discrepancy enormous.

## Epistemic status

**Everything quantitative in this file is derived here** [**agent-generated-hypothesis**].
The white paper identifies waveform systematics as a threat to parameter estimation and
does not propose or cost marginalisation. The quadrature addition assumes the discrepancy
is treated as an independent Gaussian aligned with the parameter, which is the worst case
and the simplest; a real discrepancy model with structure would do better, by an amount
nobody has computed.

## Sources

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. **Open access.**
Sec. 3.2.3, for the systematics problem this responds to.
