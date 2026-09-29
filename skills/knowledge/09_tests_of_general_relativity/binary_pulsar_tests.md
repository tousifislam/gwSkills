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

The Hulse-Taylor test of gravitational-wave damping has stagnated at `0.3 %` because
the Galactic and Shklovskii corrections scale with distance; the Double Pulsar, with a
parallax distance, reaches `0.0063 %` [`FW` Eq. (44)]. The Hulse-Taylor decay itself
is reproduced in `skills/knowledge/02_binary_dynamics/peters_mathews_enhancement.md`;
`references/sources.md` lists "Pulsar-timing tests" as still needed.

## The post-Keplerian parameters

A binary pulsar's timing yields post-Keplerian parameters, each an independent function of
the two masses under a given theory. Measuring three overdetermines the system and tests
the theory. The first three measured, in the Hulse-Taylor pulsar, were the periastron
advance `omegadot`, the time-dilation term `gamma`, and the orbital decay `Pbdot`.

The periastron advance is the cleanest and is fully derivable. At 1PN,

```
omegadot  =  3 ( Pb / 2 pi )^(-5/3)  ( T_sun M )^(2/3)  /  ( 1 - e^2 )
```

Against both systems:

| | `Pb` | `e` | `M` | derived | published |
|---|---|---|---|---|---|
| Hulse-Taylor | `7.752 h` | `0.617` | `2.83` | `4.227 deg/yr` | `4.2` |
| Double Pulsar | `2.454 h` | `0.088` | `2.587` | `16.903 deg/yr` | `16.9` |

Both agree to three figures, from the masses and the orbit alone.

The Double Pulsar's factor of `4.0` decomposes into three pieces: the shorter period
gives `6.80`, the smaller mass `0.94`, and the lower eccentricity `1.60` against it,
because `omegadot` carries `1/(1-e^2)` and Hulse-Taylor's `e = 0.62` inflates it. For
this parameter a more circular orbit is less favourable.

Checked in `scripts/check_pulsars.py`: `check_the_periastron_advance_is_reproduced_for_both_systems`,
`check_the_double_pulsars_advantage_decomposes_into_three_factors`.

## The Hulse-Taylor limit is astrometric

`FW`: testing gravitational-wave emission with the Hulse-Taylor system
"has stagnated at around `0.3 %` (95% C.L.) for some time", despite the increasing
timing baseline and precision.

The observed orbital decay is not the intrinsic one:

```
Pbdot_obs  =  Pbdot_int  +  Pbdot_Gal  +  Pbdot_Shk
```

The Galactic term is the differential acceleration between the solar system and the
pulsar, which needs the pulsar's position in the Galaxy and a potential model. The
Shklovskii term is kinematic, `Pb mu^2 d / c`. Both are proportional to the distance,
and `FW`: "lack of precise knowledge of the second and third terms
limits the precision of the measurement of `Pbdot_int`".

More timing improves `Pbdot_obs` but not the subtraction, and the floor sits where the
distance uncertainty puts it. In any null test whose observable is a small residual,
the error budget is dominated by what must be removed.

Checked in `scripts/check_pulsars.py`: `check_the_limit_is_the_distance_not_the_timing`.

## The Double Pulsar distance

The Double Pulsar is about ten times nearer, so a direct parallax gives
`735 +/- 60 pc`, an `8.2 %` distance, and the extrinsic terms can be subtracted well
enough not to limit the test. `FW` Eq. (44):

```
Pbdot_int / Pbdot_GR  =  0.999963 ( 63 )
```

This is a `0.0063 %` test of gravitational-wave damping, `48` times tighter than the
Hulse-Taylor value, and the difference comes from the known distance.

For comparison, `skills/knowledge/11_multimessenger/gw170817_and_the_speed_of_gravity.md`
records the tightest bound in the knowledge base as `4e-16`, from a lever arm of
`1e15` seconds. The Double Pulsar's `6e-5` comes from a `2.5`-hour orbit observed for
two decades, and it tests the emission rate, the quadrupole formula itself, rather than
the propagation speed.

Checked in `scripts/check_pulsars.py`: `check_the_gravitational_wave_test_improved_by_fifty_times`.

## Why pulsars test what interferometers cannot

Two of the regimes `FW` list as unique to pulsars:

**Dipole radiation.** Pulsar-white dwarf binaries are strongly asymmetric in compactness,
and many alternative theories predict dipolar emission for that configuration.
`skills/knowledge/09_tests_of_general_relativity/parametrized_post_einsteinian_framework.md`
places dipole radiation at `-1 PN`, and a negative post-Newtonian order is best
constrained by a wide, slow system: a pulsar binary, not a merger.

**The strong-field equivalence principle.** A pulsar in a hierarchical triple gave "by far
the most precise confirmation of the strong-field version of the universality of free
fall". No merger tests that.

The two probes are complementary along the post-Newtonian axis: interferometers see the
high-frequency, high-velocity end where positive post-Newtonian orders dominate, and
pulsars see the low-frequency end where negative orders do.

Checked in `scripts/check_pulsars.py`: `check_the_pulsar_and_interferometer_bounds_test_different_things`.

## Inputs and output

Input: pulse arrival times over years, plus a distance and a Galactic potential model.
Output: post-Keplerian parameters and a mass-mass consistency test. The distance is an
input to the gravitational-wave test, not an output of the timing, except where a
parallax is measurable, which is the Double Pulsar's advantage.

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
   not for decades, because the limit is the distance.
2. **Assuming a more eccentric orbit always gives a stronger test.** It helps `omegadot`,
   through `1/(1-e^2)`, and `Pbdot` too, but the nearly circular Double Pulsar wins overall
   on period and distance.
3. **Comparing the pulsar and interferometer bounds directly.** They constrain different
   things at different post-Newtonian orders.
4. **Taking the pulsar masses as model independent.** They are inferred assuming general
   relativity from the same parameters the test uses.
5. **Neglecting the Galactic acceleration term.** `FW` say it generally dominates the
   Shklovskii term.
6. **Using a distance from a dispersion-measure model for this purpose.** Those carry
   tens of percent, the size of the effect being subtracted.
7. **Assuming pulsars are superseded by interferometers.** They hold the best strong-field
   equivalence-principle and dipole-radiation bounds, neither of which a merger reaches.

## Boundary of this source

`FW` is a `41000`-word review of the whole field; Secs. 3.5.1, 4.1 and 4.2 are used here.
Its treatment of alternative-theory constraints theory by theory, of the
strong-field equivalence-principle tests, of pulsar-timing arrays, of the timing formalism
itself, and of the many pulsar-white dwarf systems is not used. The dipole
radiation bounds would connect to
`parametrized_post_einsteinian_framework.md`'s `-1 PN` entry and are not developed.

## Source

Freire, P. C. C. and Wex, N. (2024). "Gravity experiments with radio pulsars."
*Living Rev. Relativ.* **27**, 5. arXiv:2407.16540. Secs. 3.5.1, 4.1, 4.2, Eqs. (35),
(44). Open access. See `references/sources.md`.
