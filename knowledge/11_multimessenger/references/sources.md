# Sources for layer 11

Four open reviews, each covering a different face of the same subject. **No one of them
could anchor the layer alone**, which is a departure from the one-source rule the other
layers follow, and the reason is stated below.

## `Corsi`

Corsi, A., Barsotti, L., Berti, E., Evans, M., Gupta, I., Kritos, K., Kuns, K., Nitz,
A., Owen, B., Rajbhandari, B., Read, J., Sathyaprakash, B., Shoemaker, D., Smith, J.
and Vitale, S. (2024). "Multi-messenger astrophysics of black holes and neutron stars as
probed by ground-based gravitational wave detectors: from present to future."
*Front. Astron. Space Sci.* **11**, 1386748. doi:10.3389/fspas.2024.1386748.
**Open access.**

The science case and the detector roadmap: what questions a larger counterparted sample
would answer, and what localization the next detector generation must reach.

| Section | Content | Knowledge file |
|---|---|---|
| 1, 2.1 | GW170817 and the r-process question | `gw170817_and_the_speed_of_gravity.md` |
| 2.1, 2.4 | the counterpart zoo, merger remnants | `what_emits_light_and_what_does_not.md` |
| 2.1, 4 | the `100 deg^2` and `10 deg^2` localization targets | `counterpart_searches_and_the_galaxy_count.md` |

## `NA`

Nicholl, M. and Andreoni, I. (2024). "Electromagnetic follow-up of gravitational waves:
review and lessons learned." *Phil. Trans. R. Soc. A*. arXiv:2410.18274v1.
**Open access.**

The observational practice, and the most quantitative of the four. Its Sec. 4(a) analysis
of the O3 alert stream is original work rather than review, and is the source of the
false-alert result.

| Section | Content | Knowledge file |
|---|---|---|
| 3(a) | GW170817, the GRB, the sky maps, the Virgo null | `gw170817_and_the_speed_of_gravity.md`, `sky_localization_and_the_informative_non_detection.md` |
| 4(a), Fig. 9, Table 2 | the O3 alert sample, cuts, completeness and purity | `the_distance_inclination_degeneracy_and_alert_vetting.md` |
| 2, 5, conclusions (vi), (viii), (x), (xii) | tiling against galaxy targeting, catalogue incompleteness | `counterpart_searches_and_the_galaxy_count.md` |
| conclusions (i), (v) | off-axis GRBs, EM-faint neutron-star black-hole mergers | `what_emits_light_and_what_does_not.md` |

## `PL`

Powell, J. and Lasky, P. D. (2025). "The DAWES review: Gravitational-wave burst
astrophysics." *Publications of the Astronomical Society of Australia*.
arXiv:2410.12105v2. **Open access.**

Everything that is not a compact binary merger: core-collapse supernovae, post-merger
remnants, eccentric binaries, fast radio bursts, pulsar glitches, magnetars, gamma-ray
bursts, orphan memory, cosmic strings, and a section on unknown unknowns.

| Section | Content | Knowledge file |
|---|---|---|
| 1, 2 | burst source classes, supernova emission modes and reach | `burst_sources_and_the_energy_distance_wall.md` |
| 3 | binary neutron star post-merger remnants | `burst_sources_and_the_energy_distance_wall.md` |
| 11 | the O3 all-sky sensitivity, `1e-10 Msun c^2` at `10 kpc` and `70 Hz` | `burst_sources_and_the_energy_distance_wall.md` |

## `SPBWKB`

Singhal, A., Palit, S., Bala, S., Waratkar, G., Kumar, H. and Bhalerao, V. (2022).
"Gravitational Waves and Electromagnetic Transients." arXiv:2204.05648v2.
**Open access.**

A shorter review of the counterpart search problem, used for the tiling-against-targeting
trade-off and the contaminant density.

| Section | Content | Knowledge file |
|---|---|---|
| 4.1.1 | search strategies, localization scaling with detector count, contaminants | `counterpart_searches_and_the_galaxy_count.md` |

## Why four sources and not one

Every other layer here is anchored on a single open primary reference and stops where it
stops. **That is not possible for this subject**, because the field is split by
instrument rather than by physics: the gravitational-wave side, the electromagnetic
follow-up side, and the non-merger burst side are written up by different communities and
no single open review covers all three. The four above partition cleanly, and the table
in each file's `Source` section names which one carries each claim, so the discipline the
one-source rule protects is preserved by attribution rather than by exclusivity.

## Results derived here rather than taken from any source

All four are observational reviews. **None of the following appears in any of them**;
each is built from definitions, from `lal`'s stored detector geometry, or by requiring a
review's own quoted numbers to be self-consistent:

| Result | Where |
|---|---|
| the `1.7 s` delay as `4.1e-16`, and the emission-delay window | `check_gw170817.py` |
| **the bound improves with distance, by `72` times at `z ~ 0.5`** | `check_gw170817.py` |
| the twelve-order gap to other tests is the lever arm | `check_gw170817.py` |
| **Virgo's antenna response at the GW170817 sky position, `0.304`** | `check_localization.py` |
| a null that deep excludes `90 %` of the sky | `check_localization.py` |
| **`sigma_D / D` saturates at `0.412` and is independent of `rho`** | `check_localization.py` |
| the saturation value is the inclination prior width | `check_localization.py` |
| `0.33` lies between the isotropic and detection-weighted limits | `check_localization.py` |
| `E = (pi^2 c^3 / G) D^2 f^2 h_rss^2` from the Isaacson flux | `check_bursts.py` |
| **the same burst search is `112` times worse at `700 Hz`** | `check_bursts.py` |
| a neutrino-driven supernova reaches `3 kpc`, not the `8 kpc` to the centre | `check_bursts.py` |
| **GW170817's volume held one galaxy, a typical O3 candidate's `1506`** | `check_followup.py` |
| the advantage was `1363` in volume | `check_followup.py` |
| **a non-spinning black hole never disrupts a neutron star** | `check_followup.py` |
| the disruption threshold measures the neutron-star radius | `check_followup.py` |

## A correction to `NA`

`NA` Sec. 4(a) explain their own empirical cut as follows: the amplitude scales as
`1/D`, its uncertainty as `1/A`, so `sigma_D / D` is roughly constant; they take
`sigma_A / A ~ 1/8` and note the distance uncertainty must be larger because of the
inclination degeneracy.

**The amplitude term is not the base with the inclination as a correction. It is
negligible.** Marginalizing over an isotropic inclination prior gives `sigma_D / D`
independent of signal-to-noise, saturating at the prior width `0.412`, against the
amplitude estimate of `0.125` at `rho = 8` and `0.010` at `rho = 100`. The observed
effect, that a *fixed* fractional cut discriminates across events of very different
loudness, follows from the correct mechanism and not from theirs: on their reasoning the
threshold would have to be rescaled event by event. **This is not an error in their
result, which is empirical and stands, but in the explanation offered for it**, and it is
asserted in `check_localization.py`.

## Still needed

- **The Hubble-constant estimator.** Layer 06 records it as still needed and this layer
  supplies only the distance-inclination degeneracy that dominates its error budget.
  Bright against dark sirens, galaxy-catalogue weighting and selection effects are not
  covered by any of these four.
- **Kilonova modelling.** Ejecta masses, opacities, the blue and red components, and the
  luminosity function that would tell a search how deep it needs to go. `NA` state the
  luminosity function is not observationally constrained, so this is a gap in the field
  and not only here.
- **Jet structure.** The GW170817 afterglow constrained a structured jet, which is the
  main result of the radio-to-X-ray campaign, and none of the arithmetic here touches it.
- **r-process yields.** `Corsi` Sec. 2.1 makes this the leading science question and
  gives no numbers to check.
- **Neutrinos and cosmic rays.** `Corsi` explicitly restricts to light, and the
  supernova case in `burst_sources_and_the_energy_distance_wall.md` is precisely where
  neutrinos would dominate the multimessenger picture.
- **The targeted-search sensitivity gain.** Knowing the time and sky position from an
  external trigger lowers the burst threshold, and the size of that gain is asserted as
  "a factor of a few" without a calculation.
