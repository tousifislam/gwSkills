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
| ~~a non-spinning black hole never disrupts a neutron star~~ **withdrawn, see below** | `check_followup.py` |
| **a non-spinning black hole disrupts up to `q ~ 3.6`** | `check_followup.py` |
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

## `KST`

Kyutoku, K., Shibata, M. and Taniguchi, K. (2021). "Coalescence of black hole-neutron
star binaries." *Living Rev. Relativ.* **24**, 5. arXiv:2110.06218. **Open access.**

A `90000`-word review. Only Eq. (14), the mass-shedding condition, and the qualitative
disruption statement in its Sec. 3 are used, in
`what_emits_light_and_what_does_not.md`. Its numerical-relativity fitting formulae for
remnant disk and ejecta masses, which are what a counterpart brightness prediction needs,
are not.

## An error this repository published, and how it was caught

**Version 0.1.0 of `what_emits_light_and_what_does_not.md` concluded that a non-spinning
black hole can never tidally disrupt a neutron star, at any mass ratio.** That was wrong.

The condition is `q < (C_t / (C r_ISCO))^(3/2)`, where `C_t` is the coefficient in the
tidal radius `r_tidal = C_t R_NS (M_BH/M_NS)^(1/3)`. Version 0.1.0 set `C_t = 1`,
obtaining `q_max(0) = 0.95`, and its "Assumptions" section asserted that a calibrated
coefficient "would shift `q_max` by tens of percent and not change the sign of the
`chi = 0` conclusion".

**Both halves of that assertion were false.** The coefficient enters to the three-halves
power, so the fluid Roche value `C_t = 2.42` moves `q_max` by `2.42^(3/2) = 3.77`, to
`q_max(0) = 3.58`. That is not tens of percent, and it does change the sign: a
non-spinning black hole disrupts up to `q ~ 3.6`.

**Three things about how it was found are worth recording.**

The error survived eight passing checks, because every check was internally consistent
with the same wrong coefficient. **A check suite validates arithmetic, not premises**,
and this file's premise was in a sentence rather than in a formula.

It was caught by ingesting a source that states the answer qualitatively. `KST` write
that prograde spin "is required for tidal disruption by massive black holes with
`M_BH >~ 5 M_sun` or `Q >~ 4`", which is incompatible with `q_max(0) = 0.95` and
consistent with `3.58`. **That is what an independent source is for**, and it is the
reason this repository's layers are anchored on sources rather than on derivation alone.

The corrected numbers also now sit `15` to `20 %` below `KST`'s independent
mass-shedding condition at every spin **[verified]**, which is the right side to be on
because mass shedding is necessary and not sufficient for disruption. Version 0.1.0's
numbers sat a factor of four below, which is not a necessary-versus-sufficient gap.

The correction is asserted in `scripts/check_followup.py`, which now checks the
three-halves scaling explicitly, so the old value cannot be reintroduced silently.

## `Metzger`

Metzger, B. D. (2020). "Kilonovae." *Living Rev. Relativ.* **23**, 1. arXiv:1910.01617.
**Open access.** A `47000`-word review; Secs. 3, 3.1, 3.2 and Eqs. (6) to (8) are used in
`kilonova_timescales_and_the_opacity_split.md`. Its r-process heating rates, opacity
tables and the AT2017gfo observations are not.

| Result derived here | Where |
|---|---|
| the closed form gives `1.54 d` against the quoted `1.6` | `check_kilonova.py` |
| **`60` in opacity is `7.75` in timescale, a day against a week** | `check_kilonova.py` |
| every dependence in `t_peak` is a square root | `check_kilonova.py` |
| **adiabatic expansion removes `2.5e-9` before transparency** | `check_kilonova.py` |
| **ten hours is `54 %` of the blue rise and `7 %` of the red** | `check_kilonova.py` |

## What the second Metzger file added

`kilonova_timescales_and_the_opacity_split.md` uses Metzger Sec. 3;
`r_process_heating_and_the_kilonova_luminosity.md` uses Sec. 4 and Eqs. (21) to (25).
Metzger Sec. 4 also covers free-neutron decay, fall-back accretion and a magnetar central
engine as alternative heating sources, each with a distinct light curve; **only r-process
heating is used**, and the others remain available.

| Result derived here | Where |
|---|---|
| **Eq. (23) is the asymptotic limit of Eq. (22), and `2e10` is a rounded `1.96e10`** | `check_rprocess.py` |
| **the three exponents in Eq. (24) are composed from `t_peak` and `t^-1.3`** | `check_rprocess.py` |
| the normalisation `1.14e41` against the quoted `1e41` | `check_rprocess.py` |
| **`M ~ L^2.86`, so a factor of two in brightness is seven in ejecta mass** | `check_rprocess.py` |
| the light curve falls by `63` in its first week, from two declines at once | `check_rprocess.py` |
| the blue estimate lands within `0.8` magnitudes of AT2017gfo | `check_rprocess.py` |
| **the r-process budget closes to a factor of a few, using layer 08's conversion** | `check_rprocess.py` |
| GW170817 needed the disk outflow, on both mass and velocity | `check_rprocess.py` |

## The third Metzger file

`opacity_composition_and_the_kilonova_colour.md` uses Sec. 3.2, Table 4, Eq. (18) and
Fig. 8. The atomic-structure calculations, the line expansion opacity formalism, r-process
dust condensation, and the full radiative transfer that would give a spectrum rather than
a blackbody are all outside it.

| Result derived here | Where |
|---|---|
| **`T_eff ~ M^-0.163 v^-0.088 kappa^-0.413`, composed from `L` and `R`** | `check_opacity.py` |
| **one order in opacity beats two in ejecta mass for the colour** | `check_opacity.py` |
| the colour ordering follows from the opacity alone at fixed `M` and `v` | `check_opacity.py` |
| `A_max = 130` sits ten mass units below the lanthanide onset at `140` | `check_opacity.py` |
| **the neutron-to-seed count overshoots by `41 %` at `Y_e = 0.40`** | `check_opacity.py` |
| a kilonova is four orders short of ionizing its own ejecta | `check_opacity.py` |
| the disk wind is red or blue according to the remnant's lifetime | `check_opacity.py` |

**The last row is the consequential one.** Table 4 places the disk wind in both the red
and the blue rows, separated by whether the remnant collapsed promptly or survived.
Neutrino irradiation from a surviving neutron star raises `Y_e`, which lowers `kappa`,
which turns the transient blue. So a kilonova colour is a clock on the remnant, and the
remnant's survival is set by the total mass against the maximum neutron-star mass. **A
colour is an equation-of-state measurement obtained with no waveform and no tidal
deformability**, which is an independent route to
`skills/knowledge/03_waveform_modelling/tidal_phase_and_the_love_number.md`'s physics.

## Still needed

- **The Hubble-constant estimator.** Layer 06 records it as still needed and this layer
  supplies only the distance-inclination degeneracy that dominates its error budget.
  Bright against dark sirens, galaxy-catalogue weighting and selection effects are not
  covered by any of these four.
- ~~**Kilonova modelling.**~~ **Written**, in three files:
  `kilonova_timescales_and_the_opacity_split.md` for the peak time,
  `r_process_heating_and_the_kilonova_luminosity.md` for the heating rate and the peak
  luminosity, and `opacity_composition_and_the_kilonova_colour.md` for where the opacity
  comes from and what the colour measures. What remains is narrower again: the
  **luminosity function** across the population, which `NA` state is not observationally
  constrained and which one event cannot supply; the **atomic-structure calculations**
  behind the lanthanide opacities, which `Metzger` calls "an unsolved problem in N-body
  quantum mechanics"; and the ejecta `Y_e` **distribution**, which is now written in
  `skills/knowledge/10_numerical_relativity/neutrino_transport_and_the_electron_fraction.md`.
  The chain from `Y_e` to a colour is closed, and what feeds it is now bounded: transport
  schemes disagree on `Y_e` by the width of the blue/purple band, which is enough to flip
  the predicted colour. What remains genuinely open is the population luminosity function,
  the lanthanide atomic data, and the magnetohydrodynamics that drives most of the mass.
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
- **Ejecta and disk masses.** `KST` supply numerical-relativity fitting formulae for
  both; without them the disruption condition says whether light is possible and not how
  bright it would be.
