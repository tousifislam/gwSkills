# Layer 02: Binary dynamics

Twenty-seven knowledge files, 125 checks, all passing. The files take the waveform
and the wave energy from layer 01 and produce the inspiral: how fast a binary loses
energy, how its orbit shrinks, how eccentricity decays, and what an observer at an
arbitrary inclination sees.

## What this layer adds to layer 01

Layer 01 stops at the waveform. It contains no luminosity, no chirp mass, no
orbital decay and no inclination dependence, and says so explicitly in each file's
`Boundary of this source` section. Two items left open elsewhere are closed here:

- **The chirp mass frame.** `M_c^detector = (1+z) M_c^source`, and the degeneracy
  is exact at leading order. See `chirp_mass.md`.
- **The inclination dependence of `h+` and `hx`**, which layer 01 could not give
  because Flanagan & Hughes evaluates the waveform only on the orbital axis.

## The join

The factor of `1/5` in the Einstein quadrupole luminosity is obtained, with no new
physical input, by integrating the Isaacson effective stress-energy tensor of layer
01 over a sphere, using the quadrupole waveform of layer 01 and the idempotence of
the TT projector:

```
F = INT r^2 T^GW,eff_tr dOmega = (1/5) < Q'''_ij Q'''_ij >     verified to 2e-13
```

## Files, in dependency order

| File | Source equations | Exists to prevent |
|---|---|---|
| `quadrupole_luminosity.md` | B (4), (5), (6) | Using the raw second moment `I_ij` where the trace-free `Q_ij` is required |
| `circular_binary_flux.md` | B (5), (11a), (11b), (31b) | Reading `Omega` as the GW frequency, a factor of 10 in the flux |
| `chirp_mass.md` | B (12) | Mixing detector-frame and source-frame masses |
| `inclination_and_polarization_amplitudes.md` | derived | Using the on-axis amplitude for a general source |
| `circular_orbital_decay.md` | B (11a), (12) | Trusting the Newtonian `df/dt` as a template |
| `peters_mathews_enhancement.md` | B (12), (548a) | Ignoring `f(e)`, which is 11.9 for Hulse-Taylor |
| `eccentricity_evolution.md` | B (6), (11b), (13), (14) | Assuming eccentricity is always negligible |

### Post-Newtonian structure

The files above are Newtonian order. These carry the structural facts about the PN
series itself: what the order counting means, and the effects whose formal order is
a poor guide to their size.

| File | Source | Exists to prevent |
|---|---|---|
| `pn_order_counting.md` | B 1.2 | Quoting one PN order for "the waveform" without saying which series |
| `effacement_and_tidal_effects.md` | B 1.1.3, (17)-(31) | Reading "effaced at 5PN" as "negligible" |
| `tails_and_hereditary_integrals.md` | B 2.4.2, (192)-(198) | Evaluating a waveform from instantaneous orbital elements |
| `nonlinear_memory.md` | B 2.4.4 | Ranking the memory by its 2.5PN label |
| `quasi_keplerian_eccentricities.md` | B 3.5.2, (532)-(548a) | Quoting an eccentricity without its definition and coordinates |
| `spin_supplementary_conditions.md` | B 3.6, (576)-(617) | Treating a spin vector as convention free |
| `regularization_and_ambiguity_parameters.md` | B 3.1 | Assuming a high-order PN coefficient is method independent |
| `taylor_approximants.md` | BIOPS III, B 3.4.4 | Assuming two 3.5PN waveforms agree because both are 3.5PN |
| `spherical_harmonic_modes.md` | B 3.4.5, (183)-(490) | Confusing `l+m` parity with `m` parity |
| `innermost_circular_orbit.md` | B 3.3.1, (394)-(397) | Using "ICO" and "ISCO" interchangeably |
| `circular_orbit_energy_and_flux.md` | B (377), (483) | Truncating E and F at different effective orders |
| `orbital_stability_criterion.md` | B 3.3.2, (402)-(423) | Quoting the 3PN stability criterion for comparable masses |
| `first_law_and_self_force_comparison.md` | B 3.3.3, 3.3.4 | Reading the PN/self-force agreement as a same-method check |
| `multipolar_post_minkowskian_construction.md` | B 2.1.3, 2.2.1 | Treating the PN logarithms as removable |
| `spin_orbit_and_spin_spin.md` | B 3.6.4, 3.6.5, (614) | Using the carrier phase as the physical phase when precessing |
| `post_adiabatic_hereditary_integrals.md` | B 3.4.2, (459)-(461) | Evaluating tails adiabatically in a 4PN calculation |
| `orbital_precession_and_the_carrier_phase.md` | B 3.6.3, (593)-(604) | Building an inertial frame on L instead of J |

### Post-Minkowskian and ADM lineages

| File | Source | Exists to prevent |
|---|---|---|
| `post_minkowskian_expansion.md` | arXiv:1908.01493, (1.2) | Reading `nPM` as "more accurate than `nPN`" |
| `amplitudes_to_classical_observables.md` | KMOC, arXiv:1811.10950, (3.13)-(3.19) | Dropping the quadratic term `I_(2)` |
| `the_adm_hamiltonian_lineage.md` | Schäfer & Jaranowski 2024, arXiv:1805.07240 | Assuming a post-Newtonian coefficient is determined by post-Newtonian work |

## Checks

| Script | Checks | Covers |
|---|---|---|
| `check_quadrupole_luminosity.py` | 7 | the sphere integral giving `1/5`, the three forms of the circular flux |
| `check_orbital_decay.py` | 11 | `da/dt`, `df/dt`, the `f^(-8/3)` law, `t_c`, the redshift degeneracy |
| `check_eccentric_orbits.py` | 11 | `f(e)`, `<dJ/dt>`, Peters' rates and `a(e)`, Hulse-Taylor |
| `check_inclination.py` | 11 | the two angular factors, the limits, the phase relation |
| `check_pn_structure.py` | 17 | tidal magnitudes, tail convergence, memory, eccentricity and spin conventions |
| `check_taylor_approximants.py` | 12 | the SPA transfer rule, T1/T4 equivalence and pole structure, measured dephasing |
| `check_spherical_modes.py` | 11 | the weight -2 harmonics, mode normalization and symmetries, the test-mass ISCO |
| `check_spin_contributions.py` | 9 | the adiabatic parameter, spin combinations, the carrier-phase trap |
| `check_precession.py` | 9 | the Euler-angle system, the O(S^2) residual, frame conventions |
| `check_energy_and_flux.py` | 13 | the exact test-mass energy limit, the tail structure of the flux, the 3PN stability failure |
| `check_post_minkowskian.py` | 9 | the PM/PN counting table, the KMOC quadratic term, boundary-to-bound continuation |
| `check_adm.py` | 5 | the 4PN coefficient as a small rational, gauge-invariant comparison between lineages |

Run them with `python run_checks.py` from the repository root.

Derived equations are cross-checked against Blanchet's open statement of the same
result. The agreements are recorded in `references/sources.md`, and they run from
`2e-16` to `3e-10`.

The eccentric checks average over an exact Keplerian ellipse using closed-form
third derivatives of the quadrupole. The integrands are smooth and periodic in
eccentric anomaly, so the uniform trapezoid rule converges spectrally: 256 nodes
reaches machine precision, where a 4000-node Gauss-Legendre rule does not.

## Boundary of this layer

The files in the first table are Newtonian order, non-spinning, point-mass and
secular. The layer has no harmonic decomposition of eccentric emission and no
effective-one-body resummation. `references/sources.md` names where each of those
comes from.

For the PN phasing that a real template uses, see
`skills/knowledge/02_binary_dynamics/taylor_approximants.md`.

## Sources

Anchored on Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, which is
open access. Peters & Mathews (1963) and Peters (1964) are cited for priority
only; both are behind a paywall and no content is constructed from them. See
`references/sources.md` for the full accounting.
