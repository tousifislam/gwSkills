# Sources for layer 10

## `S`

Sperhake, U. (2015). "The numerical relativity breakthrough for binary black holes."
*Class. Quantum Grav.* **32**, 124011. arXiv:1411.3997. **Open access.**

Used: Sec. 2 for the 3+1 split and the gauge freedom, Sec. 3 for hyperbolicity and
BSSN, Sec. 4 for the gauge conditions and the two 2005 methods.

## `C`

Centrella, J., Baker, J. G., Kelly, B. J. and van Meter, J. R. (2010). "Black-hole
binaries, gravitational waves, and numerical relativity." *Rev. Mod. Phys.* **82**,
3069. arXiv:1010.5260v2. **Open access.**

Used: Sec. IV for `Psi_4` and multiple-radius extraction. Its survey of merger
simulations, recoil, spin and astrophysical applications is **not** used.

## `W`

Winicour, J. (2012). "Characteristic Evolution and Matching." *Living Rev. Rel.*
**15**, 2. arXiv:0810.1903. **Open access.**

Used: Sec. 1 only, for the framing of the extraction problem and the case for
Cauchy-characteristic extraction. The characteristic formalism, Bondi-Sachs metric,
matching algorithms and implementations are not used.

## `Cook`

Cook, G. B. (2000). "Initial Data for Numerical Relativity." *Living Rev. Rel.* **3**,
5. arXiv:gr-qc/0007085. **Open access.**

Used: Sec. 2 for the constraint structure and the constraint-solving origin of junk
radiation. The York-Lichnerowicz conformal decompositions and the construction of
binary initial data are **not** used.

| Source | Content | Knowledge file |
|---|---|---|
| S 2, 3 | 3+1 split, gauge freedom, hyperbolicity, BSSN | `the_3plus1_decomposition_and_hyperbolicity.md` |
| S 4, C | the two 2005 methods and what they solved | `the_2005_breakthrough.md` |
| W 1, C IV | extraction, CCE, the error budget | `waveform_extraction_and_the_error_budget.md` |
| Cook 2 | the constraints, junk radiation | first and third files |

## `Boyle`, `Healy`, `Ferguson`

Boyle, M. *et al.* (SXS Collaboration) (2019). *Class. Quantum Grav.* **36**, 195006.
arXiv:1904.04831v2. **Open access.**

Healy, J. and Lousto, C. O. (2022). *Phys. Rev. D* **105**, 124010. arXiv:2202.00018.
**Open access.**

Ferguson, D. *et al.* (2023). arXiv:2309.00262. **Open access.**

The three public binary-black-hole catalogue papers, used in
`catalogue_error_budgets.md` for the uncertainties each collaboration reports.
**Only the error summaries are taken**: the simulation tables, parameter coverage,
convergence studies in the cited appendices, remnant fitting formulae and applications
are not.

**These are the collaborations' own statements, not independent verification.** The
checks assert internal consistency and the consequences for measurement, not that any
quoted number is correct.

## Results derived here rather than taken from these

- **The obstacles are conjunctive.** `S` lists them; that solving three of four is
  worth nothing, and that this explains the shape of the field's history, is stated
  here.
- **Only one of four error sources is a convergence error.** Assembled from `W`'s
  extraction tension, `C`'s multiple-radius practice and `Cook`'s initial data. None
  of the three states the budget as a whole, and the consequence, that a convergence
  plot bounds a quarter of it, is the most useful thing in the layer.
- **Refinement reaches a floor.** Demonstrated with a fourth-order scheme and a fixed
  systematic: the coarse regime returns order `4`, the fine regime under `2`, and the
  total never falls below the systematic.
- **The extraction radius has an interior optimum.** `W` states the tension in words;
  that the two competing errors give a genuine interior minimum, with neither term
  alone having one, is shown here.
- **`Psi_4` double integration produces `t^2` drift.** `C` identifies `Psi_4`; the
  consequence for recovering the strain is checked here.

## What is deliberately not quoted

**No numerical error magnitudes.** They are code-, resolution- and
configuration-dependent, and the catalogue papers are the authority. This layer records
the **structure** of the error budget, which does not move.

**No history beyond what the sources state.** `S` is a secondary account written a
decade after the events, and the layer says so.

## Sources offered but not used

Four further reviews were available and were not taken, to keep the layer to the gap
it was written for:

- **Lehner & Pretorius (2014), arXiv:1405.4840**, "Numerical Relativity and
  Astrophysics." The natural source for what numerical relativity **enables**:
  collapse, matter, strong-field dynamics. Would suit a fourth file on the
  astrophysical reach.
- **Baumgarte & Shapiro (2003), gr-qc/0211028**, "Numerical Relativity and Compact
  Binaries." Pedagogically the best route into the 3+1 foundations, and the right
  source if this layer is ever deepened rather than broadened.
- **Cardoso *et al.* (2015), arXiv:1409.0014**, "Exploring New Physics Frontiers
  Through Numerical Relativity." Numerical relativity as a general computational
  method, including higher dimensions and fundamental physics.
**All four have since been taken up**: `Cook`'s conformal decompositions in
`initial_data_and_junk_radiation.md`, `Lehner & Pretorius` in
`matter_and_the_astrophysical_reach.md`, `Baumgarte & Shapiro` in
`choosing_coordinates.md`, and `Cardoso et al.` in
`numerical_relativity_beyond_waveforms.md`. **Every source offered for this layer is
now in use.**

## `Foucart`

Foucart, F. (2023). "Neutrino transport in general relativistic neutron star merger
simulations." *Living Rev. Comput. Astrophys.* **9**, 1. arXiv:2209.02538.
**Open access.**

A `40000`-word review of the transport algorithms: equilibrium distributions, the moment
formalism and its closures, Monte Carlo methods, and the neutrino-matter interaction
rates. **`neutrino_transport_and_the_electron_fraction.md` uses its physical framing, its
component table and its scheme comparisons, and none of the algorithmic content**, which
remains available.

| Result derived here | Where |
|---|---|
| **a `Delta Y_e` of `0.1` between schemes is the width of the whole blue/purple band** | `check_neutrinos.py` |
| **the scheme choice flips red to blue: `10` in opacity, `2.59` in colour temperature** | `check_neutrinos.py` |
| the closure choice, a few percent, stays inside one band | `check_neutrinos.py` |
| **velocity controls the colour through composition, threefold over the direct term** | `check_neutrinos.py` |
| faster ejecta is redder, not hotter, which reverses the direct scaling | `check_neutrinos.py` |

**The cross-layer point.** Layer 11's
`opacity_composition_and_the_kilonova_colour.md` concludes that a kilonova colour measures
the remnant's lifetime and therefore the equation of state. This file supplies the caveat:
the `Y_e` that determines the colour is uncertain, between transport schemes solving the
same equations, by the width of the band the conclusion depends on. And that spread is a
**lower** bound, because oscillations, pair annihilation and inelastic scattering are
outside the equations being compared.

## Still needed

- ~~**Magnetohydrodynamics and neutrino transport in detail.**~~ **Neutrino transport
  is written**: `neutrino_transport_and_the_electron_fraction.md`, from Foucart (2023),
  arXiv:2209.02538, covering what sets the ejecta electron fraction and how much the
  algorithm choice moves it. **Magnetohydrodynamics remains open**: `Foucart` covers
  where it matters, not how it is solved, and the wind that carries most of the ejecta
  mass is magnetically driven.
- **Slice stretching**, the pathology maximal slicing buys its singularity avoidance
  with. `choosing_coordinates.md` names it and does not develop it.
- **Horizon finding**, `BS` Sec. 6: apparent against event horizons, and the
  quasi-local diagnostics that replace waveform extraction in non-astrophysical
  simulations.
- **Higher-dimensional and AdS formalism**, `Cardoso` Secs. 4 and 6.2. The effective
  `3+1` reduction is named in `numerical_relativity_beyond_waveforms.md` and not
  derived.
- **Gravitational collapse**, and the critical phenomena literature.
- **Mesh refinement and computational cost**, which is what actually limits catalogue
  coverage at high mass ratio and high spin.
- **Quasiequilibrium and thin-sandwich initial data**, the constructions that reduce
  junk radiation by abandoning conformal flatness. `initial_data_and_junk_radiation.md`
  names the problem; `Cook` Secs. 2.3 onward are the answer and are not used.
- **Per-simulation error metadata.** `catalogue_error_budgets.md` carries the typical
  and percentile figures each collaboration quotes; an actual comparison needs the
  per-simulation numbers, which live in the catalogues themselves.
- **Neutron-star catalogues.** The three covered are binary black hole only. The
  observational stakes are in
  `skills/knowledge/11_multimessenger/what_emits_light_and_what_does_not.md`, where whether a
  merger produces light turns on the neutron-star radius.
- **The characteristic formalism**, `W` proper, if Cauchy-characteristic extraction is
  ever used rather than described.
- **Horizon finding and diagnostics**, apparent horizons and quasi-local quantities.
