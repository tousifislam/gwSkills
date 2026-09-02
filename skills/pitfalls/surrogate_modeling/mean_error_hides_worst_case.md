---
id: mean-error-hides-worst-case
title: A median error is not an error bar, and the tail is where the model will be used
domain: surrogate_modeling
version: 0.1.0
severity: medium
tempting_inference: The model's median mismatch is 2e-5, therefore it meets a 1e-4 requirement.
requires: [surrogates-and-the-numerical-relativity-error-floor, the-dimensionality-wall-in-surrogate-training, waveform-accuracy-requirements]
software: [gwsurrogate, BHPTNRSurrogate]
sources: [derived]
checks: scripts/check_surrogate_pitfalls.py
---

## Tempting inference

```
premise      the median mismatch over the validation set is 2e-5
premise      the requirement is 1e-4
conclusion   therefore the model meets the requirement
                       ^ for the median source, which nobody observes
```

## Why it is wrong

A requirement applies to the source you actually analyse, and you do not get to choose a
typical one. **The relevant statistic is the tail**, and for a surrogate the tail is not a
random fluctuation: it is concentrated at the **edges of the training box** and in the
regions where the training points are sparsest, which are systematically the
astrophysically interesting corners such as high mass ratio and high spin.

## The demonstration

The same model quoted in [[surrogate-more-accurate-than-training-data]] reports a median
mismatch of `2e-5` and a maximum of `5e-4`. **The ratio is `25`** **[verified]**, and the
sign of the comparison against a `1e-4` requirement **reverses** between the two:

| statistic | value | against `1e-4` |
|---|---|---|
| median | `2e-5` | **passes**, by `5` |
| maximum | `5e-4` | **fails**, by `5` |

**One model, one validation set, one requirement, and the answer depends entirely on which
number is quoted.**

The dimensional argument says why the tail sits where it does.
[[the-dimensionality-wall-in-surrogate-training]] establishes `2.85` training points per
dimension in seven dimensions. **In that regime nearly every point is near a boundary**:
with only about three points along each axis, a randomly chosen validation point has a
high chance of lying outside the convex hull of its neighbours in at least one dimension,
so it is being extrapolated in that dimension while the summary statistic calls it
interpolation.

## Symptoms

- Only a median or mean quoted, with no maximum.
- A validation set drawn from the same distribution as the training set, which
  under-samples the corners exactly as the training did.
- Errors that correlate with distance from the centre of the parameter box.
- A model that performs worse in production than in validation, at parameters that were
  reported as covered.

## Correct practice

- **Quote the maximum, or a high quantile, alongside the median.** The median is a
  description of the model; the maximum is the number a user must plan against.
- Validate deliberately at the box boundaries and in the sparsest regions, not only at
  random points.
- Report the error as a function of position in the parameter space, so a user can check
  their own corner rather than trusting a scalar.
- State the box explicitly, since outside it the error is unbounded and unmeasured. See
  [[surrogate-more-accurate-than-training-data]] for the companion trap.

## Sources

Derived here, reproduced by `scripts/check_surrogate_pitfalls.py`.
