---
id: exotic-compact-objects
title: The clean signature of an exotic compact object is a number that is exactly zero for a black hole
domain: fundamental_physics
version: 0.1.0
status: open
maturity: active-research
origin_type: white-paper
statement_strength: community-identified-opportunity
question: Which observable distinguishes a black hole from a horizonless object without assuming a specific model of the object?
requires: [vanishing-tidal-love-numbers, effacement-and-tidal-effects, tidal-phase-and-the-love-number, horizon-tests, definition-of-a-black-hole, superradiance]
possible_routes: [tidal deformability measurement, tidal heating and horizon absorption, multipole structure beyond the quadrupole, ergoregion instability constraints]
software: [lalsuite, bhptoolkit, qnm]
sources: [arXiv:2205.01597]
checks: scripts/check_logarithmic_wall.py
---

## Question

**Is there a model-independent discriminator, or does every test require assuming what the
alternative is?**

## Why it matters

Most beyond-GR tests constrain a parameter in a theory. **The Love number is different: it
is exactly zero in general relativity**, so any non-zero measurement is a detection rather
than a bound, and it does not require naming the alternative in advance. Null results with
that structure are rare and worth identifying precisely.

## The size of the gap

**What makes the test clean.** [[vanishing-tidal-love-numbers]] establishes that the tidal
Love numbers of a Kerr black hole vanish identically, not approximately.
[[effacement-and-tidal-effects]] establishes why: the internal structure of a compact body
decouples from its orbital dynamics until the tidal terms enter, at **5PN** order.
[[tidal-phase-and-the-love-number]] gives the phase term.

**What makes it hard, in two independent ways.**

1. **It enters at 5PN.** A high positive PN order means the effect is strongest at *high*
   frequency, late in the inspiral, where there are fewest cycles. This is the exact
   opposite of the environmental effects of
   [[environmental-effects-in-waveforms]], which enter at negative PN order and are
   strongest where the cycles are.
2. **The signature is logarithmically suppressed.** [[horizon-tests]] establishes that an
   object with a surface at `epsilon` has a Love number going as `1/|ln epsilon|`, so a
   thirty-order improvement in `epsilon` buys a factor of `4` **[verified]**.

**Those two facts pull against each other in a useful way.** The first says the
measurement is hard. **The second says that if you make it at all, you constrain
`epsilon` enormously**, because the bound on `epsilon` is exponential in the bound on the
Love number. **A factor of `2` improvement in a Love number measurement squares the bound
on `epsilon`** **[verified]**. Bounds of `1e-20` and `1e-40` are the same measurement to
within a factor of two, which is [[horizon-tests]]'s point read forwards rather than
backwards.

## What is missing

1. **A measurement at all.** No black-hole-mass system has had its Love number measured
   to useful precision, because the 5PN term is small where the cycles are few.
2. **The multipole structure beyond the quadrupole.**
   [[multipolar-no-hair-test]] frames the general version, and it is a different
   discriminator with a different suppression that nobody has compared against this one.
3. **The ergoregion instability bound.** [[superradiance]] establishes that a horizonless
   object with an ergoregion is unstable. **That is arguably a stronger constraint than any
   waveform measurement, and it is theoretical rather than observational**, so it is often
   left out of observational papers where it belongs.

## Possible routes

- **Tidal deformability**, exponentially powerful in `epsilon` and weak in signal.
- **Tidal heating**, which [[horizon-tests]] argues is the non-logarithmic channel and is
  the strongest untaken route.
- **Multipole structure**, via [[multipolar-no-hair-test]].
- **Theoretical exclusion via the ergoregion instability**, which costs no observing time.

## How you would know you succeeded

A Love number measurement on a binary black hole with an error bar small enough to exclude
zero, or to place a bound. **Note that "consistent with zero" is the expected outcome and
is a real result**, since the prediction is exact.

## Epistemic status

Exotic compact objects and horizon tests are named by the LISA fundamental physics white
paper [**community-identified-opportunity**]. The vanishing Love number and the 5PN
entry point are established in `skills/knowledge/`. **The contrast with negative-PN
environmental effects, the observation that exponential sensitivity of the `epsilon` bound
is the same fact as logarithmic insensitivity of the observable, and the point that the
ergoregion instability belongs in the observational comparison are derived here.**

## Sources

Arun, K. G. *et al.* (2022). arXiv:2205.01597. **Open access.**
