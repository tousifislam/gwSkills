---
id: waveform-systematics-as-parameter-bias
title: A model that is unbiased today is biased at forty sigma when the source gets louder
domain: parameter_estimation
version: 0.1.0
severity: high
tempting_inference: This waveform model produced unbiased parameters on current events, therefore it is safe for louder ones.
requires: [waveform-systematics-at-high-snr, bayesian-parameter-estimation-and-the-fisher-matrix, waveform-accuracy-requirements, high-snr-parameter-estimation]
software: [bilby, cogwheel, gwfast]
sources: [derived]
checks: scripts/check_pe_pitfalls.py
---

## Tempting inference

```
premise      injections at rho = 25 recover every parameter within its uncertainty
conclusion   therefore the model is adequate for the events we will analyse
                       ^ at the loudness that was tested
```

## Why it is wrong

**Systematic bias is a property of the model. Statistical uncertainty is a property of the
noise.** The first does not shrink when the source gets louder and the second does, going
as `1/rho`. So the bias measured in units of the error bar grows **linearly** with the
signal-to-noise ratio, and a model validated at one loudness is not validated at another.

## The demonstration

A model whose error is exactly at the threshold of visibility today, `1 sigma` at
`rho = 25`: **[verified]**

| `rho` | bias, in units of `sigma` |
|---|---|
| `25` | `1.0` |
| `100` | `4.0` |
| `1000` | **`40`** |

**Nothing about the model changed.** The error bar shrank and the bias stayed.

**Stacking makes it worse, not better.** Combining `N` events shrinks the statistical
error as `1/sqrt(N)` while a **common** model error, which is what a shared waveform
family produces, does not shrink at all. At `rho = 1000` and `N = 10` the bias is
**`126 sigma`** **[verified]**. This is the trap in population analyses specifically:
averaging over events is normally a defence, and here it is the opposite.

The crossover is `rho ~ (1 - M)^(-1/2)`, which is **`100`** for the numerical-relativity
mismatch floor of `1e-4` **[verified]**: above current typical detections, an order of
magnitude below what next-generation instruments will reach.

## Symptoms

- Model validation performed only at the loudness of existing events.
- Injection studies with the same waveform family used for recovery, which cannot see a
  shared error at all.
- Consistency between models taken as evidence of correctness, when both were calibrated
  to the same simulations and therefore share their error.
- A population result that sharpens with sample size and disagrees with a smaller,
  independent analysis.

## Correct practice

- **Inject with a model outside the recovery family**, and if none exists, say that the
  systematic is unbounded rather than absent.
- Scale the validation to the loudest event expected, not the typical one.
- For population inference, treat the waveform systematic as **correlated across events**
  and propagate it as such.
- Quote the crossover `rho` at which the model's own error equals the statistical
  uncertainty; it follows from the mismatch and takes one line.

## Related

[[waveform-systematics-at-high-snr]] carries the full argument and its consequences for
tests of general relativity. [[high-snr-parameter-estimation]] covers the separate,
non-physics failures that appear at the same loudness, including a numerical
reproducibility requirement of `5e-7`.

## Sources

Derived here, reproduced by `scripts/check_pe_pitfalls.py`.
