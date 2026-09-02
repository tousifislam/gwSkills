# Sources for layer 02

## `B`

Blanchet, L. "Gravitational Radiation from Post-Newtonian Sources and Inspiralling
Compact Binaries." *Living Reviews in Relativity*. arXiv:1310.1528.

**Open access.** This is the layer's primary anchor: it is the canonical modern
reference for post-Newtonian binary dynamics, and it states the Newtonian results
of Peters & Mathews and Peters with equation numbers that can be cited without
redistributing a closed source.

Equations used:

| Equation | Content | Knowledge file |
|---|---|---|
| (4) | trace-free quadrupole `Q_ij` | `quadrupole_luminosity.md` |
| (5) | Einstein quadrupole luminosity `F` | `quadrupole_luminosity.md` |
| (6) | angular momentum flux `G_i` | `quadrupole_luminosity.md`, `eccentricity_evolution.md` |
| (11a), (11b) | Newtonian orbital `E` and `J` | `circular_binary_flux.md`, `circular_orbital_decay.md` |
| (12) | orbital period decay with the enhancement factor | `peters_mathews_enhancement.md`, `chirp_mass.md` |
| (13) | secular eccentricity evolution | `eccentricity_evolution.md` |
| (14) | Peters' closed-form `e(P)` relation | `eccentricity_evolution.md` |
| (31b) | circular flux as `(32/5)(c^5/G) nu^2 x^5` | `circular_binary_flux.md` |
| (548a) | Newtonian eccentric coefficient `I_0 = f(e)` | `peters_mathews_enhancement.md` |

`B` attributes Eq. (6) to Papapetrou (1971) and Thorne (1980), and Eqs. (548b)-(548d)
to Arun et al. (2008).

## `BIOPS`

Buonanno, A., Iyer, B. R., Ochsner, E., Pan, Y. and Sathyaprakash, B. S. (2009).
"Comparison of post-Newtonian templates for compact binary inspiral signals in
gravitational-wave detectors." *Phys. Rev. D* **80**, 084043. arXiv:0907.0700.

**Open access.** The canonical taxonomy of the Taylor approximants, and the source
`B` itself points to: `B` footnote 89 identifies its own phasing procedure as
TaylorT2 and refers to `BIOPS` for "the definition and usefulness of several types
of approximants".

Used for `taylor_approximants.md`: Secs. III A to III F and Eqs. (3.3), (3.4),
(3.5), (3.6), (3.8), (3.10), (3.13), (3.18), plus the `M_crit ~ 12 M_sun`
conclusion from the abstract.

The transfer rule `C_k = 8 a_k / (8 - k)` between the TaylorT2 and TaylorF2 phase
coefficients is **derived here**, not taken from `BIOPS`, which prints both series
without relating them. It reproduces all nine printed TaylorF2 coefficients.

## Historical priority, and why it is a citation rather than a source

The results in this layer are due to:

- **Peters, P. C. and Mathews, J. (1963).** "Gravitational Radiation from Point
  Masses in a Keplerian Orbit." *Physical Review* **131**, 435. The radiated power
  for an eccentric orbit, including the enhancement factor `f(e)`.
- **Peters, P. C. (1964).** "Gravitational Radiation and the Motion of Two Point
  Masses." *Physical Review* **136**, B1224. The secular evolution `da/dt`,
  `de/dt`, and the closed-form `a(e)` relation.

**Both are American Physical Society journals and are not open access.** They are
cited here for priority. **No content in this layer is constructed from them.**

Every equation in this layer is instead **derived from layer 01** and verified
numerically or symbolically, then cross-checked against `B`'s open statement of the
same result. Concretely:

| Result | Derived from | Agreement |
|---|---|---|
| the `1/5` in `F` | Isaacson tensor + `Lambda`, integrated over a sphere | `2e-13` |
| `f(e)` | orbit average of `B` Eq. (5) on a Keplerian ellipse | `2e-12` |
| `<dJ/dt>` | orbit average of `B` Eq. (6) | `5e-12` |
| `<da/dt>`, `<de/dt>` | energy and angular momentum balance | `6e-12` |
| Peters' `a(e)` | exact solution of `da/de` | `3e-10` |
| `t_c = (5/256) a^4/(mu M^2)` | integration of `da/dt` | `2e-16` |
| `df/dt`, `f^(-8/3)` law | symbolic, from `E(f)` and `F(f)` | exact |
| inclination factors | `Lambda` projection along general `n` | `1e-7` |

This is the discipline CONTRIBUTING.md asks for, and it has the side effect that
the layer does not depend on access to a paywalled paper.

## Derived without a source

`inclination_and_polarization_amplitudes.md` is derived from layer 01 and is not
taken from any reference. The result is standard and appears in every waveform
text; it is absent from Flanagan & Hughes, which evaluates the waveform only on the
orbital axis.

## Numerical inputs

The Hulse-Taylor check uses `m1 = 1.4414`, `m2 = 1.3867` solar masses,
`P = 27906.98 s`, `e = 0.6171`, the standard quoted parameters for PSR B1913+16,
and `lal.MTSUN_SI` for the mass-to-time conversion. The predicted
`<dP/dt> = -2.40e-12` matches the value `B` quotes.

## Supplied by the deep-dive extension below

The Newtonian core was written first, and these were its stated gaps. They are now
covered in this same layer:

| Named as missing | Now in |
|---|---|
| Post-Newtonian corrections generally | `pn_order_counting.md`, `circular_orbit_energy_and_flux.md` |
| PN eccentricity definitions, `e_t` vs `e_r` vs `e_phi` | `quasi_keplerian_eccentricities.md` |
| Spin, and the meaning of a spin vector | `spin_supplementary_conditions.md` |
| Tidal and finite-size contributions | `effacement_and_tidal_effects.md` |

## `BCRSSZ`, `KMOC`, `SAGEX`

Bern, Z., Cheung, C., Roiban, R., Shen, C.-H., Solon, M. P. and Zeng, M. (2019).
"Black Hole Binary Dynamics from the Double Copy and Effective Theory."
*JHEP* **10**, 206. arXiv:1908.01493v2. **Open access.**

Kosower, D. A., Maybee, B. and O'Connell, D. (2019). "Amplitudes, Observables, and
Classical Scattering." *JHEP* **02**, 137. arXiv:1811.10950v1. **Open access.**

Kosower, D. A., Monteiro, R. and O'Connell, D. (2022). "The SAGEX Review on Scattering
Amplitudes, Chapter 14: Classical Gravity from Scattering Amplitudes."
arXiv:2203.13025v2. **Open access.**

| Source | Content | Knowledge file |
|---|---|---|
| BCRSSZ 1, Eq. (1.2), Fig. 1 | the PM organization and the PM/PN counting table | `post_minkowskian_expansion.md` |
| KMOC 3.2, Eqs. (3.13)-(3.19) | observables as expectation values, the two-term split | `amplitudes_to_classical_observables.md` |
| SAGEX | the double copy, and the waveform as an amplitudes observable | `amplitudes_to_classical_observables.md` |

**These three anchor a different expansion from Blanchet's.** Layer 02 is otherwise a
post-Newtonian layer; these two files are post-Minkowskian, and
`post_minkowskian_expansion.md` records that neither expansion contains the other.

### Results derived here rather than taken from these

- **The counting relation.** `BCRSSZ` gives Fig. 1 as a table; that a term `G^n v^(2k)`
  sits at PN order `(n-1) + k`, and that `3PM` at `v^6` therefore lands at `5PN`, is
  stated and generated here rather than read off.
- **The two-term split requires unitarity.** `KMOC` says "using unitarity we..." and
  moves on. Expanding `S^dagger P S - P` directly gives
  `i P T - i T^dagger P + T^dagger P T`, which is **not** the commutator form;
  substituting `i T^dagger = i T + T^dagger T` from `S^dagger S = 1` is what produces
  it. Both halves are asserted in the check.
- **Boundary-to-bound is imaginary momentum.** That `p_infinity` is real for
  `gamma > 1` and imaginary for `gamma < 1`, and that even powers survive the
  continuation while odd ones do not, is checked rather than asserted.

### What is not taken

**No explicit 3PM Hamiltonian coefficients.** `BCRSSZ` is 134 pages of calculation;
this layer takes its framing and its counting, not its results. The loop integration,
integration-by-parts reduction, iteration subtraction and the explicit potential are
outside. Likewise `KMOC`'s electrodynamic worked examples and `SAGEX`'s classical
double copy for exact solutions.

## `SJ`

Schäfer, G. and Jaranowski, P. (2024). "Hamiltonian formulation of general relativity and
post-Newtonian dynamics of compact binaries." *Living Rev. Relativ.* **27**, 2.
arXiv:1805.07240v5. **Open access.**

**This is the second lineage.** The layer is anchored on Blanchet's harmonic-coordinate
route; the Arnowitt-Deser-Misner Hamiltonian computes the same dynamics canonically, and
`the_adm_hamiltonian_lineage.md` records what the comparison showed. Only the account of
the 4PN infrared ambiguity and the 5PN and 6PN status is used; the Hamiltonians
themselves, the tetrad spin formulation, the tidal Hamiltonians and the radiation-reaction
dynamics are all available as further cross-checks and are not used.

| Result derived here | Where |
|---|---|
| **`C = -1681/1536` is a small rational, so analytic and not fitted** | `check_adm.py` |
| `1536 = 2^9 x 3` and `1681 = 41^2` | `check_adm.py` |
| one unresolved coefficient at 4PN, three rationals at 5PN, four unknown at 6PN | `check_adm.py` |
| only gauge invariants are comparable between the lineages | `check_adm.py` |

**The structural point**, which `SJ` supply and this repository did not have: at 4PN the
near-zone post-Newtonian expansion could not determine one coefficient by itself. It was
fixed using the nonlocal tail, the first law of binary black-hole mechanics, and a
first-order self-force redshift computation that matched the near zone to the far zone.
`first_law_and_self_force_comparison.md` already carried the last two as a validation;
they were an **input**.

## Still needed

- **The harmonic decomposition of eccentric emission.** Peters & Mathews give the
  power in each harmonic of the orbital frequency; this layer gives only the total.
- **The effective-one-body resummation**, which is how these results are actually
  extended to merger. Buonanno & Damour. It is the missing bridge between this
  layer and layer 04, and `skills/knowledge/03_waveform_modelling/modelling_approach_domains.md`
  currently describes it only as a category.

## Deep-dive extension: the post-Newtonian structure files

The seven files added in the PN-structure group draw on much more of `B` than the
Newtonian core does. Sections used:

| Section | Content | Knowledge file |
|---|---|---|
| 1.1.3, Eqs. (17)-(31) | effacement, Love number, tidal deformability | `effacement_and_tidal_effects.md` |
| 1.2.1 | PN order of the equations of motion, 2.5PN radiation reaction, the 3PN and 4PN ambiguities | `pn_order_counting.md`, `regularization_and_ambiguity_parameters.md` |
| 1.2.2 | tails, tails of tails, memory, order of entry | `pn_order_counting.md`, `tails_and_hereditary_integrals.md`, `nonlinear_memory.md` |
| 2.4.2, Eqs. (192)-(198) | tail integrals, `kappa_l`, convergence | `tails_and_hereditary_integrals.md` |
| 2.4.4 | the non-linear memory | `nonlinear_memory.md` |
| 3.1 | Hadamard and dimensional regularization, UV and IR | `regularization_and_ambiguity_parameters.md` |
| 3.5.1, 3.5.2, 3.5.3, Eqs. (532)-(548a) | quasi-Keplerian parametrization, three eccentricities, gauge dependence | `quasi_keplerian_eccentricities.md` |
| 3.6.1, 3.6.4, 3.6.5, Eqs. (576)-(617) | spin supplementary conditions, SO and SS orders, polarisability | `spin_supplementary_conditions.md`, `spin_orbit_and_spin_spin.md` |
| 3.4.2, Eqs. (459)-(461) | post-adiabatic evaluation of the tail integrals | `post_adiabatic_hereditary_integrals.md` |
| 3.6.3, Eqs. (593)-(604) | precession geometry, Euler angles, the carrier phase | `orbital_precession_and_the_carrier_phase.md` |

`B` is 285 pages with 619 numbered equations. These files cover the **structural
and conventional** content: what the order counting means, which quantities are
gauge dependent, which effects are hereditary, and where a coefficient is a claim
about a regularization scheme. They deliberately do **not** carry the PN series
coefficients themselves.

## `BCRSSZ`, `KMOC`, `SAGEX`

Bern, Z., Cheung, C., Roiban, R., Shen, C.-H., Solon, M. P. and Zeng, M. (2019).
"Black Hole Binary Dynamics from the Double Copy and Effective Theory."
*JHEP* **10**, 206. arXiv:1908.01493v2. **Open access.**

Kosower, D. A., Maybee, B. and O'Connell, D. (2019). "Amplitudes, Observables, and
Classical Scattering." *JHEP* **02**, 137. arXiv:1811.10950v1. **Open access.**

Kosower, D. A., Monteiro, R. and O'Connell, D. (2022). "The SAGEX Review on Scattering
Amplitudes, Chapter 14: Classical Gravity from Scattering Amplitudes."
arXiv:2203.13025v2. **Open access.**

| Source | Content | Knowledge file |
|---|---|---|
| BCRSSZ 1, Eq. (1.2), Fig. 1 | the PM organization and the PM/PN counting table | `post_minkowskian_expansion.md` |
| KMOC 3.2, Eqs. (3.13)-(3.19) | observables as expectation values, the two-term split | `amplitudes_to_classical_observables.md` |
| SAGEX | the double copy, and the waveform as an amplitudes observable | `amplitudes_to_classical_observables.md` |

**These three anchor a different expansion from Blanchet's.** Layer 02 is otherwise a
post-Newtonian layer; these two files are post-Minkowskian, and
`post_minkowskian_expansion.md` records that neither expansion contains the other.

### Results derived here rather than taken from these

- **The counting relation.** `BCRSSZ` gives Fig. 1 as a table; that a term `G^n v^(2k)`
  sits at PN order `(n-1) + k`, and that `3PM` at `v^6` therefore lands at `5PN`, is
  stated and generated here rather than read off.
- **The two-term split requires unitarity.** `KMOC` says "using unitarity we..." and
  moves on. Expanding `S^dagger P S - P` directly gives
  `i P T - i T^dagger P + T^dagger P T`, which is **not** the commutator form;
  substituting `i T^dagger = i T + T^dagger T` from `S^dagger S = 1` is what produces
  it. Both halves are asserted in the check.
- **Boundary-to-bound is imaginary momentum.** That `p_infinity` is real for
  `gamma > 1` and imaginary for `gamma < 1`, and that even powers survive the
  continuation while odd ones do not, is checked rather than asserted.

### What is not taken

**No explicit 3PM Hamiltonian coefficients.** `BCRSSZ` is 134 pages of calculation;
this layer takes its framing and its counting, not its results. The loop integration,
integration-by-parts reduction, iteration subtraction and the explicit potential are
outside. Likewise `KMOC`'s electrodynamic worked examples and `SAGEX`'s classical
double copy for exact solutions.

## Still needed after the deep dive

- **The full high-order coefficients.** This layer carries the structure of the
  4PN energy and 4.5PN flux and their low orders, not every printed term. `B`
  Eqs. (377) and (483) remain the reference.

- **The eccentric-orbit treatment of hereditary integrals.** `B` Sec. 3.4.2 and
  `post_adiabatic_hereditary_integrals.md` cover quasi-circular orbits only.
- **The full SO and SS coefficient series**, `B` Eqs. (592), (612), (614), (617).
  `spin_orbit_and_spin_spin.md` carries their structure, not the tables.
- **Precession with radiation reaction.** `orbital_precession_and_the_carrier_phase.md`
  covers the conservative, linear-spin-orbit solution of `B` Sec. 3.6.3. Evolving
  the precession alongside the inspiral, and the precession-averaged formalisms
  used to build precessing waveform models, are layer 03.
