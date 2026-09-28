# 02 binary dynamics

**Generated. Do not edit.** Rebuild with

```
python skills/_graph/build_map.py --group 02_binary_dynamics
```

27 files. Each title is the claim the file makes, not its subject, so this
index is usually enough to decide whether to open one. Paths are relative to the
repository root; [`../../MAP.md`](../../MAP.md) is the level above this one.

| id | what it claims | built on, in this group | depended on by |
|---|---|---|---|
| `amplitudes-to-classical-observables` | An observable is an expectation value, and unitarity supplies the second term | `post-minkowskian-expansion` | 4 |
| `chirp-mass` | The chirp mass, and which frame it is in | `circular-binary-flux` | 6 |
| `circular-binary-flux` | Power radiated by a circular binary | `quadrupole-luminosity` | 6 |
| `circular-orbit-energy-and-flux` | The circular-orbit energy and flux series | `circular-binary-flux`, `pn-order-counting`, `post-adiabatic-hereditary-integrals`, `tails-and-hereditary-integrals` | 4 |
| `circular-orbital-decay` | Orbital decay, the chirp, and the coalescence time | `chirp-mass`, `circular-binary-flux` | 9 |
| `eccentricity-evolution` | Eccentricity evolution and circularization | `peters-mathews-enhancement`, `quadrupole-luminosity` | 6 |
| `effacement-and-tidal-effects` | The effacement principle, and why it is weaker than it sounds | `circular-binary-flux`, `pn-order-counting` | 2 |
| `first-law-and-self-force-comparison` | The first law of binary mechanics, and the PN versus self-force cross-check | `regularization-and-ambiguity-parameters`, `spin-supplementary-conditions` | 2 |
| `inclination-and-polarization-amplitudes` | Inclination dependence of h-plus and h-cross | `chirp-mass` | 4 |
| `innermost-circular-orbit` | The ICO, the ISCO, and where the PN series stops being trusted | `circular-orbital-decay`, `pn-order-counting` | 5 |
| `multipolar-post-minkowskian-construction` | How the post-Newtonian waveform is actually built | `pn-order-counting` | 2 |
| `nonlinear-memory` | The non-linear memory effect | `pn-order-counting`, `tails-and-hereditary-integrals` | 1 |
| `orbital-precession-and-the-carrier-phase` | Orbital precession, and where the physical phase comes from | `spin-orbit-and-spin-spin`, `spin-supplementary-conditions` | 2 |
| `orbital-stability-criterion` | The gauge-invariant stability criterion, and where it breaks | `circular-orbit-energy-and-flux`, `innermost-circular-orbit` | 1 |
| `peters-mathews-enhancement` | The Peters and Mathews eccentricity enhancement factor | `circular-binary-flux`, `quadrupole-luminosity` | 1 |
| `pn-order-counting` | What nPN means, and where each effect first enters | `circular-binary-flux` | 15 |
| `post-adiabatic-hereditary-integrals` | Evaluating the tail integrals, and when the adiabatic approximation fails | `circular-orbital-decay`, `tails-and-hereditary-integrals` | 2 |
| `post-minkowskian-expansion` | Expand in G and keep every power of velocity | `pn-order-counting` | 4 |
| `quadrupole-luminosity` | The Einstein quadrupole luminosity and angular momentum flux | - | 5 |
| `quasi-keplerian-eccentricities` | The three eccentricities, and which quantities are gauge invariant | `eccentricity-evolution`, `pn-order-counting` | 3 |
| `regularization-and-ambiguity-parameters` | Self-field regularization and the ambiguity parameters | `pn-order-counting` | 1 |
| `spherical-harmonic-modes` | The h_lm modes, their conventions, and the parity rule | `inclination-and-polarization-amplitudes` | 4 |
| `spin-orbit-and-spin-spin` | Spin-orbit and spin-spin contributions, and the phase they do not give you | `circular-orbit-energy-and-flux`, `spin-supplementary-conditions` | 2 |
| `spin-supplementary-conditions` | Spin supplementary conditions, and what a spin vector means | `pn-order-counting` | 4 |
| `tails-and-hereditary-integrals` | Tails, tails of tails, and non-local-in-time radiation | `multipolar-post-minkowskian-construction`, `pn-order-counting` | 5 |
| `taylor-approximants` | The Taylor approximants, and why identical PN information gives different waveforms | `chirp-mass`, `circular-orbit-energy-and-flux`, `circular-orbital-decay`, `pn-order-counting`, `spin-orbit-and-spin-spin` | 2 |
| `the-adm-hamiltonian-lineage` | The post-Newtonian series could not fix one 4PN coefficient by itself, and three external results were needed | `first-law-and-self-force-comparison` | - |

## What this group is built on, elsewhere

Before a file here will make sense, these are the files it assumes. Load the group they
are in, or the files themselves, rather than reading around them.

| group | files |
|---|---|
| `01_fundamentals` | `circular-binary-strain`, `effective-stress-energy-tensor`, `gw-polarizations`, `quadrupole-formula`, `retarded-solution-and-far-zone`, `tt-projection-operator` |

## Software for this group

No file here names a package. `software:` attachments are carried by the ideas and
pitfalls trees, and knowledge files do not use them, so the absence is a property of
this tree rather than a statement that no code is relevant. Find the code maps by
domain tag instead, in the table at the end of [`../../MAP.md`](../../MAP.md).

## Where the files are

| id | path |
|---|---|
| `amplitudes-to-classical-observables` | `skills/knowledge/02_binary_dynamics/amplitudes_to_classical_observables.md` |
| `chirp-mass` | `skills/knowledge/02_binary_dynamics/chirp_mass.md` |
| `circular-binary-flux` | `skills/knowledge/02_binary_dynamics/circular_binary_flux.md` |
| `circular-orbit-energy-and-flux` | `skills/knowledge/02_binary_dynamics/circular_orbit_energy_and_flux.md` |
| `circular-orbital-decay` | `skills/knowledge/02_binary_dynamics/circular_orbital_decay.md` |
| `eccentricity-evolution` | `skills/knowledge/02_binary_dynamics/eccentricity_evolution.md` |
| `effacement-and-tidal-effects` | `skills/knowledge/02_binary_dynamics/effacement_and_tidal_effects.md` |
| `first-law-and-self-force-comparison` | `skills/knowledge/02_binary_dynamics/first_law_and_self_force_comparison.md` |
| `inclination-and-polarization-amplitudes` | `skills/knowledge/02_binary_dynamics/inclination_and_polarization_amplitudes.md` |
| `innermost-circular-orbit` | `skills/knowledge/02_binary_dynamics/innermost_circular_orbit.md` |
| `multipolar-post-minkowskian-construction` | `skills/knowledge/02_binary_dynamics/multipolar_post_minkowskian_construction.md` |
| `nonlinear-memory` | `skills/knowledge/02_binary_dynamics/nonlinear_memory.md` |
| `orbital-precession-and-the-carrier-phase` | `skills/knowledge/02_binary_dynamics/orbital_precession_and_the_carrier_phase.md` |
| `orbital-stability-criterion` | `skills/knowledge/02_binary_dynamics/orbital_stability_criterion.md` |
| `peters-mathews-enhancement` | `skills/knowledge/02_binary_dynamics/peters_mathews_enhancement.md` |
| `pn-order-counting` | `skills/knowledge/02_binary_dynamics/pn_order_counting.md` |
| `post-adiabatic-hereditary-integrals` | `skills/knowledge/02_binary_dynamics/post_adiabatic_hereditary_integrals.md` |
| `post-minkowskian-expansion` | `skills/knowledge/02_binary_dynamics/post_minkowskian_expansion.md` |
| `quadrupole-luminosity` | `skills/knowledge/02_binary_dynamics/quadrupole_luminosity.md` |
| `quasi-keplerian-eccentricities` | `skills/knowledge/02_binary_dynamics/quasi_keplerian_eccentricities.md` |
| `regularization-and-ambiguity-parameters` | `skills/knowledge/02_binary_dynamics/regularization_and_ambiguity_parameters.md` |
| `spherical-harmonic-modes` | `skills/knowledge/02_binary_dynamics/spherical_harmonic_modes.md` |
| `spin-orbit-and-spin-spin` | `skills/knowledge/02_binary_dynamics/spin_orbit_and_spin_spin.md` |
| `spin-supplementary-conditions` | `skills/knowledge/02_binary_dynamics/spin_supplementary_conditions.md` |
| `tails-and-hereditary-integrals` | `skills/knowledge/02_binary_dynamics/tails_and_hereditary_integrals.md` |
| `taylor-approximants` | `skills/knowledge/02_binary_dynamics/taylor_approximants.md` |
| `the-adm-hamiltonian-lineage` | `skills/knowledge/02_binary_dynamics/the_adm_hamiltonian_lineage.md` |
