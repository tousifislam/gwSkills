---
id: matched-filtering-optimality
title: Why the optimal filter is the signal itself, and why that makes it a likelihood
layer: 07_detection_and_inference
version: 0.1.0
maturity: provisional
primary_source: Ezquiaga and van de Meent (2026), NBI lecture notes
source_equations: ["7.2.1", "7.2.3", "7.2.7", "7.2.8", "7.2.9", "7.2.10", "7.2.11", "7.2.12", "7.2.13"]
requires: []
used_by:
  - bayesian-parameter-estimation-and-the-fisher-matrix
checks:
  - scripts/check_inference.py
---

## Purpose

`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md` uses the noise-weighted
inner product, the optimal signal-to-noise ratio and the match as given. Here they are
derived: the optimal filter is `Ktilde(f) proportional to stilde(f) / S_n(f)`, and the
noise-weighted inner product is the log-likelihood of stationary Gaussian noise,
`p[n] ~ exp( - (n|n) / 2 )`.

## Why integrating long enough works

Correlating data `d = s + n` against a known `s` over time `T`, `EvdM` Eq. (7.2.1),
splits into a signal term and a noise term. The signal term is positive definite
and grows as `T`; the noise term is a random walk and grows as `sqrt(T)`. By
simulation, the correlation of noise against a fixed template
scales as `T^0.5` while the signal correlation scales as `T^1`.

Detection therefore needs, `EvdM` Eq. (7.2.3),

```
s_0  >  ( tau_0 / T )^(1/2)  n_0
```

A signal far below the noise is detectable provided you observe enough cycles:
`h/n ~ 1e-1` per cycle is hopeless, over `1e4` cycles it is not.

Checked in `scripts/check_inference.py`: `check_signal_grows_linearly_and_noise_as_a_random_walk`.

## The optimal filter, from Cauchy-Schwarz

Filter with `K(t)`, define signal-to-noise as the mean filtered output with a signal
divided by the root-mean-square without one, and `EvdM` Eq. (7.2.7) gives a ratio of
integrals. Defining the **noise-weighted inner product**, `EvdM` Eq. (7.2.8),

```
(a|b) = 4 Re Int_0^inf df  atilde*(f) btilde(f) / S_n(f)
```

and `utilde = (1/2) S_n Ktilde`, the ratio collapses to

```
S/N = (u|s) / sqrt( (u|u) )
```

By Cauchy-Schwarz it is maximized when `u` is parallel to `s`, with maximum
`sqrt((s|s))`, confirmed numerically over random filters. Hence, `EvdM`
Eq. (7.2.11),

```
Ktilde(f)  proportional to  stilde(f) / S_n(f)
```

The optimal filter is the signal divided by the noise power: each frequency is
weighted by how quiet the detector is there, so the sensitivity curve, not the
waveform, decides which part of a signal carries the information.

The optimal signal-to-noise ratio is then `EvdM` Eq. (7.2.12),

```
rho^2 = (h|h) = 4 Re Int_0^inf df |htilde|^2 / S_n(f)
```

Checked in `scripts/check_inference.py`: `check_optimal_filter_is_the_signal_over_the_noise`.

## Two structural consequences

**The filter does not depend on amplitude.** `Ktilde ~ stilde/S_n` is unchanged by
`s -> alpha s`. The overall amplitude, and with it the distance,
can be maximized or marginalized analytically rather than searched over, which is
why template banks are built over masses and spins and not over distance.

**The inner product is the log-likelihood.** For stationary Gaussian noise, `EvdM`
Eq. (7.2.13),

```
p[n] ~ exp( - (n|n) / 2 )
```

as the multivariate Gaussian with the power spectral density as its
covariance, once the frequency bins are recognized as independent. `(a|b)` is
fixed by the noise statistics, and every appearance of it downstream, the match,
the Fisher matrix, the posterior, is the same object; changing the noise model
changes all of them together.

Checked in `scripts/check_inference.py`: `check_filter_is_independent_of_amplitude`.

## The threshold

`rho > 8` is the common detectability proxy. It is a convention standing in for a
false-alarm probability, not a property of the signal, and it moves with the size
of the template bank and the observation time: more templates means more chances for
noise to fluctuate up, hence a higher threshold for the same false-alarm rate.

## Assumptions and domain of validity

1. **Stationary noise.** `S_n(f)` must not change over the analysis segment.
2. **Gaussian noise.** Real data has glitches, and the likelihood above assigns them
   absurdly low probability, which is why real searches add signal-consistency tests.
3. **The signal is known.** This is the "matched" in matched filtering; an imperfect
   template loses signal-to-noise, which is the mismatch of `mismatch_in_practice.md`.
4. **`S_n` is known.** It is estimated from the same data, and errors in it propagate
   into the filter.
5. **Linear filtering.** Optimality is over linear filters; nothing here says a
   non-linear statistic could not do better on non-Gaussian data.
6. **One detector.** The network case sums inner products across detectors.

## Failure modes

1. **Calling matched filtering optimal without qualification.** It is optimal for a known signal in stationary Gaussian noise, and all three qualifiers fail in real data.
2. **Treating `rho > 8` as physics.** It is a false-alarm convention that depends on the search.
3. **Forgetting the `1/S_n` weighting.** An unweighted correlation is not matched filtering and can lose most of the signal-to-noise.
4. **Estimating `S_n` from a segment containing the signal.** The signal biases the estimate and suppresses itself.
5. **Searching over amplitude or distance.** They are analytic; only the shape parameters need a bank.
6. **Using a Gaussian likelihood through a glitch.** The exponential penalty makes the fit chase the artefact.
7. **Assuming higher `rho` means a better-measured parameter.** It means better measured *overall*; see `bayesian_parameter_estimation_and_the_fisher_matrix.md` for which parameters benefit.
8. **Expecting a machine-learning search to beat this.** Under the same assumptions it cannot: a classifier trained on binary cross entropy converges to a strictly monotone function of the likelihood ratio, so its receiver operating characteristic is identical to the matched filter's; `skills/knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md` derives this and locates where there is room to improve.

## Boundary of this source

`EvdM` follows the standard textbook derivation and stops at the optimal filter and
the likelihood. It does not treat non-Gaussian noise, glitch mitigation, chi-squared
signal-consistency tests, coincidence between detectors, template bank placement,
the trials factor that sets the threshold, or unmodelled burst searches.

## Source

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen. Sec. 7.2.1,
Eqs. (7.2.1)-(7.2.13). Version dated 3 March 2026; see `references/sources.md`.
