---
id: surrogate-more-accurate-than-training-data
title: Beating your training data is not being more accurate than it
domain: surrogate_modeling
version: 0.1.0
severity: high
tempting_inference: The surrogate reproduces its training waveforms to 2e-5 while the simulations carry 1e-4 error, therefore the surrogate is more accurate than the simulations.
requires: [surrogates-and-the-numerical-relativity-error-floor, catalogue-error-budgets, the-dimensionality-wall-in-surrogate-training, reduced-basis-and-the-greedy-algorithm]
software: [gwsurrogate, BHPTNRSurrogate, sxs]
sources: [derived]
checks: scripts/check_surrogate_pitfalls.py
---

## Tempting inference

```
premise      the surrogate reproduces its training set to a mismatch of 2e-5
premise      the training simulations have a truncation error of about 1e-4
conclusion   therefore the surrogate is five times more accurate than the simulations
                       ^ it reproduces them five times more closely than their own error
```

**Reproducing a number closely and being closer to the truth than that number are
different statements.** The surrogate is fitting the simulations, errors included.

## Why it is wrong

A surrogate's quoted error is a **representation** error: how well the construction
reproduces the waveforms it was built from. The simulations' error is an error **against
the true solution**, which nobody has. The two are measured against different references,
so their ratio has no interpretation.

If anything, a surrogate that reproduces its training set far below the training set's own
error is **fitting the simulation error**, which is a reason for concern rather than
celebration: the interpolant is spending its flexibility on noise that will not repeat at
a new parameter point.

## The demonstration

The numbers are the field's own. Against the SXS truncation mismatch of `1e-4` from
[[catalogue-error-budgets]], the newest eccentric surrogate reports a **median** of `2e-5`
and a **maximum** of `5e-4`: it **straddles** the floor **[verified]**, sitting `5` times
below it typically and `5` times above it at worst.

**The straddling is the tell.** A model genuinely more accurate than its training data
would be below the floor everywhere, not on both sides of it. What the spread actually
shows is that the construction has reached the point where **the simulations, not the
interpolation, set the error**, which is the correct and much weaker claim.

And the total error is not the quoted one. It is at least

```
error_total  >=  error_representation  +  error_training_data
```

so **it cannot fall below `1e-4` no matter how good the fit becomes** **[verified]**.
Quoting `2e-5` as the model's accuracy omits the larger of the two terms.

## Symptoms

- A quoted accuracy below the stated error of the data the model was built from.
- Errors reported against the training set rather than against held-out simulations.
- Accuracy improving as basis size grows, with no floor appearing, which means the
  representation error is still being measured rather than the data error.
- No error budget separating representation error from training-data error.

## Correct practice

- **Report the two errors separately** and add them. The sum is the number a user needs.
- Validate against simulations **not** used in the construction, and at parameters not on
  the training grid.
- State the training data's own error budget in the model paper, since a reader cannot
  otherwise interpret the model's.
- When the representation error falls below the data error, say that the model has
  **saturated**, which is a real and impressive claim, rather than that it is more
  accurate than its inputs.

## Related

[[surrogates-and-the-numerical-relativity-error-floor]] carries the saturation argument in
full. [[the-dimensionality-wall-in-surrogate-training]] explains why the training set is
small enough for this to be reachable at all.

## Sources

Derived here from the error budgets recorded in layers 03 and 10. Reproduced by
`scripts/check_surrogate_pitfalls.py`.
