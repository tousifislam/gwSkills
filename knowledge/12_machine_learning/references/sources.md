# Sources for layer 12

## `CCHKM`

Cuoco, E., Cavaglia, M., Heng, I. S., Keitel, D. and Messenger, C. (2024).
"Applications of machine learning in gravitational wave research with current
interferometric detectors." arXiv:2412.15046v1. LIGO-P2400077, VIR-0206A-24.
**Open access.**

A living review, roughly seventy pages, covering machine learning across the entire
data-analysis workflow: detector characterization and control, noise subtraction,
source and noise simulation, detection for all four signal classes, source
interpretation, citizen science, and next-generation detectors. It explicitly covers
only works released by summer 2024.

| Section | Content | Knowledge file |
|---|---|---|
| 3.1, 7.1, Eq. (1) | supervised training, cross entropy, CBC detection networks | `learned_classifiers_and_the_likelihood_ratio.md` |
| 7.1 | the first mock data challenge, sensitive distances, runtimes | `the_mlgwsc_benchmark.md` |
| 3.6, 8.2, Eqs. (2), (3) | simulation-based inference, neural posterior estimation, validation | `neural_posterior_estimation_and_js_divergence.md`, `amortized_inference_and_the_training_prior.md` |
| 5.1, 5.2, 5.4.1, 6.3, 8.1, 11 | glitches, auxiliary channels, line subtraction, production status | `detector_characterization_and_noise_subtraction.md` |
| 7.1, 7.4, 10 | signal duration, CW template counts, third-generation detectors | `signal_duration_and_the_analysis_window.md` |

**Only a fraction of the review is used.** Sections not used: 2 the data primer, 3.2 to
3.5 and 3.7 the algorithm taxonomy, 4 the workflow figure, 5.3 interferometer control,
6.1 and 6.2 source and signal modelling, 7.2 core-collapse supernovae, 7.3 bursts, 7.5
stochastic searches, 8.3 continuous-wave parameter estimation, 8.4 multi-messenger, 8.5
populations and cosmology beyond the divergence figure, 8.6 new physics, 9 citizen
science.

Two of those omissions are deliberate rather than incidental. **Waveform surrogates**,
which Sec. 6.2 treats as the clearest existing machine-learning success in the field,
are already covered by `knowledge/03_waveform_modelling` from Tiglio & Villanueva
(arXiv:2101.11608) and by the `gwsurrogate`, `pySurrogate` and `surrogate_modeling`
code maps. **Search pipeline architecture** is already covered by
`knowledge/07_detection_and_inference/search_pipeline_architecture.md`, which draws on
the IAS, GstLAL and AresGW papers directly rather than through a review.

## Works reported by `CCHKM` and relied on here

These are the primary results behind the numbers used. **They were not read for this
layer**, so every claim traceable to them is attributed to `CCHKM` reporting them, and
the derivations built on those numbers are marked as derived.

Schaefer, M. B. *et al.* (2023). "MLGWSC-1: The first Machine Learning Gravitational-Wave
Search Mock Data Challenge." *Phys. Rev. D* **107**, 023021. arXiv:2209.11146.

Vajente, G. *et al.* (2020). "Machine-learning nonstationary noise out of
gravitational-wave detectors." *Phys. Rev. D* **101**, 042003. arXiv:1911.09083.

Dax, M. *et al.* (2021). "Real-Time Gravitational Wave Science with Neural Posterior
Estimation." *Phys. Rev. Lett.* **127**, 241103. arXiv:2106.12594.

Dax, M. *et al.* (2023). "Neural Importance Sampling for Rapid and Reliable
Gravitational-Wave Inference." *Phys. Rev. Lett.* **130**, 171403. arXiv:2210.05686.

Gabbard, H. *et al.* (2022). "Bayesian parameter estimation using conditional
variational autoencoders for gravitational-wave astronomy." *Nature Physics* **18**, 112.
arXiv:1909.06296.

Romero-Shaw, I. M. *et al.* (2020). "Bayesian inference for compact binary coalescences
with Bilby." *MNRAS* **499**, 3295. arXiv:2006.00714. Source of the `0.002` nat
threshold.

Steltner, B. *et al.* (2023). Source of the `1e18` template figure for all-sky
continuous-wave searches.

Ajith, P. (2011). "Addressing the spin question in gravitational-wave searches."
*Phys. Rev. D* **84**, 084037. arXiv:1107.1267, Eq. (4.7). The analytic aLIGO
zero-detuned high-power fit used by `check_noise_and_duration.py`, so that the
signal-to-noise accumulation is computed without a dependency on LALSuite data files.

## Errors in `CCHKM`

**Three, all checked, so a corrected edition will fail the check rather than pass
silently.**

**Eq. (1), the binary cross entropy.** Printed as

```
L_BCE  =  (1/N) Sum_i [ y_i log yhat_i + (1 - y_i) log yhat_i ]
```

Two faults. The second logarithm should be `log(1 - yhat_i)`, and the overall sign
should be negative given that the text calls it a loss to be minimized. **As printed
the bracket simplifies to `log yhat_i`, which does not depend on the label at all**, so
the quantity carries no information distinguishing a signal from noise and is minimized
by driving every output to zero. Asserted in
`scripts/check_learned_classifiers.py`.

**Eq. (3), the Kullback-Leibler divergence.** Printed as

```
KL(p, m)  =  Int  p(x)  [ log p(x) / log q(x) ]  dx
```

Two faults. It is a ratio of logarithms where the logarithm of a ratio is meant, and the
integrand uses `q` where the left-hand side declares the mixture `m`. **Evaluated on
`p = q` the printed expression returns `Int p dx = 1`, so `JS(p, p) = 1`**, while the
sentence on the following line of the same paper states that identical distributions
give `JS(p, p) = 0`. The paper contradicts itself within two lines. Asserted in
`scripts/check_neural_posteriors.py`.

**Sec. 8.5, a divergence above the ceiling.** The text reports "JS-divergence
measurements of `O(few)` nats over 42 BBH events". The Jensen-Shannon divergence is
bounded above by `log 2 = 0.693` nats, which the same paper states two sections earlier
at Eq. (2). **A few nats exceeds the bound by a factor of about `4.3`.** The reported
quantity is therefore not a Jensen-Shannon divergence in nats, and it should not be read
as a statement of large disagreement. Asserted in `scripts/check_neural_posteriors.py`.

## Results derived here rather than taken from `CCHKM`

The review is a survey. The following are not in it, and are established here from
definitions or by requiring the review's own figures to be self-consistent:

| Result | Where |
|---|---|
| cross-entropy minimiser is the class posterior | `check_learned_classifiers.py` |
| the posterior is monotone in the likelihood ratio | `check_learned_classifiers.py` |
| **classifier and matched filter have identical ROC curves** | `check_learned_classifiers.py` |
| sensitive distance converts to events by a cube | `check_benchmarks.py` |
| the real-noise term is the dominant one, by `0.425` | `check_benchmarks.py` |
| volume per unit compute favours the network by `36` | `check_benchmarks.py` |
| `JS <= log 2`, and `JS -> d^2/8` at small separation | `check_neural_posteriors.py` |
| the published results straddle the `0.002` nat floor | `check_neural_posteriors.py` |
| `ESS/N = exp(-d^2)`, and the estimator's own bias | `check_neural_posteriors.py` |
| **a one-second window keeps `64 %` of `rho^2`, not `9 %`** | `check_noise_and_duration.py` |
| over half the concentration is the noise curve, not the waveform | `check_noise_and_duration.py` |
| the review's `O(100) s` and `~1 day` follow from one formula | `check_noise_and_duration.py` |
| `25 Mpc` and `11 %` imply a `706 Mpc` baseline | `check_noise_and_duration.py` |
| `1e18` templates is `3e4` CPU-years and a `9.5 sigma` threshold | `check_noise_and_duration.py` |

## The `DINGO` lineage, read from the primary sources

Ten papers, all open access. The review above reports several of these second hand; the
files listed here are built from the papers themselves.

| Tag | Reference | Knowledge file |
|---|---|---|
| `GSG` | Green, Simpson & Gair (2020), arXiv:2002.07656, autoregressive flows | `neural_posterior_estimation_in_practice.md` |
| `GG` | Green & Gair (2020), arXiv:2008.03312, complete inference for GW150914 | `neural_posterior_estimation_in_practice.md` |
| `DGG` | Dax, Green, Gair, Macke, Buonanno & Schölkopf (2021), arXiv:2106.12594, **`DINGO`** | `neural_posterior_estimation_in_practice.md` |
| `DGG` | Dax, Green, Gair, Deistler, Schölkopf & Macke (2022), arXiv:2111.13139v2, **`GNPE`** | `equivariance_and_the_pose_of_the_data.md` |
| `DGG` | Dax, Green, Gair *et al.* (2023), arXiv:2210.05686, **`DINGO-IS`** | `importance_sampling_and_the_sample_efficiency.md` |
| `WDB` | Wildberger, Dax, Green *et al.* (2023), arXiv:2211.08801, noise-distribution shift | `conditioning_on_the_noise_and_the_analysis_settings.md` |
| `WDB2` | Wildberger, Dax, Buchholz *et al.* (2023), arXiv:2305.17161v2, flow matching | `conditioning_on_the_noise_and_the_analysis_settings.md` |
| `DGG` | Dax, Green, Gair *et al.* (2025), arXiv:2407.09602v2, **`DINGO-BNS`** | `real_time_inference_for_neutron_star_mergers.md` |
| `KDG` | Kofler, Dax, Green *et al.* (2026), arXiv:2512.02968v2, **`DINGO-T1`** | `conditioning_on_the_noise_and_the_analysis_settings.md` |
| `LGD` | Leyde, Green, Dax, Mould, Fabbri & Gair (2026), arXiv:2605.11274v1, **`DINGO-Pop`** | `end_to_end_population_inference.md` |

**A citation correction.** The two 2020 precursors are frequently, and were in the
request that prompted this layer, both listed under the title of the 2021 `DINGO` paper.
They are separate works with separate titles: arXiv:2002.07656 is "Gravitational-wave
parameter estimation with autoregressive neural network flows" (Green, Simpson & Gair)
and arXiv:2008.03312 is "Complete parameter inference for GW150914 using deep learning"
(Green & Gair). "Real-Time Gravitational Wave Science with Neural Posterior Estimation"
is arXiv:2106.12594 alone. Recorded because a reader following the citation would
retrieve the wrong paper, which is the same reason the source errors above are recorded.

**`DINGO-T1` and `DINGO-Pop` were located by search**, not supplied with identifiers.
They are arXiv:2512.02968 and arXiv:2605.11274 respectively; anyone reproducing this
layer should confirm those are the intended works.

## Derived here, not taken from the `DINGO` sources

**None of the following appears in any of them.** Each is computed from the papers' own
reported numbers, from the `ESS` law derived elsewhere in this layer, or from `lal`'s
stored detector geometry:

| Result | Where |
|---|---|
| **`10 %` sample efficiency is a proposal off by `1.52 sigma`** | `check_dingo.py` |
| **the efficiency gain and the evidence gain differ by a square root** | `check_dingo.py` |
| `1e4` effective samples costs `1e5` network draws at `10 %` | `check_dingo.py` |
| **a `30 %` sky-area cut is a factor of `1.43`, against layer 11's `1363`** | `check_dingo.py` |
| conditioning moves the frozen assumption up one level rather than removing it | `check_dingo.py` |
| a time shift is a unit-modulus frequency-domain phase, exactly composable | `check_equivariance.py` |
| **the absolute equivariance holds to `1e-14`** | `check_equivariance.py` |
| **the relative one is broken by a factor of `1.71` in antenna response ratio** | `check_equivariance.py` |

## On the two equivariances

`DGG` state that the absolute time shift is an exact equivariance and the relative one
approximate, and use them differently for that reason. **What is derived here is how
badly the approximate one is broken, and by what.** Sampling sky positions that share one
H1-L1 delay and computing `|F_H|/|F_L|` from `lal`'s stored response tensors gives a
spread of `1.71`. The delay constrains the source to a ring; the antenna patterns vary
around that ring; the phase multiplication reproduces the first and not the second.
`knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md` supplies both halves.

## Still needed

- **A benchmark below one per month.** The mock data challenge floor was set by the
  available background, so nothing in this layer speaks to the false alarm rates a
  detection claim requires. This is the single largest open question about
  machine-learning searches and no public measurement addresses it.
- **Binaries containing neutron stars.** The challenge was binary black hole only, and
  the low-latency case that motivates machine learning most strongly is precisely the
  one not measured. What that latency is *for* is now in
  `knowledge/11_multimessenger/counterpart_searches_and_the_galaxy_count.md`.
- **Training cost.** Every speed figure here excludes it, and `CCHKM` Sec. 11 names it
  as an open problem without quantifying it.
- **Coverage tests over the prior.** The divergences here are per-event. A
  percentile-percentile test of an amortized estimator over many events is the statement
  that would establish calibration, and is not reported in the review.

- **Training cost, still.** None of the ten `DINGO` papers states it, so the break-even
  event count for amortization remains unknown, and every speed figure here excludes it.
- **Behaviour when a conditioning variable is out of distribution.** The sample-efficiency
  diagnostic is advertised to catch network failure; whether it catches this specific
  failure is not tested in any of them.
- **Non-Gaussian noise in the importance-sampling layer.** The correction reintroduces an
  explicit likelihood and therefore an explicit noise model, and a coincident glitch
  biases the corrected posterior without lowering the efficiency.
- **Per-event posteriors from `DINGO-Pop`.** There are none by construction, and they are
  the data product the field shares.
- **Telescope-side latency.** `DINGO-BNS` can issue an alert minutes before merger; nothing
  in these papers addresses whether an instrument can act on it.
