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

The skill `skills/knowledge/07_detection_and_inference/mismatch_in_practice.md` uses the noise-weighted
inner product, the optimal signal-to-noise ratio and the match, and treats them as
given. **This file derives them**, and establishes the one fact that makes the whole
of layer 07 hang together: **the noise-weighted inner product is not a convenient
definition, it is the log-likelihood of Gaussian noise.**

## Why integrating long enough works

Correlating data `d = s + n` against a known `s` over time `T`, `EvdM` Eq. (7.2.1),
splits into a signal term and a noise term. **The signal term is positive definite
and grows as `T`; the noise term is a random walk and grows as `sqrt(T)`.**
**[verified]** by simulation: the correlation of noise against a fixed template
scales as `T^0.5` while the signal correlation scales as `T^1`.

So detection needs, `EvdM` Eq. (7.2.3),

```
s_0  >  ( tau_0 / T )^(1/2)  n_0
```

**A signal far below the noise is detectable provided you observe enough cycles.**
That is the entire reason gravitational-wave astronomy is possible: `h/n ~ 1e-1` per
cycle is hopeless, over `1e4` cycles it is not.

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

**This is Cauchy-Schwarz.** It is maximized when `u` is parallel to `s`, with maximum
`sqrt((s|s))` **[verified]** numerically over random filters. Hence, `EvdM`
Eq. (7.2.11),

```
Ktilde(f)  proportional to  stilde(f) / S_n(f)
```

**The optimal filter is the signal itself, divided by the noise power.** The division
is the whole content: **you weight each frequency by how quiet the detector is
there**, which is why the sensitivity curve, not the waveform, decides which part of
a signal carries the information.

The optimal signal-to-noise ratio is then `EvdM` Eq. (7.2.12),

```
rho^2 = (h|h) = 4 Re Int_0^inf df |htilde|^2 / S_n(f)
```

## Two structural consequences

**The filter does not depend on amplitude.** `Ktilde ~ stilde/S_n` is unchanged by
`s -> alpha s` **[verified]**. So the overall amplitude, and with it the distance,
is a parameter that can be maximized or marginalized **analytically** rather than
searched over. That is why template banks are built over masses and spins and not
over distance.

**The inner product is the log-likelihood.** For stationary Gaussian noise, `EvdM`
Eq. (7.2.13),

```
p[n] ~ exp( - (n|n) / 2 )
```

**[verified]** as the multivariate Gaussian with the power spectral density as its
covariance, once the frequency bins are recognized as independent. **So `(a|b)` is
not a definition chosen for convenience; it is fixed by the noise statistics**, and
every appearance of it downstream, the match, the Fisher matrix, the posterior, is
the same object. **Change the noise model and every one of them changes together.**

## The threshold

`rho > 8` is the common detectability proxy. **It is a convention standing in for a
false-alarm probability**, not a property of the signal, and it moves with the size
of the template bank and the observation time: more templates means more chances for
noise to fluctuate up, hence a higher threshold for the same false-alarm rate.

## Assumptions and domain of validity

1. **Stationary noise.** `S_n(f)` must not change over the analysis segment.
2. **Gaussian noise.** Real data has glitches, and the likelihood above assigns them
   absurdly low probability, which is why real searches add signal-consistency tests.
3. **The signal is known.** This is the "matched" in matched filtering; an imperfect
   template loses signal-to-noise, which is the mismatch of the skill.
4. **`S_n` is known.** It is estimated from the same data, and errors in it propagate
   into the filter.
5. **Linear filtering.** Optimality is over linear filters; nothing here says a
   non-linear statistic could not do better on non-Gaussian data.
6. **One detector.** The network case sums inner products across detectors.

## Failure modes

1. **Calling matched filtering optimal without qualification.** It is optimal for a
   **known** signal in **stationary Gaussian** noise, and all three qualifiers fail
   in real data.
2. **Treating `rho > 8` as physics.** It is a false-alarm convention that depends on
   the search.
3. **Forgetting the `1/S_n` weighting.** An unweighted correlation is not matched
   filtering and can lose most of the signal-to-noise.
4. **Estimating `S_n` from a segment containing the signal.** The signal biases the
   estimate and suppresses itself.
5. **Searching over amplitude or distance.** They are analytic; only the shape
   parameters need a bank.
6. **Using a Gaussian likelihood through a glitch.** The exponential penalty makes
   the fit chase the artefact.
7. **Assuming higher `rho` means a better-measured parameter.** It means better
   measured *overall*; see `bayesian_parameter_estimation_and_the_fisher_matrix.md`
   for which parameters actually benefit.
8. **Expecting a machine-learning search to beat this.** Under the same assumptions it
   cannot. A classifier trained on binary cross entropy converges to a strictly
   monotone function of the likelihood ratio, so its receiver operating characteristic
   is identical to the matched filter's, not merely comparable;
   `skills/knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md`
   derives that and locates where the room to win actually is.

## Boundary of this source

`EvdM` follows the standard textbook derivation and stops at the optimal filter and
the likelihood. It does not treat non-Gaussian noise, glitch mitigation, chi-squared
signal-consistency tests, coincidence between detectors, template bank placement,
the trials factor that sets the threshold, or unmodelled burst searches.

## Source

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen. Sec. 7.2.1,
Eqs. (7.2.1)-(7.2.13). Version dated 3 March 2026; see `references/sources.md`.
