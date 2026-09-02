---
id: binary-pulsar-tests
title: The Hulse-Taylor test stopped improving in the 1990s, and the limit is astrometry
layer: 09_tests_of_general_relativity
version: 0.1.0
maturity: provisional
primary_source: Freire & Wex (2024), Living Rev. Relativ. 27, 5, arXiv:2407.16540
source_equations: ["35", "44"]
requires:
  - testing-strategy-and-theory-requirements
used_by: []
checks:
  - scripts/check_pulsars.py
---

## Purpose

`references/sources.md` records "Pulsar-timing tests" as still needed, and
`skills/knowledge/02_binary_dynamics/peters_mathews_enhancement.md` already reproduces the
Hulse-Taylor orbital decay from first principles with no free parameters. **What that
file cannot say is how well the agreement is known**, and the answer turns out to be a
statement about distance rather than about timing.

## The parameters that make the test

A binary pulsar's timing yields post-Keplerian parameters, each an independent function of
the two masses under a given theory. Measuring three overdetermines the system and tests
the theory. The first three measured, in the Hulse-Taylor pulsar, were the periastron
advance `omegadot`, the time-dilation term `gamma`, and the orbital decay `Pbdot`.

**The periastron advance is the cleanest and it is fully derivable.** At 1PN,

```
omegadot  =  3 ( Pb / 2 pi )^(-5/3)  ( T_sun M )^(2/3)  /  ( 1 - e^2 )
```

**[verified]** against both systems:

| | `Pb` | `e` | `M` | derived | published |
|---|---|---|---|---|---|
| Hulse-Taylor | `7.752 h` | `0.617` | `2.83` | `4.227 deg/yr` | `4.2` |
| **Double Pulsar** | `2.454 h` | `0.088` | `2.587` | `16.903 deg/yr` | `16.9` |

Both to three figures, from the masses and the orbit alone.

**The Double Pulsar's factor of `4.0` comes from three competing pieces**
**[verified]**: the shorter period buys `6.80`, the smaller mass costs `0.94`, and the
**lower** eccentricity costs `1.60`, because `omegadot` carries `1/(1-e^2)` and
Hulse-Taylor's `e = 0.62` inflates it. A more circular orbit is less favourable for this
particular parameter, which is the opposite of the usual intuition.

## The test that stopped improving

`FW` state it plainly: testing gravitational-wave emission with the Hulse-Taylor system
"has stagnated at around `0.3 %` (95% C.L.) for some time", **despite the increasing
timing baseline and precision**.

The reason is structural. The observed orbital decay is not the intrinsic one:

```
Pbdot_obs  =  Pbdot_int  +  Pbdot_Gal  +  Pbdot_Shk
```

The Galactic term is the differential acceleration between the solar system and the
pulsar, which needs the pulsar's position in the Galaxy and a potential model. The
Shklovskii term is kinematic, `Pb mu^2 d / c`. **Both are proportional to the distance**,
and `FW` name exactly this: "lack of precise knowledge of the second and third terms
limits the precision of the measurement of `Pbdot_int`".

**So the test is astrometry limited.** More timing improves `Pbdot_obs` and does nothing
for the subtraction, and the floor sits where the distance uncertainty puts it. That is
the general shape of a null test in which the observable is a small residual: the error
budget is dominated by whatever you must remove, not by what you measure.

## What being ten times closer buys

`FW` give the resolution. The Double Pulsar is about ten times nearer, so a direct
parallax gives `735 +/- 60 pc`, an `8.2 %` distance **[verified]**, and the extrinsic
terms can be subtracted well enough not to limit the test. The result, `FW` Eq. (44):

```
Pbdot_int / Pbdot_GR  =  0.999963 ( 63 )
```

**A `0.0063 %` test of gravitational-wave damping**, `48` times tighter than the
Hulse-Taylor value **[verified]**, and the entire difference is that the distance is
known.

**Set against the rest of this repository's error budgets** that is a remarkable number.
`skills/knowledge/11_multimessenger/gw170817_and_the_speed_of_gravity.md` records the tightest
bound here as `4e-16`, from a lever arm of `1e15` seconds. The Double Pulsar's `6e-5` is
achieved on a `2.5`-hour orbit observed for two decades, and it tests something different:
not the propagation speed but the **emission rate**, which is the quadrupole formula
itself.

## Why pulsars test what interferometers cannot

`FW` list the regimes pulsars uniquely reach, and two are worth carrying:

**Dipole radiation.** Pulsar-white dwarf binaries are strongly asymmetric in compactness,
and many alternative theories predict dipolar emission for exactly that configuration.
`skills/knowledge/09_tests_of_general_relativity/parametrized_post_einsteinian_framework.md`
places dipole radiation at `-1 PN`, and a negative post-Newtonian order is best
constrained by a **wide, slow** system, which is a pulsar binary and not a merger.

**The strong-field equivalence principle.** A pulsar in a hierarchical triple gave "by far
the most precise confirmation of the strong-field version of the universality of free
fall". No merger tests that at all.

**So the two probes are complementary in the direction the post-Newtonian axis
predicts**: interferometers see the high-frequency, high-velocity end where positive
post-Newtonian orders dominate, and pulsars see the low-frequency end where negative
orders do.

## Inputs and output

Input: pulse arrival times over years, plus a distance and a Galactic potential model.
Output: post-Keplerian parameters and a mass-mass consistency test. **The distance is an
input to the gravitational-wave test and not an output of the timing**, except where a
parallax is measurable, which is the whole content of the Double Pulsar's advantage.

## Assumptions and domain of validity

The `omegadot` formula is 1PN; the Double Pulsar's precision now requires higher orders
and, `FW` note, even a mass-loss term that is negligible elsewhere. The masses quoted are
themselves derived assuming general relativity, so the mass-mass diagram is a consistency
test rather than an independent measurement of each. The `0.3 %` and `0.0063 %` figures
are as of the review.

## Conventions

`T_sun = G Msun / c^3 = 4.925490947e-6 s`. `Pb` is the orbital period, `e` the
eccentricity, `M` the total mass in solar units. Percentages are fractional agreement with
general relativity. `FW` denotes Freire & Wex.

## Failure modes

1. **Expecting more timing to improve the Hulse-Taylor gravitational-wave test.** It has
   not for decades, and it will not: the limit is the distance.
2. **Assuming a more eccentric orbit always gives a stronger test.** For `omegadot` it
   does, through `1/(1-e^2)`; for `Pbdot` it does too, but for the *overall* test the
   Double Pulsar wins on period and on distance despite being nearly circular.
3. **Comparing the pulsar and interferometer bounds directly.** They constrain different
   things at different post-Newtonian orders.
4. **Taking the pulsar masses as model independent.** They are inferred assuming general
   relativity from the same parameters the test uses.
5. **Neglecting the Galactic acceleration term.** It is not smaller than the Shklovskii
   term; `FW` say it generally dominates the second term.
6. **Using a distance from a dispersion-measure model for this purpose.** Those carry
   tens of percent, which is exactly the size of the effect being subtracted.
7. **Assuming pulsars are superseded by interferometers.** They hold the best strong-field
   equivalence-principle and dipole-radiation bounds, neither of which a merger reaches.

## Boundary of this source

`FW` is a `41000`-word review of the whole field, and this file uses its Secs. 3.5.1, 4.1
and 4.2. **Its treatment of alternative-theory constraints theory by theory, of the
strong-field equivalence-principle tests, of pulsar-timing arrays, of the timing formalism
itself, and of the many pulsar-white dwarf systems is outside this file.** The dipole
radiation bounds in particular would connect directly to
`parametrized_post_einsteinian_framework.md`'s `-1 PN` entry and are not developed here.

## Source

Freire, P. C. C. and Wex, N. (2024). "Gravity experiments with radio pulsars."
*Living Rev. Relativ.* **27**, 5. arXiv:2407.16540. Secs. 3.5.1, 4.1, 4.2, Eqs. (35),
(44). **Open access.** See `references/sources.md`.
