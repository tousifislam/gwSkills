---
id: neutrino-transport-and-the-electron-fraction
title: The disagreement between two transport schemes is the width of the entire blue kilonova band
layer: 10_numerical_relativity
version: 0.1.0
maturity: provisional
primary_source: Foucart (2023), Living Rev. Comput. Astrophys. 9, 1, arXiv:2209.02538
source_equations: ["2"]
requires:
  - matter-and-the-astrophysical-reach
used_by: []
checks:
  - scripts/check_neutrinos.py
---

## Purpose

Neutrino transport schemes differ by `Delta Y_e ~ 0.1` in the ejecta, the full width
of layer 11's blue/purple band (`0.25` to `0.35`); between two-moment and hybrid
transport this moves the opacity by `10` and the predicted colour temperature by `2.59`. This quantifies the
entry in `references/sources.md` that lists neutrino transport as "the leading
modelling uncertainty for neutron-star mergers", turning "leading uncertainty" into a
number, and supplies the input to
`skills/knowledge/11_multimessenger/opacity_composition_and_the_kilonova_colour.md`,
which maps the ejecta's electron fraction to the observed colour.

## What sets the electron fraction

`Foucart` Eq. (2): `Y_e = n_p / (n_p + n_n)`. Two weak processes move it:

```
n + nu_e     ->  p + e^-        raises Y_e
p + nubar_e  ->  n + e^+        lowers Y_e
```

A fluid element's composition changes only through the neutrinos it captures before it
leaves the irradiated region. Matter leaving a neutron star starts deeply
neutron-rich; only reprocessing moves it.

`Foucart` states the threshold: `Y_e <~ 0.25` produces the heavier r-process
elements, and above it there is "not much production of elements above the second peak at
`A ~ 130`". This is the lanthanide boundary of layer 11's Table 4 ladder, so the same
number governs the nucleosynthesis and the colour.

Checked in `scripts/check_neutrinos.py`: `check_the_threshold_is_the_same_number_on_both_sides`.

## Velocity and composition anti-correlate

The captures a fluid element undergoes scale as the rate times the time spent in the
neutrino field, and that time scales as `1/v`, so faster ejecta is less reprocessed and
stays more neutron-rich. `Foucart` states each case separately:

| Component | `v` | `Y_e` | why |
|---|---|---|---|
| tidal, from disruption | `~0.25c` | `<~0.05` | "do not capture enough neutrinos to undergo significant changes of composition" |
| magnetically driven wind | `~0.1c` | `0.15` to `0.25` | "faster, and have less time to absorb neutrinos" |
| viscous outflow | `~0.03c` | `~0.2` to `0.4` | "composition set by the electron fraction at weak-interaction freeze-out" |
| shock-heated, disk corona | hot | `0.2` to `0.4` | reprocessed while hot |

`opacity_composition_and_the_kilonova_colour.md` derives
`T_eff ~ M^-0.163 v^-0.088 kappa^-0.413` and concludes that the direct velocity
dependence of the colour is negligible. The indirect dependence is not:

```
direct, T ~ v^-0.088 over v = 0.03c to 0.25c        T ratio 0.83
indirect, through kappa = 3 -> 30 at fixed v        T ratio 2.59
```

Velocity controls the colour through composition rather than geometry, by a factor of
three more than the direct term. This is why the fast tidal ejecta is the red component
and the slow disk outflow can be blue.

Checked in `scripts/check_neutrinos.py`: `check_velocity_and_composition_anti_correlate`,
`check_the_indirect_velocity_effect_dominates_the_direct_one`,
`check_the_faster_ejecta_is_redder_not_hotter`.

## The three algorithm families

`Foucart` organises the field by algorithm, in order of increasing fidelity and cost:

| Scheme | What it does | Known failure |
|---|---|---|
| leakage | estimates emission, usually no absorption | luminosities "only order-of-magnitude accurate" |
| moments (M1, two-moment) | evolves energy and flux, needs a closure | the closure is an assumption in the semi-transparent regime |
| Monte Carlo | samples the distribution function directly | cost; `Foucart` notes transport "can easily become the main computational cost" |

Neutrinos in a merger remnant pass from equilibrium with the fluid at high density to
free streaming outside, and a two-moment scheme must guess the higher moments in
between, which is the region the outflows come from.

## The error hierarchy

From `Foucart`'s reported comparisons:

| Change | `Delta Y_e` | Other effects |
|---|---|---|
| omit absorption entirely, leakage against two-moment | `~0.1` (`0.1` against `0.2`) | luminosities differ by `2` to `3`; a neutrino-driven wind appears that did not exist |
| hybrid leakage-moment against two-moment | `~0.1` | luminosities overestimated by `~2`, `~30 %` more mass ejected |
| Minerbo against Eddington closure | few percent | `10` to `30 %` in luminosity, `~10 %` in mass |
| best agreement reported | mean `0.03`, max `0.05` | |

The lanthanide threshold sits at `Y_e ~ 0.25`, and layer 11's blue/purple band spans
`0.25` to `0.35`, a width of `0.10`. The first two rows of the table each span the
entire band.

Propagating through the ladder:

| | `Y_e` | `kappa` | colour |
|---|---|---|---|
| two-moment | `0.30` | `3` | blue/purple |
| hybrid | `0.20` | `30` | red |

A factor of `10` in opacity and `2.59` in predicted colour temperature follows from the
choice of numerical method. The conclusion of
`skills/knowledge/11_multimessenger/opacity_composition_and_the_kilonova_colour.md`, that a
colour measures the remnant's lifetime, carries this caveat.

The hierarchy has a floor. The Minerbo and Eddington closures differ by a few percent
in `Y_e`, which does not cross a threshold: `0.30` and `0.33` both land in the same
band. The closure choice, the most obviously arbitrary ingredient, is therefore not
the limit; omitting absorption is.
`Foucart` calls the closure agreement "quite encouraging".

Checked in `scripts/check_neutrinos.py`: `check_a_scheme_disagreement_spans_the_whole_band`,
`check_the_scheme_choice_flips_the_colour`, `check_the_closure_choice_does_not_cross_a_threshold`.

## What is still not in the simulations

`Foucart` names three interactions that "remain difficult to take into account": pair
annihilation, oscillations, and inelastic scattering.

Oscillations could move the answer. Fast flavour conversion can redistribute neutrinos
between species on timescales far shorter than the hydrodynamic one, and `nu_e` and
`nubar_e` capture rates set `Y_e`. A mechanism that changes their relative abundance
changes the composition, and therefore the colour, and no production merger simulation
includes it self-consistently.

The uncertainty budget above is therefore a lower bound. It measures disagreement
between schemes that solve the same equations differently, not the error from
equations that omit a physical process.

Checked in `scripts/check_neutrinos.py`: `check_the_budget_is_a_lower_bound`.

## Inputs and output

Input: a merger simulation with an equation of state and a transport scheme. Output: an
ejecta mass, velocity and `Y_e` distribution. `Foucart` reports simulations finding
`Y_e` "peaking just below `0.2` and extending up to `0.4`", which straddles the
lanthanide threshold within a single simulation. Layer 11's grey one-zone treatment
takes one `Y_e` per component and is coarser than the data it is fed.

## Assumptions and domain of validity

The velocity-composition anti-correlation is `Foucart`'s stated explanation for the
individual components, assembled into a pattern here; it is a scaling argument and not a
fit, and the components differ in temperature and geometry as well as speed. The `Y_e` to
`kappa` mapping is layer 11's Table 4 ladder treated as a step function, which is coarser
than the underlying opacity calculation. The comparison numbers are from specific
simulation pairs `Foucart` cites and are not a survey; `Foucart` notes that "very few long
3D simulations including both magnetic fields and neutrinos are available".

## Conventions

`Y_e = n_p/(n_p + n_n)` is the electron fraction. `nu_e` and `nubar_e` are electron
neutrinos and antineutrinos; "heavy-lepton" covers the other flavours. `M1` and
"two-moment" denote the same family. `Foucart` denotes the review.

## Failure modes

1. **Quoting a `Y_e` without the transport scheme.** Leakage and two-moment differ by
   `0.1`, the width of the entire blue/purple band.
2. **Assuming the closure choice is the dominant error.** It is a few percent and does not
   cross a threshold; omitting absorption dominates.
3. **Using a leakage-scheme `Y_e` for a kilonova prediction.** Without absorption there is
   no neutrino-driven wind, and `Foucart` reports one appearing when absorption is added.
4. **Treating a simulation's `Y_e` as a single number.** It is a distribution that
   straddles the lanthanide threshold in the same run.
5. **Reading the scheme-comparison spread as the total uncertainty.** It excludes
   oscillations, pair annihilation and inelastic scattering, which are not in the
   equations being compared.
6. **Attributing a colour to the ejecta velocity directly.** The direct dependence is
   `v^-0.088`; the effect runs through composition and is three times larger.
7. **Assuming faster ejecta is hotter.** It is more neutron-rich, hence more opaque, hence
   redder, the opposite of the direct scaling.
8. **Expecting magnetohydrodynamics and neutrinos to be separable.** The wind that carries
   most of the mass is magnetically driven, and its speed sets how much it is
   reprocessed.

## Boundary of this source

`Foucart` is a `40000`-word review of the transport algorithms themselves: the equilibrium
distributions, the moment formalism and its closures, Monte Carlo methods, and the
neutrino-matter interaction rates. Its physical framing, component table and scheme
comparisons are used; none of the algorithmic content is. The interaction
rates, the closure derivations, the Monte Carlo implementation and the treatment of
neutrino oscillations are available and unused. `Foucart` does not compute kilonova
colours; the propagation to opacity and temperature here is done through layer 11's
files. Magnetohydrodynamics, which layer 10 records as still needed alongside neutrino
transport, remains open: `Foucart` covers where it matters and not how it is solved.

## Source

Foucart, F. (2023). "Neutrino transport in general relativistic neutron star merger
simulations." *Living Rev. Comput. Astrophys.* **9**, 1. arXiv:2209.02538. Secs. 2, 6,
Eq. (2). Open access. The opacity ladder and the colour scalings are
`skills/knowledge/11_multimessenger/opacity_composition_and_the_kilonova_colour.md`.
See `references/sources.md`.
