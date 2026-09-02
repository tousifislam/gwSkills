---
id: alignment-window-dependence
title: The phase disagreement between two models is partly a choice of where you aligned them
domain: waveform_modeling
version: 0.1.0
severity: medium
tempting_inference: These two models disagree by 2.2 radians at merger, therefore their intrinsic disagreement is 2.2 radians.
requires: [mismatch-in-practice, hybridisation-and-the-length-of-a-simulation, taylor-approximants]
software: [pycbc, lalsuite, gwtools]
sources: [derived]
checks: scripts/check_waveform_pitfalls.py
---

## Tempting inference

```
premise      I aligned the two waveforms and plotted dphi(t)
premise      the curve reaches 2.2 radians before merger
conclusion   therefore the models disagree by 2.2 radians
                                             ^ under an alignment you chose
```

## Why it is wrong

Aligning two waveforms means fitting and removing a constant phase offset and a time
offset, two parameters that are not physical: a gravitational-wave signal is defined up to
them. **The fit has to be performed over some window, and the residual depends on which
window**, because the two models' phase difference is not a straight line, so removing a
straight line fitted early leaves a different residual than one fitted late.

**Neither answer is wrong. The number is simply not unique**, and quoting it without the
window is quoting one of a family.

## The demonstration

`IMRPhenomD` against `SEOBNRv4`, equal mass `20 + 20` solar masses, non-spinning, from
`20` Hz. A constant phase and a time shift are fitted on a window and removed, then the
residual phase difference is evaluated over the whole inspiral: **[verified]**

| alignment window | max residual `|dphi|` |
|---|---|
| early | `2.22` rad |
| middle | `1.58` rad |
| near merger | `1.56` rad |

**A spread of `1.4` from a free choice**, on the same two models, the same parameters and
the same data.

The spread is modest here **because the alignment removes two parameters honestly.** A
comparison that removes only a constant phase, which is a common shortcut, produces a far
larger and far more window-dependent number, and the difference between the two procedures
is bigger than the difference between the models.

## Symptoms

- A phase-difference plot with no statement of the alignment window.
- Two groups quoting different disagreements between the same two models.
- A disagreement that grows monotonically from the alignment window outward, which is the
  signature of the residual being dominated by the fit rather than by the physics.
- An alignment window chosen after seeing the result.

## Correct practice

- **State the alignment window, and that both a phase and a time offset were removed.**
  Without both, the number is not comparable to anyone else's.
- Prefer a comparison that needs no alignment at all: a mismatch maximises over exactly
  these two parameters by construction, which is one of the reasons it is used.
- If the phase difference is the quantity of interest, quote it against a stated frequency
  or a stated cycle count, not against a stated time.
- Check the sensitivity by aligning on two different windows and reporting the spread,
  which costs nothing and bounds the arbitrariness.

## Related

[[hybridisation-and-the-length-of-a-simulation]] is the same operation performed for a
different purpose, joining a numerical waveform to an analytic one, and the window
dependence there propagates into the hybrid rather than into a plot.

## Sources

Derived here, reproduced by `scripts/check_waveform_pitfalls.py`.
