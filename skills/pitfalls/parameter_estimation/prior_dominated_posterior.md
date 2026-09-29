---
id: prior-dominated-posterior
title: A narrow posterior can be a narrow prior and no measurement at all
domain: parameter_estimation
version: 0.1.0
severity: high
tempting_inference: The posterior on this parameter has width 0.1, therefore the data measured it to 0.1.
requires: [bayesian-parameter-estimation-and-the-fisher-matrix, posterior-sampling-and-calibration, hierarchical-population-inference, amortized-inference-and-the-training-prior]
software: [bilby, cogwheel, pycbc]
sources: [derived]
checks: scripts/check_pe_pitfalls.py
---

## Tempting inference

```
premise      p(theta|d) is proportional to p(d|theta) p(theta)
premise      the posterior width is 0.1
conclusion   therefore the data constrained theta to 0.1
                       ^ or the prior did, and the data did nothing
```

## Why it is wrong

The posterior is a product, so a narrow one has two possible causes and the width alone
cannot distinguish them. What the data did is measured by the ratio of the posterior width
to the prior width.

## The demonstration

Gaussian likelihood of width `sigma_L`, Gaussian prior of width `sigma_P`, giving
`sigma_post = (sigma_L^-2 + sigma_P^-2)^(-1/2)`:

| `sigma_L` | `sigma_P` | `sigma_post` | prior narrowed by |
|---|---|---|---|
| `1.0` | `0.1` | `0.0995` | `1.005` |
| `1.0` | `1.0` | `0.707` | `1.41` |
| `1.0` | `10.0` | `0.995` | `10.05` |

In the first row the posterior is `0.0995` wide and the data narrowed the prior by half a
percent: the width is the prior. A reader shown only `0.0995` cannot tell that row from a
measurement of the same width. The likelihood is identical in all three rows; in the third,
with a wide prior, the data did all the work.

Checked in `scripts/check_pe_pitfalls.py`: `check_a_narrow_posterior_can_be_a_narrow_prior`,
`check_the_width_alone_cannot_distinguish_the_two_cases`.

For machine-learned posteriors ([[amortized-inference-and-the-training-prior]]) the prior is
fixed into the network at training time, so a narrow posterior can reflect the training
distribution with no prior written down at analysis time.

## Symptoms

- A posterior that reproduces the prior shape, especially at a boundary.
- Posterior width insensitive to the signal-to-noise ratio of the event.
- Rails at prior boundaries, particularly for spin magnitudes and mass ratio.
- Results that change when the prior is changed, in a parameter reported as measured.
- Population results driven by events with low individual information, which
  [[hierarchical-population-inference]] compounds.

## Correct practice

- Plot the prior on the same axes as the posterior.
- Quote the ratio of posterior to prior width, or the information gain, alongside the
  interval.
- Reanalyse with a deliberately wider prior and confirm the posterior does not move.
- For an amortised or machine-learned posterior, state the training distribution, because
  it is the prior whether or not it is called one.
- Report a parameter whose posterior equals its prior as unmeasured, not as an interval
  that will be read as a constraint.

## Sources

Derived here, reproduced by `scripts/check_pe_pitfalls.py`.
