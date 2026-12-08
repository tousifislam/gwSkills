# Layer 04: Black holes and ringdown

Nineteen knowledge files, 102 checks, all passing. Anchored on Berti, Cardoso &
Starinets, *Class. Quantum Grav.* **26**, 163001 (2009), arXiv:0905.2975, with
Berti & Klein (2014), arXiv:1408.1860, for mode mixing and Jiménez-Forteza et al.
(2017), arXiv:1611.00332, for the remnant and Berti & Cardoso (2006),
arXiv:gr-qc/0605118, for excitation, and Cardoso, Biswas & Sarkar (2025),
arXiv:2511.14841, for the light ring and black hole mechanics. All open access.

Layers 01 and 03 both hand off here: Flanagan & Hughes Sec. 7 points at Teukolsky,
and the LISA waveform white paper Sec. 4.4 points at quasi-normal modes.

## Files

| File | Source | Exists to prevent |
|---|---|---|
| `quasinormal_mode_definition.md` | BCS 1.2, 2, 3 | Treating a QNM expansion as a complete basis |
| `schwarzschild_qnm_spectrum.md` | BCS 5.1, (83)-(85) | Quoting `f = 1.207 kHz` without its mass scaling |
| `kerr_qnm_spectrum.md` | BCS 5.3, (94), (95) | Combining frequencies from two codes without checking the branch |
| `black_hole_spectroscopy.md` | BCS 9.7, 9.8 | Claiming a no-hair test from a single mode |
| `spherical_spheroidal_mode_mixing.md` | BK II, III A | Assuming a spherical waveform mode is a single QNM |
| `final_mass_and_spin.md` | JF II, (2), (12) | Computing a ringdown frequency from the total mass |
| `excitation_factors.md` | BC II, III, (3.7)-(3.9) | Quoting an excitation factor as a mode amplitude |
| `light_ring_and_the_eikonal_correspondence.md` | CG 1.4.1, 2.3 | Using the eikonal formula at `l = 2` |
| `irreducible_mass_and_energy_extraction.md` | CG 1.5.1, (1.5.52)-(1.5.65) | Quoting 29% as an expected radiated fraction |
| `vanishing_tidal_love_numbers.md` | CG 2.4, 2.5, (2.5.41)-(2.5.53) | Concluding a horizon exists from a zero Love number |
| `black_hole_response_and_late_time_tails.md` | CG 2.6, 3.1.1 | Expecting a QNM sum to capture the tail |
| `spectral_instability_and_echoes.md` | CG 3.3, (3.3.25)-(3.3.28) | Concluding spectroscopy is impossible |
| `superradiance.md` | CG 2.9, (2.9.111)-(2.9.133) | Calling superradiance a horizon effect |
| `teukolsky_equation.md` | EvdM 3.5, (3.5.1)-(3.5.11) | Expecting `l < 2` gravitational modes |
| `teukolsky_asymptotics_and_boundary_conditions.md` | EvdM 3.5.2, (3.5.13)-(3.5.29) | Extracting a waveform from `psi_0` |
| `kerr_geodesics_and_the_carter_constant.md` | EvdM 2.3, 2.4, (2.3.5)-(2.4.6) | Confusing the two Carter constants |
| `photon_orbits_and_the_black_hole_shadow.md` | EvdM 2.8, (2.8.1)-(2.8.3) | Quoting one light-ring radius for Kerr |
| `causal_structure_and_penrose_diagrams.md` | EvdM 1.1, 1.2, (1.2.1)-(1.2.8) | Reading distances off a Penrose diagram |
| `definition_of_a_black_hole.md` | EvdM 1.3.1, 1.3.2, Def. 1 | Calling an apparent horizon an event horizon |

## The numbers

```
Schwarzschild fundamental, s = 2, l = 2, n = 0:   M omega = 0.3737 - 0.0890 i

f   = 1.207 kHz  (10 M_sun / M)
tau = 0.5537 ms  (M / 10 M_sun)
```

Computed with two independent codes. Frequency scales as `1/M`, damping time as `M`,
and there is no other scale in the problem: a `60 M_sun` remnant rings at `201 Hz`
with `tau = 3.3 ms`.

Checked in `scripts/check_quasinormal_modes.py`: `check_schwarzschild_fundamental_modes`,
`check_frequency_and_damping_scalings`, `check_two_codes_agree`.

## Completeness, branch conventions and spectroscopy

Quasinormal modes are not a complete set. A mode that decays in time has
`Im(omega) < 0`, which makes its spatial dependence blow up at infinity. So QNMs are
not normalisable and, in `BCS`'s words, "it is in general impossible to represent
regular initial data on the spacetime as a sum of QNMs". Every difficulty in overtone
fitting follows from this: an N-overtone fit is not a projection onto an orthogonal
basis, and a better fit with more overtones is not by itself evidence that those
overtones are physically excited.

Every Kerr mode has a mirror at `-conj(omega)`, and which one a code returns is a
convention. `BCS` says the spheroidal symmetries "are usually a source of some
confusion" and gives a worked example at `a = 0.6M`. The `qnm` package always returns
the positive-real-part branch, whereas `BCS` Eq. (95) labels the negative one, so two
correct sources can disagree by a conjugation and a sign. This is the layer 04
analogue of the polarization-angle problem in layer 01.

A no-hair test needs a second mode, usually `l = m = 3`, and `BCS` requires
`q >~ 1.5` for it, so the loudest mergers are the worst ones for spectroscopy.
`spherical_harmonic_modes.md` in layer 02 shows that odd-`m` modes vanish exactly at
equal mass and reach 21 percent of `(2,2)` only by `q = 3`.

Checked in `scripts/check_quasinormal_modes.py`: `check_mirror_mode_relation`,
`check_spectroscopy_needs_a_second_mode`.

## Verification

Every frequency here was computed, not transcribed. `qnm` (Leaver's continued
fraction) and LALSimulation (a fitting formula) agree to better than `1e-5` relative
across `a/M = 0` to `0.9`, and both reproduce `BCS`'s printed Schwarzschild values.

How many overtones ring is a property of the perturbation, not of the black hole.
In `BC`'s vibrating-string analogy, a plucked string, continuous but with a kink,
gives coefficients falling as `1/n^2`, while delta-function initial data excites
every mode to comparable amplitude. At `n = 20` the two differ by a factor of 270,
so the number of overtones to fit has no universal answer. A mode with a node at the
excitation point is not excited at all.

The two analytic limits that anchor the remnant fits are the layer 02 test-mass
results. As `eta -> 0`, `a_f/eta -> 2 sqrt(3)` and `E_rad/eta -> 1 - sqrt(8/9)`, the
Schwarzschild ISCO orbital angular momentum and binding energy, and both converge.
The linear form `a_f ~ 2 sqrt(3) eta` is 26 percent high at equal mass: it is a
limit, not an approximation. The ringdown needs `(M_f, a_f)`, not the total mass and
the initial spins: using `M` instead of `M_f` biases the frequency by 5 percent
before spin is even considered, and `a_f = 0.686` moves `M omega_R` from `0.374` to
`0.53`.

A spherical waveform mode is not a quasinormal mode. Kerr perturbations separate in
spheroidal harmonics; every waveform model reports spherical ones. They coincide
only at `a = 0`. The `(2,2,0)` spheroidal mode leaks 7 percent of its amplitude into
the spherical `l = 3` harmonic at `a = 0.7` and 16 percent at `a = 0.99`. For a
weakly excited `(3,2)` that leak is larger than the intrinsic signal, so the
spherical `(3,2)` mode beats between `omega_220` and `omega_320`. The beat period
matches `1/|Delta f|` to 0.2 percent, and less than half a beat fits inside one
damping time, which is why the effect looked like a puzzle rather than an obvious
two-tone superposition.

Checked in `scripts/check_quasinormal_modes.py`: `check_two_codes_agree`. Checked in
`scripts/check_excitation.py`: `check_plucked_string_coefficient`,
`check_delta_function_coefficient`, `check_smoothness_sets_the_overtone_falloff`,
`check_nodes_are_not_excited`. Checked in `scripts/check_final_state.py`:
`check_extreme_mass_ratio_spin_limit`, `check_extreme_mass_ratio_energy_limit`,
`check_linear_estimate_fails_at_comparable_mass`,
`check_remnant_mass_biases_the_ringdown_frequency`,
`check_spin_shifts_the_ringdown_frequency_further`. Checked in
`scripts/check_mode_mixing.py`: `check_mixing_grows_monotonically_with_spin`,
`check_leak_can_exceed_the_intrinsic_signal`,
`check_beat_period_matches_the_frequency_difference`,
`check_signal_dies_before_a_full_beat`.

## Boundary

`BCS` is from 2009 and predates every observed ringdown, so all of its
detectability and rate estimates are superseded; only the spectrum, conventions,
definitions and criteria are carried. Remaining gaps are named in
`references/sources.md`.
