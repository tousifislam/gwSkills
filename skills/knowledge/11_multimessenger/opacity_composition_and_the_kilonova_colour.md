---
id: opacity-composition-and-the-kilonova-colour
title: The colour depends on the opacity to the 0.41 power and on the ejecta mass to the 0.16, so it measures composition and nothing else
layer: 11_multimessenger
version: 0.1.0
maturity: provisional
primary_source: Metzger (2020), Living Rev. Relativ. 23, 1, arXiv:1910.01617
source_equations: ["18"]
requires:
  - r-process-heating-and-the-kilonova-luminosity
  - tov-equation-and-maximum-masses
used_by:
  - kilonova-surrogates-and-the-ejecta-tension
checks:
  - scripts/check_opacity.py
---

## Purpose

[[kilonova-timescales-and-the-opacity-split]] gives the timescale and
[[r-process-heating-and-the-kilonova-luminosity]] the brightness, both from a grey
opacity taken as an input. The opacity is set by the lanthanide content, which is set by
the electron fraction, and the resulting colour scales as
`T_eff ~ M^(-0.163) v^(-0.088) kappa^(-0.413)`, so the colour measures composition.

## Why lanthanides

At optical and near-infrared frequencies the opacity is a forest of bound-bound
transitions, and its magnitude is set by the density of lines in wavelength. `Metzger`
Sec. 3.2:

| composition | valence structure | opacity |
|---|---|---|
| iron-like | simple valence shells | low, "only moderately higher" than a Type Ia supernova |
| lanthanide or actinide | partially filled `f` shells | "an order of magnitude or more higher" |

An open `f` shell has many nearly degenerate configurations, so a lanthanide has orders
of magnitude more transitions than iron, and they blanket the optical. The *amount* of
ejecta does not enter; the opacity depends on which elements are present.

## The ladder, and where it comes from

`Metzger` Table 4, following Tanaka et al. (2019) at `T = 5` to `10 kK`:

| Colour | `Y_e` | `A_max` | `kappa` (`cm^2 g^-1`) | Main sources |
|---|---|---|---|---|
| Red | `<= 0.2` | `~200` | `~30` | tidal-tail dynamical; disk wind from a prompt black hole |
| Blue/Purple | `0.25` to `0.35` | `~130` | `~3` | shock-heated dynamical |
| Blue | `~0.40` | `<~100` | `~1` | disk wind from a surviving HMNS or SMNS |

Lanthanides begin at `A ~ 140`, and the middle row stops at `130`. It misses by ten
mass units, which is why `Metzger` calls it blue/*purple* rather than blue: a small
lanthanide fraction is enough to redden it, and the row sits on the edge of the
transition rather than safely below it.

Checked in `scripts/check_opacity.py`: `check_the_middle_row_sits_on_the_lanthanide_edge`.

## From composition to colour

Adding the blackbody relation `Metzger` Eq. (18), `T_eff = (L / 4 pi sigma R_ph^2)^(1/4)`
with `R_ph = v t_peak`, the whole path from composition to colour is fixed. At
`M = 1e-2 Msun` and `v = 0.2c`:

| Row | `kappa` | `t_peak` | `L_peak` | `T_eff` | Wien peak |
|---|---|---|---|---|---|
| Red | `30` | `5.95 d` | `2.0e40` | `1300 K` | `2220 nm` |
| Blue/Purple | `3` | `1.88 d` | `8.8e40` | `3370 K` | `860 nm` |
| Blue | `1` | `1.09 d` | `1.8e41` | `5310 K` | `550 nm` |

With mass and velocity held fixed, the opacity alone produces the three colours.

Checked in `scripts/check_opacity.py`: `check_the_colour_ordering_follows_from_the_opacity_alone`.

## Temperature exponents

Composing the scalings, `T^4 ~ L / R^2` with `L ~ M^0.35 v^0.65 kappa^-0.65` and
`R^2 ~ M v kappa`:

```
T_eff  ~  M^(-0.163)  v^(-0.088)  kappa^(-0.413)
```

| vary by | `T_eff` changes by |
|---|---|
| opacity, `1` to `30` | `4.07` |
| ejecta mass, `1e-3` to `0.1 Msun` | `2.11` |
| velocity, `0.1` to `0.3 c` | `1.10` |

The `kappa` prediction `30^0.4125 = 4.067` reproduces the direct calculation to four
figures.

The colour is therefore a measurement of composition and of little else. Two orders of
magnitude in ejecta mass move the temperature by half what one order in opacity does,
and the velocity is almost irrelevant. This makes "red kilonova" and "blue kilonova"
physical categories rather than descriptions of brightness, and makes a colour a more
robust inference than an ejecta mass, which
[[r-process-heating-and-the-kilonova-luminosity]] shows carries `M ~ L^2.86`.

Checked in `scripts/check_opacity.py`: `check_the_temperature_exponents_are_composed`, `check_opacity_dominates_the_colour`.

## The colour measures how long the remnant survived

The disk wind appears in two different rows of Table 4. A prompt collapse to a black
hole gives a red disk wind; a surviving hypermassive or supramassive neutron star gives
a blue one. The mechanism is neutrino irradiation: a surviving neutron star raises the
electron fraction of the material leaving the disk, and `Y_e` sets `kappa`.

A kilonova's colour is therefore a clock on the remnant. The remnant's survival is set
by the total mass against the maximum neutron-star mass, which
`skills/knowledge/08_black_hole_astrophysics/tov_equation_and_maximum_masses.md` bounds,
so a colour is an equation-of-state measurement, obtained without any tidal
deformability and without a waveform, an independent route to the same physics as
`skills/knowledge/03_waveform_modelling/tidal_phase_and_the_love_number.md`.

The same table explains an asymmetry noted in
[[what-emits-light-and-what-does-not]]: the shock-heated dynamical component, the sole
source of the blue/purple row, requires a contact interface between two stars. A black
hole has no surface, so a neutron-star black-hole merger has no shock-heated component and
loses the intermediate row entirely.

Checked in `scripts/check_opacity.py`: `check_the_disk_wind_appears_in_two_rows`.

## The naive nucleosynthesis count, and where it fails

Neutron counting gives an estimate of `A_max`. With seed nuclei of mass `A_seed` and
charge `Z_seed`, the free neutrons per seed are `Z_seed (1 - Y_e) / Y_e`, so
`A_max ~ A_seed + Z_seed (1 - Y_e)/Y_e`. With `A_seed = 90`, `Z_seed = 34`:

| `Y_e` | counted `A_max` | Table 4 |
|---|---|---|
| `0.20` | `226` | `~200` |
| `0.30` | `169` | `~130` |
| `0.40` | `141` | `<~100` |

The count is an upper bound and overshoots at high `Y_e`, predicting lanthanides at
`Y_e = 0.40` where Table 4 has none. The missing physics is alpha-rich freeze-out: much
of the free-neutron budget is locked into `4He` before it can be captured, so fewer
neutrons reach the seeds than the count allows. The discrepancy measures the size of
that effect.

Checked in `scripts/check_opacity.py`: `check_the_neutron_to_seed_count_overshoots`.

## The ultraviolet wall

Below the optical, bound-free transitions of the partially neutral ejecta dominate and
"prevent radiation from escaping the ejecta at these frequencies", unless something
re-ionizes it. `Metzger` quotes the requirement: `L_X >~ 1e42 erg/s` to ionize
`1e-3 Msun` of iron-like ejecta at `0.2c` and one day, rising to `1e44` to `1e45 erg/s`
for the `0.01` to `0.1 Msun` of disk wind expected.

Against a kilonova's own peak luminosity of `~9e40 erg/s`:

| to ionize | required | short by |
|---|---|---|
| `1e-3 Msun` iron-like | `1e42` | `11` |
| disk wind, low end | `1e44` | `1143` |
| disk wind, high end | `1e45` | `11400` |

A kilonova cannot ionize its own ejecta, by three to four orders of magnitude. There is
therefore no ultraviolet kilonova, and the emission is "centred in the optical and
infrared band", the first window that opens. A magnetar remnant could supply the
luminosity, which is `Metzger`'s Sec. 6.2.2 and a different transient.

Checked in `scripts/check_opacity.py`: `check_a_kilonova_cannot_ionize_itself`.

## Inputs and output

Input: an electron fraction, and the ejecta mass and velocity. Output: a grey opacity, and
through it a timescale, a luminosity and a temperature. `Y_e` is set by neutrino
transport during and after the merger, so the whole chain hangs on a quantity
`skills/knowledge/10_numerical_relativity/matter_and_the_astrophysical_reach.md` records as the
leading modelling uncertainty for neutron-star mergers.

## Assumptions and domain of validity

The grey approximation replaces a strongly wavelength- and time-dependent opacity by one
number, which `Metzger` says is "reasonable for purposes of an estimate" and no more. The
blackbody temperature and Wien wavelength here are one-zone estimates: the trend across
the rows is robust and the absolute wavelengths are not, and the middle row lands at the
optical-to-infrared boundary where the model is least useful. The lanthanide opacities
themselves are uncertain because the atomic states of high-`Z` elements are not measured;
`Metzger` calls this "an unsolved problem in N-body quantum mechanics". The line expansion
opacity formalism may break down where strong lines are spaced more closely than their
thermal width.

## Conventions

`Y_e` is the electron fraction of the ejecta, `A_max` the highest mass number the
r-process reaches, `kappa` a grey opacity in `cm^2 g^-1`. `HMNS` and `SMNS` are
hypermassive and supramassive neutron stars. `Metzger` denotes the review.

## Failure modes

1. **Inferring a composition from a brightness.** The luminosity depends on `kappa^-0.65` and on `M^0.35`; the *colour* isolates composition, at `kappa^-0.41` against `M^-0.16`.
2. **Reading the absolute Wien wavelengths off a one-zone model.** The ordering is robust, the numbers are estimates, and the middle row sits on a band boundary.
3. **Using the neutron-to-seed count for `A_max`.** It is an upper bound and overshoots by `40 %` in `A` at `Y_e = 0.40`, because alpha-rich freeze-out is omitted.
4. **Treating the disk wind as one component.** It appears in both the red and blue rows, depending on whether the remnant survived.
5. **Expecting a shock-heated component from a neutron-star black-hole merger.** It needs two surfaces.
6. **Expecting ultraviolet emission.** The bound-free wall requires `1e44` to `1e45 erg/s` to lift and the kilonova supplies `1e41`.
7. **Assuming the lanthanide opacities are settled.** They rest on unmeasured atomic data for high-`Z` elements, as `Metzger` states.
8. **Taking `A_max = 130` as safely lanthanide-free.** Lanthanides begin at `140`, a margin of ten, which is why that row is called blue/purple.

## Boundary of this source

`Metzger` Sec. 3.2 and Table 4 are used here, plus Eq. (18) and the ionization
requirement from Sec. 3.2. Not used: the atomic-structure calculations behind the
opacities, the line expansion opacity formalism, the possibility of r-process dust
condensation below `1e3 K`, the full radiative transfer that would produce a spectrum
rather than a blackbody, and the `Y_e` distribution itself, which comes from neutrino
transport in merger simulations. The
free-free, bound-free, Klein-Nishina and pair-creation opacities that dominate outside the
optical are described in `Metzger` Fig. 8 and used here only for the ultraviolet wall.

## Source

Metzger, B. D. (2020). "Kilonovae." *Living Rev. Relativ.* **23**, 1. arXiv:1910.01617.
Sec. 3.2, Table 4, Eq. (18), Fig. 8. Open access. See `references/sources.md`.
