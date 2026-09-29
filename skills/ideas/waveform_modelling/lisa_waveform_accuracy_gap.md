---
id: lisa-waveform-accuracy-gap
title: The gap between LISA's accuracy requirement and today's best waveforms is a factor of a thousand, and none of it is physics
domain: waveform_modelling
version: 0.1.0
status: open
maturity: established-open-problem
origin_type: white-paper
statement_strength: community-consensus
question: Can waveform models reach the mismatch a signal-dominated millihertz detector needs, when the requirement scales as the inverse square of a signal-to-noise ratio that is forty times larger than anything measured so far?
requires: [waveform-accuracy-requirements, lisa-analysis-regime, catalogue-error-budgets, surrogates-and-the-numerical-relativity-error-floor, mismatch-in-practice]
possible_routes: [longer and more accurate numerical relativity, second-order self-force, post-Minkowskian input to effective one body, reparameterised surrogates, marginalising over model error rather than removing it]
software: [gwsurrogate, pyseobnr, lalsuite, sxs]
sources: [arXiv:2311.01300]
checks: scripts/check_accuracy_gap.py
---

## Question

How much more accurate does a waveform model have to become, and is the shortfall a
modelling problem at all?

## Why it matters

Beyond-GR tests, black hole spectroscopy, cosmology with massive black hole binaries and
the global fit all assume a general-relativistic template accurate enough that what is
left over is signal. If the template is not that accurate, a residual is
indistinguishable from a discovery.

## The size of the gap

[[waveform-accuracy-requirements]] gives the criterion, `1 - M <~ 1/(N_s rho^2)`. Against
the current state:

| | SNR | mismatch target | as an rms dephasing |
|---|---|---|---|
| Ground-based today, single loud event | `25` | `1.6e-3` | `5.7e-2` rad |
| LISA MBHB, single source | `1000` | `1.0e-6` | `1.4e-3` rad |
| LISA MBHB, `10` sources stacked | `1000` | `1.0e-7` | `4.5e-4` rad |
| What numerical relativity delivers | | `1.0e-4` | `1.4e-2` rad |

The `1e-4` is the truncation-error mismatch of the SXS catalogue recorded in
`skills/knowledge/10_numerical_relativity/catalogue_error_budgets.md`, and
[[surrogates-and-the-numerical-relativity-error-floor]] establishes that the best
surrogates now sit *at* it rather than above it. It is a floor, not a current best effort.

The same number is `16` times better than ground-based analysis needs and `1000` times
worse than LISA needs.

The two targets differ by `16000`, and

```
1.6e-3 / 1.0e-7  =  (1000/25)^2  x  10  =  1600 x 10  =  16000
```

to machine precision. The first factor is the signal-to-noise ratio squared, the second
the number of stacked sources; neither is a statement about gravity. Because the
criterion goes as `rho^-2`, a louder detector turned a technique `16` times better than
needed into one `1000` times worse than needed, with no change to the models.

In phase the gap is `31.6`, the square root of `1000`. Mismatch is quadratic in the
dephasing, so an order of magnitude in mismatch is only a factor of three in the modelled
quantity.

Checked in `scripts/check_accuracy_gap.py`: `check_the_two_requirements`,
`check_the_same_floor_passes_one_and_fails_the_other`,
`check_the_gap_is_entirely_snr_and_stacking`, `check_the_gap_is_thirty_two_in_phase`.

## What is established

- [[waveform-accuracy-requirements]]: the criterion and the `1e-7` figure.
- [[lisa-analysis-regime]]: why the contamination channel exists, and why a
  frequency-domain mismatch inherits a stationarity assumption that LISA breaks.
- [[catalogue-error-budgets]]: where `1e-4` comes from, and that it is dominated by
  truncation rather than extraction.
- [[mismatch-in-practice]]: `pycbc.filter.match` has a discrete-grid floor near `1.7e-3`.
  A target of `1e-7` is four orders of magnitude below what the standard tool reports at
  default settings, so the gap cannot be measured without changing how mismatch is
  measured (`check_the_target_is_below_the_standard_tool_floor`).

## What is missing

1. **A simulation error budget at `1e-7`.** No binary-black-hole waveform has a
   demonstrated *error* at that level, as distinct from a waveform quoted to that level.
   The error bar itself has to be established first.
2. **A way to measure mismatch at `1e-7`.** See [[mismatch-in-practice]]. The tooling
   floor is above the target.
3. **A criterion that is not conservative.** The white paper says these thresholds are
   likely much too conservative for many applications, and that general conclusions about
   systematic bias cannot be drawn. The `1e-7` may be the wrong number, and the right one
   has not been produced. That is a research problem in its own right and arguably cheaper
   than closing a factor of `1000`.

## Possible routes

| Route | What it must overcome |
|---|---|
| Longer, more accurate simulations | Truncation error falls as a power of resolution; `1000` in mismatch is `31.6` in phase and a very large cost |
| Second-order self-force | Only helps at small mass ratio; see [[second-order-self-force-waveforms]] |
| Post-Minkowskian input to EOB | [[post-minkowskian-eob-waveforms]] exists; whether it improves the strong field is unsettled |
| Reparameterisation | [[surrogates-and-the-numerical-relativity-error-floor]] records `50` times bought with no new simulations, which is `1.6 %` of the gap |
| Marginalise instead of remove | Changes the problem from modelling to inference; see [[waveform-error-marginalization]] |

The decomposition argues for the last row. If the gap is entirely `rho^2` and not physics,
a route that stops fighting `rho^2` deserves more than its current share of the effort.

The reparameterisation row is checked in `scripts/check_accuracy_gap.py`:
`check_reparameterisation_covers_a_fiftieth_of_the_gap`.

## How you would know you succeeded

A binary-black-hole waveform, generic in spin and mass ratio, with a demonstrated mismatch
error below `1e-6` against an independent solution of the same problem, measured by a
method whose own floor is below that.

## Epistemic status

The criterion, the `1e-7` figure and its conservatism are the white paper's
[community-consensus]. Derived here, not in the white paper: the decomposition of the gap
into `(1000/25)^2 x 10`, the observation that no factor in it is physics, the `31.6` in
phase, and the argument that this reweights marginalisation against modelling.

## Sources

LISA Consortium Waveform Working Group (2023). *Waveform Modelling for the Laser
Interferometer Space Antenna*. arXiv:2311.01300. Open access. Sec. 3.2.
