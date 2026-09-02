---
id: eccentric-inspiral-matched-to-a-circular-merger
title: Circularisation before merger is what lets an eccentric inspiral borrow a quasi-circular merger
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: arXiv:1711.06276
secondary_sources: ["arXiv:2409.13866"]
source_equations: []
requires:
  - eccentric-surrogates-and-the-radial-phase
  - fitting-factor-and-detection-rate
  - waveform-accuracy-requirements
used_by: []
checks:
  - scripts/check_esigma.py
---

## Purpose

`eccentric_eob_and_generic_orbits.md`, `eccentric_phenom_models.md` and
`eccentric_surrogates_and_the_radial_phase.md` cover three routes to an eccentric waveform.
**This is the fourth, and it is the one that buys the merger for free.** ENIGMA and its
successor ESIGMA evolve an eccentric inspiral analytically and then **attach a
quasi-circular merger**, on the argument that the binary has circularised by then.

## The construction

| Stage | ENIGMA (`H18`) | ESIGMAHM (`P25`) |
|---|---|---|
| Inspiral | PN + self-force + black hole perturbation theory, eccentric | the same, plus spin |
| Spins | none | included in the eccentric dynamics |
| Modes | dominant | **sub-dominant harmonics included** |
| Merger | quasi-circular, machine learning trained on NR | quasi-circular **NR surrogate** |
| Matching | smooth, at circularisation | seamless, same idea |

**The merger model is quasi-circular in both.** That is the whole design: the expensive,
NR-calibrated part of the waveform is taken unchanged from the quasi-circular literature,
and only the inspiral carries eccentricity.

## The load-bearing assumption

**"Assuming eccentric binaries that circularize prior to coalescence."** Both papers state
it. Everything rests on it.

It is a good assumption for the systems studied and **it is an assumption, not a result**.
Radiation reaction circularises, which is Peters' classical result, but circularisation is
a *rate*, and whether a binary arrives at merger circular depends on where it started and
how much time it had. **A binary that forms at small separation with high eccentricity
merges before radiation reaction finishes the job**, and for those systems a quasi-circular
merger is the wrong merger. `H18` bounds its own validity at `e0 <~ 0.2` ten orbits before
merger, and that bound is where the assumption is being protected.

## What ENIGMA established about eccentricity and spin

`H18` validated against `Einstein Toolkit` eccentric simulations, `1 <= q <= 5.5`,
`e0 <~ 0.2`. Its result about existing detections is the one worth carrying:

**GW150914, GW151226, GW170104, GW170814 and GW170608 are all effectively recovered by
spinning quasi-circular templates** provided their eccentricity at `10 Hz` satisfies

| event | `e0` bound |
|---|---|
| GW150914 | `0.175` |
| GW151226 | `0.125` |
| GW170104 | `0.175` |
| GW170814 | `0.175` |
| GW170608 | `0.125` |

**The reading is not "these events are not eccentric".** It is that **the search could not
have told**, up to those values. `H18` states the mechanism: at `e0 ~ 0.1` a binary
**can be misclassified as quasi-circular through a degeneracy between eccentricity and spin
corrections**. Two effects entering the phase in similar ways are not separable by a
template bank built to be insensitive to one of them.

**The two smaller bounds are the two lower-mass events**, which is the direction the
physics predicts: a lower-mass binary spends more cycles in band, so a given eccentricity
accumulates more phase difference and is easier to notice.

## What ESIGMAHM costs the searches

`P25` extends to spin and higher modes and reports accuracy first:

| regime | match |
|---|---|
| quasi-circular, spin-aligned, `q <= 8` | **`> 99%`** |
| non-spinning and spinning eccentric, small or positively aligned spins | **`> 97%`** |

**`97%` is a mismatch of `3e-2`.** Against `1 - M <~ 1/SNR^2` from
`waveform_accuracy_requirements.md` that is adequate to `SNR 5.8`, so **this is a detection
statement, not a parameter-estimation statement**, and the paper frames it as one.

Then the cost of ignoring eccentricity:

- Current templated LVK searches lose **more than `10%` of optimal SNR for about `20%` of
  all eccentric sources**.
- For eccentric sources with `q >= 4`, that becomes a **`25%` loss in detection rate**.
- Next-generation detectors will see eccentric sources **up to `10%` louder** than
  quasi-circular ones.

## The two loss figures are the same statement

`fitting_factor_and_detection_rate.md` derives that detection rate scales as `F^3`, because
range scales as the fitting factor and volume as its cube. **[verified]** that `P25`'s two
independently quoted numbers are that law:

```
F = 0.90   ->   F^3 = 0.729   ->   27.1 % rate loss     (against 25 % reported)
inverting 25 % rate loss  ->  F = 0.75^(1/3) = 0.909   ->   9.1 % SNR loss
```

**A `10%` SNR loss and a `25%` detection-rate loss are one number, quoted twice**, and they
agree to two percentage points. Nothing in either paper says this; it follows from the cube
law and confirms the internal consistency of the abstract.

**The `q >= 4` restriction is the informative part.** The rate penalty is worse at
asymmetric mass ratio because that is where the sub-dominant harmonics `P25` adds carry
more of the signal, so a bank missing both eccentricity and higher modes loses twice.

## Assumptions and domain of validity

1. **Circularisation before merger.** Stated above; it is the design.
2. **Moderate eccentricity.** `H18` validates to `e0 <~ 0.2` ten orbits before merger.
   Nothing here extends to the `e ~ 0.9` LISA massive-binary regime that
   `skills/ideas/waveform_modelling/eccentric_precessing_binaries.md` records.
3. **No precession.** `P25` adds spin, and reports its eccentric matches for **small or
   positively aligned** spins. Precessing eccentric binaries are not covered.
4. **`H18`'s merger is machine learning trained on quasi-circular NR**, so it inherits the
   quasi-circular training set's coverage, and
   `the_dimensionality_wall_in_surrogate_training.md` applies to it.
5. **The `e0` bounds are quoted at `10 Hz`.** An eccentricity without its reference
   frequency is not a number; see `eccentric_surrogates_and_the_radial_phase.md`.
6. **The cube law assumes a range-limited, uniform-density population.**
   `fitting_factor_and_detection_rate.md` records where it does not apply, and the
   agreement above is evidence the paper's population is in that regime, not proof.

## Failure modes

1. **Using the model where the binary has not circularised.** The merger is quasi-circular
   by construction and nothing in the output flags this.
2. **Reading the `e0` bounds as measurements of those events' eccentricities.** They are
   bounds on what the analysis could have distinguished.
3. **Quoting a `97%` match as parameter-estimation accuracy.** It is `SNR 5.8` accuracy.
4. **Treating the eccentricity-spin degeneracy as a small-parameter effect.** `H18` puts
   misclassification at `e0 ~ 0.1`, which is not small.
5. **Carrying the `25%` rate loss to symmetric binaries.** It is quoted for `q >= 4`.
6. **Comparing an `e0` from this model to an `e0` from another** without reconciling both
   the definition and the reference frequency.
7. **Assuming higher modes and eccentricity are separable improvements.** At `q >= 4` they
   are not, which is the reason `P25` adds them together.
8. **Reading "detectable up to 10% louder in 3G" as a sensitivity gain.** It is eccentric
   sources emitting more power in band, not the detector improving.

## Boundary of this source

This file takes the model architecture, the circularisation assumption, the event
eccentricity bounds and the degeneracy statement from `H18`, and the accuracy figures and
search-loss figures from `P25`. Not used: the PN, self-force and perturbation-theory
ingredient list in detail, the `Einstein Toolkit` simulation catalogue itself, the
comparisons against contemporary EOB and phenomenological models in the quasi-circular
limit, and the higher-multipole search discussion in `H18`'s appendix.

## Source

`H18`: Huerta, E. A., Moore, C. J., Kumar, P., George, D., Chua, A. J. K. *et al.* (2018).
"Eccentric, nonspinning, inspiral, Gaussian-process merger approximant for the detection
and characterization of eccentric binary black hole mergers." *Physical Review D* **97**,
024031. arXiv:1711.06276v2. **Open access preprint.**

`P25`: Paul, K., Maurya, A., Henry, Q., Sharma, K., Satheesh, P. *et al.* (2025).
"ESIGMAHM: An Eccentric, Spinning inspiral-merger-ringdown waveform model with Higher Modes
for the detection and characterization of binary black holes." *Physical Review D* **111**,
084074. arXiv:2409.13866v2. **Open access preprint.**

The cube law is `fitting_factor_and_detection_rate.md`, sourced there independently.

Software: no package under `skills/software/` implements ENIGMA or ESIGMA.
`skills/software/gw_eccentricity/` is the standardised eccentricity estimator that makes
the `e0` figures above comparable across models.
