# Layer 11: Multimessenger astronomy and counterparts

Ten knowledge files, 58 checks, all passing. Anchored on four open reviews: Corsi et al.
(2024) for the science case, Nicholl & Andreoni (2024) for follow-up practice, Powell &
Lasky (2025) for burst sources, and Singhal et al. (2022) for the counterpart landscape.

Three files elsewhere defer to this layer:
`skills/knowledge/06_propagation_and_cosmology/cosmological_propagation_and_standard_sirens.md`
needs "a redshift from somewhere else" and cannot supply one;
`skills/knowledge/10_numerical_relativity/matter_and_the_astrophysical_reach.md` names neutron-star
merger physics as the leading modelling uncertainty;
`skills/knowledge/12_machine_learning/signal_duration_and_the_analysis_window.md` records that
the low-latency case motivating machine learning most strongly was never benchmarked.

## Files

| File | Source | Exists to prevent |
|---|---|---|
| `gw170817_and_the_speed_of_gravity.md` | NA 3(a), Corsi 1 | Reading the bound as a graviton-mass limit, or thinking a closer event would improve it |
| `sky_localization_and_the_informative_non_detection.md` | NA 3(a), Fig. 2 | Discarding a non-detection as no information |
| `the_distance_inclination_degeneracy_and_alert_vetting.md` | NA 4(a), Fig. 9, Table 2 | Scaling the false-alert cut by `1/rho` |
| `counterpart_searches_and_the_galaxy_count.md` | NA 2, 5; SPBWKB 4.1.1; Corsi 4 | Comparing sky areas between events without the distances |
| `burst_sources_and_the_energy_distance_wall.md` | PL 2, 3, 11 | Quoting a burst sensitivity without its frequency |
| `what_emits_light_and_what_does_not.md` | KST (14); Corsi 2.1, 2.4 | Setting the tidal-radius coefficient to one |
| `kilonova_timescales_and_the_opacity_split.md` | Metzger 3, (6)-(8) | Treating blue and red kilonovae as separate mechanisms |
| `r_process_heating_and_the_kilonova_luminosity.md` | Metzger 4, (21)-(25) | Reading an ejecta mass off a peak luminosity |
| `opacity_composition_and_the_kilonova_colour.md` | Metzger 3.2, T4, (18) | Inferring a composition from a brightness rather than a colour |
| `kilonova_surrogates_and_the_ejecta_tension.md` | K23, R23, L22 | Reading an improved fit from a free blue component as a detection of one |

## Four derived numbers

A `1.7 s` delay over `130` million years is `4.1e-16`, twelve orders of magnitude
tighter than any other test here. The entire gap is the lever arm: a test inside one
waveform has a baseline of seconds, a test between two messengers has a baseline of
`1e15` seconds. The bound improves with distance, so it is tightened by a counterpart
further away.

Virgo did not detect GW170817, and that non-detection localized it. The antenna
response from `lal`'s stored geometry at the actual sky position and time:

```
H1  |F| = 0.889      L1  |F| = 0.751      V1  |F| = 0.304
```

Virgo sat in a null, down by a factor of `2.9`, and only `10 %` of the sky is that bad
for it. The map shrank from `190` to `31 deg^2`, a factor of `6.1`. Because
`F+^2 + Fx^2` is polarization-independent
(`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md`), the inference
needs no assumption about source orientation.

The fractional distance uncertainty saturates instead of falling with signal-to-noise:

| `rho` | `sigma_D / D` | `1/rho` |
|---|---|---|
| `8` | `0.411` | `0.125` |
| `20` | `0.409` | `0.050` |
| `100` | `0.412` | `0.010` |

The saturation value is exactly the prior width of the inclination factor, so a fixed
fractional cut works as a false-alert filter across events of very different loudness.
This corrects the mechanism the review offers, which attributes the effect to the
amplitude term, wrong by a factor of three at threshold and forty at `rho = 100`.

GW170817's error volume held one galaxy; a typical O3 candidate's held fifteen hundred.

| Event | area | distance | volume | galaxies |
|---|---|---|---|---|
| GW170817, final | `28 deg^2` | `40 Mpc` | `221 Mpc^3` | `1` |
| typical O3 candidate | `200 deg^2` | `200 Mpc` | `3.0e5 Mpc^3` | `1506` |

A factor of `1363` in volume, because area enters linearly and distance cubed and
GW170817 won on both.

## Tidal disruption and burst reach

A non-spinning black hole disrupts a neutron star up to `q ~ 3.6`. Requiring tidal
disruption outside the innermost stable orbit gives
`q < (C_t / (C r_ISCO))^(3/2)`, and for a `1.4 Msun`, `12 km` neutron star with the
fluid Roche coefficient `C_t = 2.42`:

| `chi_BH` | `0.0` | `0.5` | `0.9` | `0.99` |
|---|---|---|---|---|
| max `q` | `3.58` | `6.05` | `14.9` | `30.0` |

Version 0.1.0 of `what_emits_light_and_what_does_not.md` set `C_t = 1` and obtained
`q_max(0) = 0.95`; the coefficient enters to the three-halves power, so that was low by
`3.77`. The values above sit `15` to `20 %` below the independent mass-shedding condition
of `KST` Eq. (14), which is the right side to be on since mass shedding is necessary and
not sufficient.

The two confident neutron-star black-hole events, at `q ~ 6` and `q ~ 4.7`, are
predicted dark for a non-spinning primary, but only just: `chi > 0.49` and
`chi > 0.29` would have sufficed. And `q_max` scales as `R_NS^(3/2)`, running `3.14` to
`4.27` over `11` to `13.5 km`, so the fraction of these mergers that produce light
remains a nuclear-physics measurement.

A burst search advertised at `70 Hz` is `112` times less sensitive where supernovae
emit. From the Isaacson flux, `E = (pi^2 c^3 / G) D^2 f^2 h_rss^2`, and the `f^2`
compounds with the rising noise floor. Powell & Lasky's `1e-10 Msun c^2` at `10 kpc`
becomes `1.1e-8` at `700 Hz`, giving a reach of `3 kpc`, against `8 kpc` to the
Galactic centre. Their conclusion follows from their own quoted number only after a
factor the review does not mention.

A binary black hole radiates `3e9` times a neutrino-driven supernova's energy, so it is
visible `5.5e4` times further, over `1.6e14` times the volume.

## Not covered

Kilonova radiative transfer, r-process yields, jet structure, neutrinos and cosmic rays,
and the population and cosmology inference that a counterparted sample enables. The
Hubble-constant estimator remains layer 06's still-needed entry; the distance-inclination
degeneracy that dominates its error budget is here, which is half of what that entry
asked for. The kilonova luminosity function is not here (ejecta masses are in
`r_process_heating_and_the_kilonova_luminosity.md` and
`kilonova_surrogates_and_the_ejecta_tension.md`), and `NA` state that the luminosity
function is not observationally constrained.

```
python ../../../run_checks.py
```
