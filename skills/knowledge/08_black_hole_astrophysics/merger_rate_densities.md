---
id: merger-rate-densities
title: A factor of two in chirp mass is a factor of six in volume, which is why the rate and the mass function cannot be separated
layer: 08_black_hole_astrophysics
version: 0.1.0
maturity: provisional
primary_source: Mandel & Broekgaarden (2022), Living Rev. Relativ. 25, 1, arXiv:2107.14239
source_equations: []
requires: []
used_by: []
checks:
  - scripts/check_rates.py
---

## Purpose

`references/sources.md` records "Merger rates and population synthesis" as still needed,
with the warning that the layer's 2018 numbers should not be used. **This file does not
supply a rate**, because the reviewed literature spans orders of magnitude and any single
number would be stale before it was useful. It supplies the two things that do not go
stale: **why the rate is hard to measure, and how to convert between the units it is
quoted in.**

## Why a total rate is not a measurement

`MB` state the difficulty: "the detection rate is a sensitive function of mass, with more
massive binaries typically providing higher-amplitude gravitational-wave signals that can
be detected through a greater volume. Therefore, inferring the total merger rate relies on
simultaneously measuring the mass distribution."

**That is quantitative.** Signal-to-noise scales as `Mc^(5/6)/D` at fixed band, so the
horizon distance goes as `Mc^(5/6)` and the accessible volume as `Mc^(5/2)`
**[verified]**:

| chirp mass factor | horizon | **volume** |
|---|---|---|
| `1.5` | `1.40` | `2.76` |
| **`2`** | `1.78` | **`5.66`** |
| `3` | `2.50` | `15.6` |

**A factor of two in chirp mass is a factor of `5.7` in the volume you see it in.** So a
detected catalogue is weighted by `Mc^(5/2)` relative to the underlying population, and
undoing that weighting requires knowing the mass function, which requires the catalogue.
The rate and the mass distribution are one inference, and `MB` record that the total
binary black hole rate remains uncertain "at the factor of two level" for this reason.

This is the same denominator problem
`skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md` is about,
in the form it takes when the quantity of interest is a rate rather than a shape.

**The escape is to stop asking for a total.** `MB` note that restricting to a narrow mass
band removes the weighting, and quote the `20` to `30 Msun` black hole rate as
`1.5` to `5.3` and `3.7 (+1.6, -1.1)` `Gpc^-3 yr^-1` from two analyses. **A banded rate is
a measurement; a total rate is a measurement plus a model.**

## The unit conversions, and the factor that hides in them

Rates appear in the literature in at least four units, and `MB` give the conversions they
use. Carrying them explicitly **[verified]**:

```
1.17e-2  Milky Way equivalent galaxies per Mpc^3   =  1.17e7 per Gpc^3
1.7e10   solar blue-light luminosities per MWEG
1.06e5   Gpc^-3 yr^-1                              local core-collapse supernova rate
```

So a rate of `R` per MWEG per Myr becomes `R x 1.17e1 Gpc^-3 yr^-1` **[verified]**, and a
rate quoted as a fraction `f` of core collapses becomes `f x 1.06e5 Gpc^-3 yr^-1`.

**The `Myr` is where the errors happen.** The historical binary-neutron-star literature
quotes rates per MWEG per Myr, and the modern literature per `Gpc^3` per year; the
conversion is a factor of `11.7`, and getting the time unit wrong is a further `1e6`.
`MB` also warn that "such simple re-scalings do not account for the dependence of merger
rates on the star formation history and metallicity", so the conversions are
bookkeeping and not astrophysics.

## From a rate density to a number of detections

```
N  =  R  x  V  x  T  x  duty cycle
```

with `V` the sensitive volume of
`skills/knowledge/11_multimessenger/counterpart_searches_and_the_galaxy_count.md`. Because that
file establishes `V ~ D^3`, the two uncertainties enter very differently
**[verified]**:

| | uncertainty | effect on `N` |
|---|---|---|
| rate density `R` | factor of `2` | factor of `2` |
| sensitive distance `D` | factor of `2` | **factor of `8`** |

**A detector upgrade beats a rate revision.** That asymmetry is why sensitivity
improvements dominate detection forecasts, and it is the same cube that makes
`skills/knowledge/12_machine_learning/the_mlgwsc_benchmark.md`'s factor of `1.4` in distance a
factor of `2.7` in events.

## Redshift, which the local rate does not carry

`MB` caution that local rates "could be up to an order of magnitude larger at higher
redshifts", and that redshift evolution is now supported by the data. **A local rate
density is therefore not a forecasting tool for a detector that reaches past `z ~ 0.5`**,
and the `z = 0` value that population papers quote is a model evaluated at zero, not a
measurement at zero.

## Inputs and output

Input: a detected catalogue, a sensitivity model, and an assumed mass distribution.
Output: a rate density with an uncertainty that is partly the model's.
**Every rate in the reviewed literature is conditional on a population model**, and `MB`
tabulate them with the model named for that reason.

## Assumptions and domain of validity

The `Mc^(5/2)` scaling is the leading-order chirp result at fixed frequency band and
ignores the high-mass turnover where the signal moves out of band, which flattens and
eventually reverses it above a few hundred solar masses. The conversions are `MB`'s and
carry their stated caveats. No rate value is quoted here beyond the banded example,
deliberately.

## Conventions

Rate densities are per unit comoving volume per unit **source** time at `z = 0`, in
`Gpc^-3 yr^-1`. `MWEG` is a Milky Way equivalent galaxy. `Mc` is the chirp mass. `MB`
denotes Mandel & Broekgaarden.

## Failure modes

1. **Quoting a total merger rate without the assumed mass distribution.** The total is a
   model-dependent extrapolation weighted by `Mc^(5/2)`.
2. **Converting per-MWEG-per-Myr rates by eye.** The factor is `11.7`, and the time unit
   is another `1e6`.
3. **Using a `z = 0` rate to forecast a deep survey.** It can be an order of magnitude low
   at higher redshift.
4. **Treating a rate uncertainty and a sensitivity uncertainty as comparable.** The second
   enters cubed.
5. **Comparing rate estimates across papers without their population models.** `MB`
   tabulate the model with each entry precisely because they are not comparable otherwise.
6. **Reading the banded `20` to `30 Msun` rate as the total.** It is the part that can be
   measured without a mass-function assumption.
7. **Assuming population-synthesis predictions bracket the truth.** `MB` show the
   theoretical range is wider than the observational one, so the observations now
   constrain the models rather than the reverse.

## Boundary of this source

`MB` is a compilation: three tables of published rate estimates for the three binary
classes, with the electromagnetic constraints from Galactic pulsars and short gamma-ray
bursts alongside. **This file takes its framing, its unit conversions and one banded
number, and deliberately takes no rate value**, because the tables are versioned data that
this repository would only make stale. Anyone needing a rate should read the tables, which
are maintained on Zenodo. The formation-channel physics behind the predictions is layer
08's other files and `MB` Sects. 5 onwards.

## Source

Mandel, I. and Broekgaarden, F. S. (2022). "Rates of compact object coalescences."
*Living Rev. Relativ.* **25**, 1. arXiv:2107.14239. Sec. 2, and Sec. 6 for the mass
distribution degeneracy. **Open access.** See `references/sources.md`.
