# Layer 13: Machine learning in gravitational-wave analysis

Six knowledge files, 28 checks, all passing. Anchored on Cuoco, Cavaglia, Heng, Keitel
& Messenger (2024), arXiv:2412.15046, LIGO-P2400077, a living review of machine-learning
applications across the whole gravitational-wave data-analysis workflow.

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
`knowledge/03_waveform_modelling` and `software/`; the search pipelines live in
`knowledge/07_detection_and_inference`. The review's coverage stops at works released by
summer 2024.

```
python ../../run_checks.py
```
