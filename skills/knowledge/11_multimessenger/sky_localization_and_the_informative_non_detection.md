---
id: sky-localization-and-the-informative-non-detection
title: Virgo did not see GW170817, and that is why it was localized
layer: 11_multimessenger
version: 0.1.0
maturity: provisional
primary_source: Nicholl & Andreoni (2024), arXiv:2410.18274
source_equations: []
requires:
  - antenna-patterns-and-network-geometry
used_by:
  - counterpart-searches-and-the-galaxy-count
checks:
  - scripts/check_localization.py
---

## Purpose

Virgo did not detect GW170817 because the source sat in its antenna null, with response
`0.304` of its maximum, and that null restricted the source to a tenth of the sky,
shrinking the LIGO-only localization by a factor of `6.1`. Blind spots, which
`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md` shows are
real, polarization-independent and cannot be averaged away, carry localization
information in a network.

## What happened

`NA` records the sequence: the two LIGO detectors localized GW170817 to `190 deg^2`.
Including Virgo, which did not detect the signal, narrowed it to `31 deg^2`, and
the final offline analysis reached `28 deg^2`: a factor of `6.1` in area from a null
result.

## The computation

Evaluating the Virgo antenna pattern at GW170817's sky position, right ascension
`197.45 deg`, declination `-23.38 deg`, at the merger GPS time `1187008882.43`,
using `lal`'s stored response tensors:

| Detector | `F+` | `Fx` | `sqrt(F+^2 + Fx^2)` | relative to best |
|---|---|---|---|---|
| H1 | `+0.0793` | `-0.8856` | `0.8891` | `1.000` |
| L1 | `+0.1315` | `+0.7391` | `0.7507` | `0.844` |
| V1 | `-0.1608` | `-0.2579` | `0.3039` | `0.342` |

The last column is relative to Hanford at this same position, and Virgo's `0.3039` is
also `0.304` of the best response Virgo can achieve anywhere on the sky, which is `1`.
Virgo was down on Hanford by a factor of `2.9` in amplitude, so at its O2 sensitivity
the signal fell below its threshold. It saw nothing because the source was near one of
its nulls, not because the source was faint.

Checked in `scripts/check_localization.py`: `check_virgo_was_in_a_null_at_the_gw170817_position`.

## How much information a null carries

Sampling `4e5` directions uniformly on the sphere at the same sidereal time:

```
fraction of the sky with Virgo response no better than it was  =  0.101
```

about `4100 deg^2` of `41253`. The non-detection restricted the source to a tenth of
the sky, and intersecting that tenth with the LIGO timing annulus produced the observed
factor of `6.1`.

A detector that fails to see a signal its neighbours saw places the source in its null,
a small, sharply defined, polarization-independent region. Because `F+^2 + Fx^2` does
not depend on `psi`
(`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md`), that inference
requires no assumption about the source's orientation. Discarding a non-detection in a
network throws away localization.

## Why it does not always work this way

The information content of a null is bounded by how much of the sky is a null.
Requiring the response to be below a threshold `x` times its best value constrains the
sky by a fraction that falls steeply as `x` falls:

| Virgo response below | sky fraction |
|---|---|
| `0.50` of its sky maximum | `0.350` |
| `0.304`, its value at GW170817 | `0.100` |
| `0.20` of its sky maximum | `0.042` |
| `0.10` of its sky maximum | `0.010` |

A deep null is very informative and rare; a shallow one is common and says little. The
inference requires the other detectors to have detected the signal, so a null is useful
only in a network of three or more.

Checked in `scripts/check_localization.py`: `check_the_null_excludes_ninety_percent_of_the_sky`.

## Inputs and output

Input: detector response tensors, a sky direction, a sidereal time, and the
signal-to-noise ratios actually achieved in each instrument. Output: an exclusion
region, which is combined with timing and amplitude consistency to produce the
posterior sky map. The exclusion is a statement about the antenna pattern at one
instant, so the sidereal time must be right; using the wrong one rotates the pattern
with respect to the sky.

## Assumptions and domain of validity

The sky-fraction numbers are computed at GW170817's sidereal time. The pattern is fixed
in the Earth frame, so the fractions are time-independent, but the *identity* of the
excluded region is not. The argument assumes the non-detection is due to geometry
rather than to the detector being down or glitching, which is a data-quality question
and must be settled separately.

## Conventions

`F+` and `Fx` follow `ABCF` and `skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md`. Only `F+^2 + Fx^2` is used here, and it is
convention-independent, so no polarization-angle sign enters.
Sky areas are `90 %` credible regions. `NA` denotes Nicholl & Andreoni.

## Failure modes

1. **Treating a non-detection as no information.** It was worth a factor of `6` in area for GW170817, the difference between `8` candidate host galaxies and `1`; see `counterpart_searches_and_the_galaxy_count.md`.
2. **Assuming a third detector always helps this much.** It helps by timing always, and by a null only when the source lies in one: ten percent of the sky, for the depth Virgo happened to have.
3. **Confusing a geometric null with a sensitivity shortfall.** Virgo was also less sensitive than LIGO in O2; the two effects multiply, and only the geometric one carries directional information.
4. **Using the wrong sidereal time.** The pattern rotates with the Earth, and a one-hour error moves the null by `15 deg`, comparable to the whole localization.
5. **Reading `190 -> 31 deg^2` as the effect of adding a detector to the timing network.** Virgo had no detection to time; the entire gain was the amplitude consistency argument.
6. **Assuming the argument holds for an unmodelled burst.** It needs the expected amplitude in each detector given the others, which needs a signal model; `burst_sources_and_the_energy_distance_wall.md` covers the searches without one.
7. **Extending this to two-detector networks.** With two detectors a null in one leaves no detection at all, so there is nothing to localize.

## Boundary of this source

`NA` reports the sequence of sky areas and states that the Virgo non-detection was
"highly constraining". It does not compute the antenna response, quantify the sky
fraction, or separate the geometric contribution from the timing contribution. All three
are done here, using
`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md` and
`lal`'s stored detector geometry. `NA` does not treat sky-map construction, the
`BAYESTAR` algorithm, or the three-dimensional distance-resolved maps that follow-up
actually uses.

## Source

Nicholl, M. and Andreoni, I. (2024). "Electromagnetic follow-up of gravitational waves:
review and lessons learned." *Phil. Trans. R. Soc. A*. arXiv:2410.18274v1. Sec. 3(a),
Fig. 2. Open access. Antenna patterns and detector geometry from
`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md` and `lal` 7.7.0.
See `references/sources.md`.
