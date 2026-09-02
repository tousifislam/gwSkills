---
id: counterpart-searches-and-the-galaxy-count
title: GW170817's error volume held one galaxy; a typical O3 candidate's held fifteen hundred
layer: 11_multimessenger
version: 0.1.0
maturity: provisional
primary_source: Nicholl & Andreoni (2024), arXiv:2410.18274; Singhal et al. (2022), arXiv:2204.05648; Corsi et al. (2024)
source_equations: []
requires:
  - sky-localization-and-the-informative-non-detection
  - the-distance-inclination-degeneracy-and-alert-vetting
used_by: []
checks:
  - scripts/check_followup.py
---

## Purpose

The obvious question about GW170817 is why it has not been repeated. Every review in
this layer gives the same qualitative answer, that the later events were further away
and worse localized. **This file makes that quantitative, and the answer turns out to
be a single number that spans three orders of magnitude between GW170817 and everything
since.**

## The quantity that decides the search

A localization is a solid angle and a distance shell, so the searchable volume is

```
V  =  ( Omega / 4 pi )  ( 4 pi / 3 )  ( D_hi^3  -  D_lo^3 )
```

and the number of candidate host galaxies is `n_gal V` with `n_gal ~ 5e-3 Mpc^-3` for
galaxies bright enough to matter. **The number of galaxies scales as area times
distance cubed.** With `n_gal = 5e-3 Mpc^-3` **[verified]**:

| Event | area | `D` | `V` (`Mpc^3`) | galaxies |
|---|---|---|---|---|
| **GW170817, final map** | `28 deg^2` | `40 +/- 8 Mpc` | `221` | **`1`** |
| GW170817, LIGO only | `190 deg^2` | `40 +/- 8 Mpc` | `1501` | `8` |
| typical O3 neutron-star candidate | `200 deg^2` | `200 +/- 60 Mpc` | `3.0e5` | `1506` |
| typical O3 event | `1000 deg^2` | `400 +/- 150 Mpc` | `1.5e7` | `76535` |

**GW170817 was favourable in both factors at once.** Its map was `7` times smaller than
a typical O3 candidate's and it was `5` times closer, and because the second enters
cubed the volumes differ by a factor of `1360` **[verified]**. **That, not luck in the
follow-up, is why the counterpart was found.** The Swope team identified it after
observing a handful of galaxies, which is what a candidate list of order ten permits
and a list of fifteen hundred does not.

**The `190 -> 28 deg^2` shrink from the Virgo null was worth a factor of `7` in the
candidate list**, taking it from eight galaxies to one. See
`sky_localization_and_the_informative_non_detection.md`.

## Which strategy the number selects

Both reviews describe the same two strategies. The galaxy count decides between them,
and the crossover is not a matter of taste:

| | galaxy targeting | tiling |
|---|---|---|
| works when | candidate list is short | area is large or catalogue incomplete |
| needs | a complete galaxy catalogue to `D` | a wide field of view |
| fails when | catalogue incompleteness hides the host | telescope is too shallow for a kilonova |

**Spectroscopic redshift catalogues are badly incomplete at the distances where the
events actually are**, which `NA` list as lesson (x). So the strategy that the galaxy
count would recommend at `200 Mpc` is unavailable precisely there, and tiling is forced
not because it is better but because the alternative has no inputs.

## The tiling arithmetic

Pointings required is area divided by field of view **[verified]**:

| Telescope | field of view | for `200 deg^2` | for `28 deg^2` |
|---|---|---|---|
| Swope | `0.25 deg^2` | `800` | `112` |
| DECam on Blanco | `3.0 deg^2` | `67` | `9` |
| Rubin | `9.6 deg^2` | `21` | `3` |
| ZTF | `47 deg^2` | `4` | `1` |

**This is why `Corsi` set `10 deg^2` as the target localization for the next detector
generation.** It is one Rubin pointing **[verified]**, `10 / 9.6 = 1.04`. The
requirement was reverse-engineered from an instrument, not from the physics, and that
is the right way round: an area that takes one pointing can be observed deep and
repeatedly, and one that takes twenty cannot.

**The depth matters more than the count.** `NA` lesson (viii) records that much
telescope time is spent on searches too shallow to detect a physically motivated
kilonova. A tiling that covers the whole map to a magnitude above the counterpart
brightness has covered nothing.

## Inputs and output

Input: a three-dimensional sky map with a distance posterior per direction, a galaxy
catalogue, and a set of instruments with fields of view and limiting magnitudes.
Output: an observing plan. **The distance shell width comes from the posterior discussed
in `the_distance_inclination_degeneracy_and_alert_vetting.md`, and it is a third of the
distance for geometric reasons**, so the shell is thick and the volume large no matter
how loud the event.

## Assumptions and domain of validity

`n_gal = 5e-3 Mpc^-3` is a round figure for galaxies above about a tenth of `L*`;
weighting candidates by stellar mass or star-formation rate reduces the effective list
considerably, and is what real galaxy-targeted searches do. The volume formula assumes
the localization is a single connected region with a distance range independent of
direction; real maps are neither, and the true searchable volume is smaller than the
product. **The numbers are therefore upper bounds on the candidate list**, which is the
useful direction for deciding whether a strategy is viable.

## Conventions

Areas are `90 %` credible regions in square degrees; the full sky is `41253 deg^2`.
Distances are luminosity distances. `NA` denotes Nicholl & Andreoni, `SPBWKB` Singhal
et al., `Corsi` the Frontiers review.

## Failure modes

1. **Comparing sky areas between events without the distances.** Area enters linearly
   and distance cubed. A map twice as large at half the distance is `4` times easier,
   not twice as hard.
2. **Assuming a galaxy catalogue is complete.** It is not, at any distance where the
   events are. A targeted search that finds nothing has constrained nothing unless the
   completeness is known.
3. **Reporting sky coverage as the figure of merit.** Coverage to insufficient depth
   detects nothing. Fraction of the *probability volume* covered to a limiting magnitude
   below the predicted counterpart is the quantity that matters.
4. **Ignoring chip gaps and recovery efficiency.** `NA` note that transient recovery
   efficiency is always below one, and falls near bright sources and galaxy nuclei,
   which is exactly where a counterpart sits.
5. **Forgetting the contaminants.** A wide, deep tiling of hundreds of square degrees
   finds hundreds of unrelated supernovae. `SPBWKB` note hundreds of variable sources
   per square degree. Classification, not detection, is the bottleneck.
6. **Treating the `10 deg^2` target as a physics requirement.** It is one Rubin
   pointing. Against a different instrument the target would be a different number.
7. **Assuming a shorter candidate list means a faster search.** The observing time is
   set by depth per pointing, and a nearby event needs less depth for the same
   counterpart, so proximity helps twice. Both effects favoured GW170817.

## Boundary of this source

`NA` and `SPBWKB` describe both strategies and their trade-offs qualitatively, and
`Corsi` states the `10 deg^2` and `100 deg^2` targets. **None of the three computes the
searchable volume, the galaxy count, or the pointing count, and none states that the
GW170817 advantage was a factor of more than a thousand in volume.** Those are derived
here. The reviews do not treat sky-map construction, optimal tiling algorithms, or the
kilonova luminosity function that would set the required depth, and `NA` state
explicitly that the luminosity function is not observationally constrained.

## Source

Nicholl, M. and Andreoni, I. (2024). arXiv:2410.18274v1. Secs. 2, 5, conclusions
(vi), (viii), (x), (xii). **Open access.**

Singhal, A., Palit, S., Bala, S., Waratkar, G., Kumar, H. and Bhalerao, V. (2022).
"Gravitational Waves and Electromagnetic Transients." arXiv:2204.05648v2. Sec. 4.1.1.
**Open access.**

Corsi, A. *et al.* (2024). *Front. Astron. Space Sci.* **11**, 1386748. Secs. 2.1, 4.
**Open access.** See `references/sources.md`.
