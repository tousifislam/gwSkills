# Parameter estimation

**Given a candidate, what were the source's parameters.** The likelihood is agreed and has
been since the beginning; everything below is about how to sample it, or how to avoid
sampling it.

`skills/knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md` is the
standard a result must meet, and it is the file to read before trusting any of these.

## Three routes to a posterior

```
                         the likelihood
                              |
    +-------------------------+-------------------------+
    |                         |                         |
  SAMPLE IT              REDUCE THE COST           LEARN IT
    |                         |                         |
  bilby                  reduced-order              amortized
  + dynesty              quadrature                 networks
  + nessai               EigROQ, JenpyROQ             |
    |                         |                    trained once,
  pycbc.inference        relative binning          seconds per event,
  RIFT                   multibanding              inherits its
  cogwheel                    |                    training prior
    |                    importance sampling
    |                    games-rapid-pe, dot-PE
    |                         |                         |
    +-------------------------+-------------------------+
                              |
                          pesummary
                    one format, conversions,
                    comparison, summary pages
```

| Package | Role |
|---|---|
| [`../bilby/SKILL.md`](../bilby/SKILL.md) | The framework most gravitational-wave inference is written in |
| [`../bilby_pipe/SKILL.md`](../bilby_pipe/SKILL.md) | Turns a bilby analysis into a cluster workflow |
| [`../dynesty/SKILL.md`](../dynesty/SKILL.md) | **The default sampler underneath bilby**: dynamic nested sampling |
| [`../nessai/SKILL.md`](../nessai/SKILL.md) | Nested sampling with a learned proposal, for when the acceptance rate collapses |
| [`../pycbc/SKILL.md`](../pycbc/SKILL.md) | Its own inference subsystem, and the searches upstream of it |
| [`../RIFT/SKILL.md`](../RIFT/SKILL.md) | Iterative fit to the marginalized likelihood, parallel by construction |
| [`../cogwheel/SKILL.md`](../cogwheel/SKILL.md) | Relative binning and marginalization over extrinsic parameters |
| [`../dot-PE/SKILL.md`](../dot-PE/SKILL.md) | Sample-free inference by precomputed inner products |
| [`../games-rapid-pe/SKILL.md`](../games-rapid-pe/SKILL.md) | Metric-based importance sampling, seconds per event |
| [`../jim/SKILL.md`](../jim/SKILL.md), [`../flowMC/SKILL.md`](../flowMC/SKILL.md) | Normalizing-flow-accelerated sampling in JAX |
| [`../pesummary/SKILL.md`](../pesummary/SKILL.md) | **Where every route's output becomes comparable** |

## The distinction that gets lost

**A learned proposal is not amortized inference.** `nessai`, `flowMC` and `jim` train a flow
**during** a run and use it to propose; the likelihood is still evaluated exactly and the
correctness argument is unchanged, so a bad flow costs efficiency and not accuracy.
Amortized methods train once across many events and apply the network to a new one, which
buys seconds and inherits the training prior as a hard constraint. See
`skills/knowledge/12_machine_learning/amortized_inference_and_the_training_prior.md`.

**Both get called "machine learning parameter estimation" and they fail differently.**

## Two numbers to demand of any fast method

**Effective sample size, not wall-clock time.**
`skills/knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md`
derives why: a fast sampler at low efficiency produces few independent samples, and speed
without efficiency is not a result.

**Jensen-Shannon divergence against a reference, read against its ceiling.** The statistic is
bounded by `log 2 = 0.693` nats, and
`skills/knowledge/12_machine_learning/neural_posterior_estimation_and_js_divergence.md`
gives the floor as well. `pesummary`'s `summaryjscompare` computes it.

## Where this connects to the rest of the tree

| Direction | Goes to |
|---|---|
| Where the candidate came from | [`rapid_alerts.md`](rapid_alerts.md) |
| Why the Fisher matrix is not a posterior | `skills/knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md` |
| How accurate the waveform must be | `skills/knowledge/03_waveform_modelling/waveform_accuracy_requirements.md` |
| What the quadrature acceleration costs | `skills/knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md` |
| Combining events into a population | `skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md` |
| Ringdown, where the fit cannot get worse | `skills/pitfalls/ringdown/good_qnm_fit_not_qnm_detection.md` |

## What is not mapped here

**`parallel_bilby` is not mapped**: its last release was 2023-05-08 and it is no longer
maintained. `emcee`, `ptemcee` and `nestle` are general-purpose samplers used through bilby
and have no maps of their own, except
[`../PTMCMCSampler/SKILL.md`](../PTMCMCSampler/SKILL.md) which is mapped for the pulsar
timing case. `lalinference`, the predecessor to most of this, is a component of
[`../lalsuite/SKILL.md`](../lalsuite/SKILL.md). `dingo` and other amortized packages have no
maps yet.
