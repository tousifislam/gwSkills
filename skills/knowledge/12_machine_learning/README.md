# Layer 12: Machine learning in gravitational-wave analysis

Twelve knowledge files, 41 checks, all passing. Anchored on Cuoco, Cavaglia, Heng,
Keitel & Messenger (2024), arXiv:2412.15046, a living review of machine learning across
the whole gravitational-wave data-analysis workflow, with the `DINGO` lineage read from
its primary sources.

**The layer has two halves.** The first six files are the survey view: what machine
learning is being used for, and how well. The second six read one programme end to end,
which is what makes the design decisions visible rather than only the results.

The review is a survey and states plainly that a quantitative comparison against
traditional methods is outside its scope. **That is exactly the gap this layer fills.**
Every headline number below is derived here from definitions, or from the review's own
figures required to be self-consistent, and none is transcribed.

## Files

| File | Source | Exists to prevent |
|---|---|---|
| `learned_classifiers_and_the_likelihood_ratio.md` | CCHKM 3.1, 7.1, (1) | Expecting a classifier to beat matched filtering in Gaussian noise |
| `the_mlgwsc_benchmark.md` | CCHKM 7.1 | Quoting a distance ratio as if it were an event ratio |
| `neural_posterior_estimation_and_js_divergence.md` | CCHKM 8.2, (2), (3), 8.5 | Reading a divergence in nats without knowing its scale |
| `amortized_inference_and_the_training_prior.md` | CCHKM 3.6, 8.2 | Treating a trained network's prior as adjustable after the fact |
| `detector_characterization_and_noise_subtraction.md` | CCHKM 5, 6.3, 8.1, 11 | Quoting a range improvement without its baseline |
| `signal_duration_and_the_analysis_window.md` | CCHKM 7.1, 7.4, 10 | Confusing the duration fraction with the information fraction |
| `neural_posterior_estimation_in_practice.md` | DGG 2021, GG 2020 | Reading the speed as the contribution |
| `importance_sampling_and_the_sample_efficiency.md` | DGG 2023 | Counting the efficiency and evidence gains separately |
| `equivariance_and_the_pose_of_the_data.md` | DGG 2022 | Treating both equivariances as exact |
| `conditioning_on_the_noise_and_the_analysis_settings.md` | WDB, KDG | Assuming conditioning removes a frozen assumption |
| `real_time_inference_for_neutron_star_mergers.md` | DGG 2025 | Reading a 30 percent area gain as decisive for follow-up |
| `end_to_end_population_inference.md` | LGD 2026 | Reading it as solving the selection function |

## The result that orders the layer

**A classifier trained on binary cross entropy converges to the class posterior, which
is a strictly monotone function of the likelihood ratio, so its receiver operating
characteristic is identical to the matched filter's.** Not close: identical, to `0.0`
over `4e5` realizations, because a monotone map sends each threshold to a threshold
selecting the same events.

That fixes where the opportunity is. Matched filtering is optimal for a known signal in
Gaussian noise, so a network has room to win only where those assumptions lapse:

| Assumption | Matched filter | Room for a network |
|---|---|---|
| Gaussian noise | optimality proof lapses, needs vetoes bolted on | **large** |
| known signal | loses what is not in the bank | **large** |
| affordable coverage | template count grows with dimension | **large** |
| all three hold | **optimal** | **none** |

**And the measurement says the opposite of the theory.** In the first mock data
challenge, machine-learning entries reached `95 %` of `PyCBC`'s sensitive distance on
Gaussian noise, where they could at best tie, and lost by a factor of `1.4` on real O3
noise, where they had the theoretical advantage. In volume, the numbers that matter:

```
Gaussian noise    0.95^3  = 0.857     14 percent of sources lost
real O3 noise     1.4^-3  = 0.364     64 percent of sources lost
ratio             0.364 / 0.857 = 0.425
```

**Real noise costs the networks a further factor of `2.4` relative to a baseline that
pays no such penalty.** The chi-squared consistency tests and data-quality vetoes that
traditional pipelines accumulated over two decades were not learned from the training
set.

## Two numbers that fix scales nobody states

**A Jensen-Shannon divergence is bounded by `log 2 = 0.693` nats.** Its practical floor,
where two sample sets from the same distribution start to look different, is `0.002`
nats, which is `0.29 %` of the ceiling. Converting through `JS -> d^2/8`:

| Reported | nats | posterior shift |
|---|---|---|
| DINGO, normalizing flow | `1e-3` | `0.089 sigma` |
| **threshold** | **`2e-3`** | **`0.127 sigma`** |
| Vitamin, CVAE | `1e-2` | `0.284 sigma` |

The two published results **straddle the one threshold that has been proposed**, and the
factor of ten between them in nats is only a factor of three in the quantity with
physical meaning. This also catches an impossibility: CCHKM Sec. 8.5 quotes a divergence
of "`O(few)` nats", which exceeds the ceiling by `4.3` times, so whatever is reported
there is not a Jensen-Shannon divergence in nats.

**A one-second window keeps `64 %` of the signal-to-noise squared from a ten-second
chirp, not `9 %`.** Signal-to-noise concentrates near merger, and over half of that
concentration is supplied by the detector's rising low-frequency noise rather than by
the waveform: with a flat spectrum the same window keeps `30 %`. So the analysis-window
objection to machine-learning searches, which the review raises, is real but secondary,
and cannot account for the benchmark gap.

## What reading the primary sources added

**Ten percent sample efficiency is a proposal off by one and a half posterior widths.**
`DINGO-IS` reports a median efficiency of `10 %` over `42` events. Inverting the
`ESS/N = exp(-d^2)` law derived in `amortized_inference_and_the_training_prior.md`:

| | efficiency | proposal offset |
|---|---|---|
| **`DINGO-IS` median** | `0.10` | **`1.52 sigma`** |
| standard samplers | `0.001` | `2.63 sigma` |

**And the paper's two headline numbers are one statement.** A `100x` efficiency gain and
a `10x` reduction in the log-evidence uncertainty are related by
`sigma_lnZ ~ 1/sqrt(ESS)` **[verified]** exactly. Quoting both as separate advantages
double counts.

**One equivariance is exact and the other is broken by the antenna patterns.** `GNPE`
bought three orders of magnitude by standardizing the "pose" of the data under time
shifts. A joint shift of the data and `t_c` leaves the likelihood unchanged to `1e-14`
**[verified]**. A *relative* shift between detectors moves the source around a delay
ring, and the H1-L1 response ratio varies by a factor of **`1.71`** around one such ring
**[verified]** from `lal`'s stored geometry. **That factor is the whole content of
"approximate"**: the timing half of a sky shift is exact and the amplitude half is not.

**Conditioning moves the frozen assumption up one level rather than removing it.**
`amortized_inference_and_the_training_prior.md` lists what a trained network has baked
in; the primary sources show that the power spectral density, the prior, the detector
network and the frequency range were each subsequently turned into conditioning
variables. But a network conditioned on the noise still has the *distribution* of noises
frozen, which is why a noise-conditioned network could only be trained after an observing
run ended, and why forecasting spectra was needed to break the circularity. **One
spectrum from the start of O3, plus O2's variability, covered `37` real events across the
run.**

**A thirty percent smaller sky map is a factor of `1.43`.** `DINGO-BNS` reduces the
`90 %` credible area by a median `30 %` against BAYESTAR, and layer 11 gives the
candidate-host count as scaling linearly with area. **It is real, free, and small** next
to the factor of `1363` in searchable volume that layer 11 computes as GW170817's actual
advantage, or even the factor of `7` the Virgo null was worth. **The result that is not
incremental is the pre-merger alert**: inference minutes before merger targets precursor
emission nobody has observed, which is a different thing from a faster post-merger
answer.

## Three source errors, recorded and asserted

| Where | Printed | Consequence |
|---|---|---|
| Eq. (1) | `y log yhat + (1-y) log yhat` | simplifies to `log yhat`; **the loss cannot see the label** |
| Eq. (3) | `Int p [log p / log q] dx` | ratio of logs, and `q` for the mixture; gives `JS(p,p) = 1` against the next line's `0` |
| Sec. 8.5 | JS of `O(few)` nats | exceeds the `log 2` ceiling |

Each is checked, so a future edition that fixes one will fail the corresponding check
rather than pass silently. See `references/sources.md`.

## What this layer does not cover

The review surveys roughly two hundred works across detector control, glitch
classification, generative noise models, physics-informed neural networks, supernova
searches, burst searches, continuous waves, lensing, populations and cosmology. **This
layer takes only what could be derived or checked.** Waveform surrogates, which the
review treats as a machine-learning success, already live in
`skills/knowledge/03_waveform_modelling` and `skills/software/`; the search pipelines live in
`skills/knowledge/07_detection_and_inference`. The review's coverage stops at works released by
summer 2024.

```
python ../../../run_checks.py
```
